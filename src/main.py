import sys
from HackVM import HackVM

def main():
    if len(sys.argv) < 2:
        print("Error: Please provide a .vm file or folder path.")
        return

    path = sys.argv[1]

    print(f"Translating {path}...")
    
    translator = HackVM(path)
    translator.translate()

    print("Done! .asm file generated.")

if __name__ == "__main__":
    main()