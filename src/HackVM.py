import os

class HackVM:
    def __init__(self, path):
        self.label_count = 0
        self.call_count = 0
        self.current_func = "GLOBAL"

        if os.path.isdir(path):
            self.files = [os.path.join(path, f) for f in os.listdir(path) if f.endswith(".vm")]
            base = os.path.basename(path.rstrip("/\\"))
            self.asm_filename = os.path.join(path, base + ".asm")
            self.bootstrap = True
        else:
            self.files = [path]
            self.asm_filename = path.replace(".vm", ".asm")
            self.bootstrap = False

    #Translate VM files to Hack assembly code
    def translate(self):
        asm_code = []

        #bootstrap
        if self.bootstrap:
            asm_code.append("@256\nD=A\n@SP\nM=D")
            asm_code.append(self.handle_call("Sys.init", "0"))

        for file in self.files:
            self.base_name = os.path.splitext(os.path.basename(file))[0]

            with open(file, "r") as f:
                lines = f.readlines()

            for line in lines:
                line = line.split("//")[0].strip()
                if not line:
                    continue

                parts = line.split()
                cmd = parts[0]

                if cmd == "push":
                    asm_code.append(self.handle_push(parts[1], parts[2]))
                elif cmd == "pop":
                    asm_code.append(self.handle_pop(parts[1], parts[2]))
                elif cmd in ["add", "sub", "neg", "eq", "gt", "lt", "and", "or", "not"]:
                    asm_code.append(self.handle_arithmetic(cmd))
                elif cmd == "label":
                    asm_code.append(f"({self.current_func}${parts[1]})")
                elif cmd == "goto":
                    asm_code.append(f"@{self.current_func}${parts[1]}\n0;JMP")
                elif cmd == "if-goto":
                    asm_code.append(f"@SP\nAM=M-1\nD=M\n@{self.current_func}${parts[1]}\nD;JNE")
                elif cmd == "function":
                    self.current_func = parts[1]
                    asm_code.append(f"({parts[1]})")
                    for _ in range(int(parts[2])):
                        asm_code.append("@0\nD=A\n@SP\nA=M\nM=D\n@SP\nM=M+1")
                elif cmd == "call":
                    asm_code.append(self.handle_call(parts[1], parts[2]))
                elif cmd == "return":
                    asm_code.append(self.handle_return())

        with open(self.asm_filename, "w") as f:
            f.write("\n".join(asm_code))

    #Generate assembly code for push operations
    def handle_push(self, segment, index):
        if segment == "constant":
            code = f"@{index}\nD=A"
        elif segment == "static":
            code = f"@{self.base_name}.{index}\nD=M"
        elif segment == "temp":
            code = f"@{int(index) + 5}\nD=M"
        elif segment == "pointer":
            code = f"@{'THIS' if index == '0' else 'THAT'}\nD=M"
        elif segment in ["local", "argument", "this", "that"]:
            seg_map = {"local":"LCL", "argument":"ARG", "this":"THIS", "that":"THAT"}
            base = seg_map[segment]
            code = f"@{index}\nD=A\n@{base}\nA=D+M\nD=M"

        return code + "\n@SP\nA=M\nM=D\n@SP\nM=M+1"

    #Generate assembly code for pop operations
    def handle_pop(self, segment, index):
        if segment == "static":
            return f"@SP\nAM=M-1\nD=M\n@{self.base_name}.{index}\nM=D"
        elif segment == "temp":
            return f"@SP\nAM=M-1\nD=M\n@{int(index)+5}\nM=D"
        elif segment == "pointer":
            return f"@SP\nAM=M-1\nD=M\n@{'THIS' if index == '0' else 'THAT'}\nM=D"
        elif segment in ["local", "argument", "this", "that"]:
            seg_map = {"local":"LCL", "argument":"ARG", "this":"THIS", "that":"THAT"}
            base = seg_map[segment]
            return (f"@{index}\nD=A\n@{base}\nD=D+M\n@R13\nM=D\n"
                    f"@SP\nAM=M-1\nD=M\n@R13\nA=M\nM=D")

    #Generate assembly for arithmetic and logic operations
    def handle_arithmetic(self, op):
        if op == "neg":
            return "@SP\nA=M-1\nM=-M"
        if op == "not":
            return "@SP\nA=M-1\nM=!M"

        code = "@SP\nAM=M-1\nD=M\n@SP\nA=M-1"

        if op == "add": return code + "\nM=D+M"
        if op == "sub": return code + "\nM=M-D"
        if op == "and": return code + "\nM=D&M"
        if op == "or":  return code + "\nM=D|M"

        self.label_count += 1
        lbl = f"L{self.label_count}"

        jump = {"eq":"JEQ", "gt":"JGT", "lt":"JLT"}[op]

        return (code + f"\nD=M-D\n@TRUE_{lbl}\nD;{jump}\n"
                f"@SP\nA=M-1\nM=0\n@END_{lbl}\n0;JMP\n"
                f"(TRUE_{lbl})\n@SP\nA=M-1\nM=-1\n(END_{lbl})")

    #Generate assembly code for function calls
    def handle_call(self, func, n_args):
        self.call_count += 1
        ret = f"{func}$ret.{self.call_count}"

        return (f"@{ret}\nD=A\n@SP\nA=M\nM=D\n@SP\nM=M+1\n"
                f"@LCL\nD=M\n@SP\nA=M\nM=D\n@SP\nM=M+1\n"
                f"@ARG\nD=M\n@SP\nA=M\nM=D\n@SP\nM=M+1\n"
                f"@THIS\nD=M\n@SP\nA=M\nM=D\n@SP\nM=M+1\n"
                f"@THAT\nD=M\n@SP\nA=M\nM=D\n@SP\nM=M+1\n"
                f"@{n_args}\nD=A\n@5\nD=D+A\n@SP\nD=M-D\n@ARG\nM=D\n"
                f"@SP\nD=M\n@LCL\nM=D\n"
                f"@{func}\n0;JMP\n({ret})")

    #Generate assembly code for function returns
    def handle_return(self):
        return ("@LCL\nD=M\n@R14\nM=D\n"
                "@5\nD=A\n@R14\nA=M-D\nD=M\n@R15\nM=D\n"
                "@SP\nAM=M-1\nD=M\n@ARG\nA=M\nM=D\n"
                "@ARG\nD=M+1\n@SP\nM=D\n"
                "@R14\nAM=M-1\nD=M\n@THAT\nM=D\n"
                "@R14\nAM=M-1\nD=M\n@THIS\nM=D\n"
                "@R14\nAM=M-1\nD=M\n@ARG\nM=D\n"
                "@R14\nAM=M-1\nD=M\n@LCL\nM=D\n"
                "@R15\nA=M\n0;JMP")