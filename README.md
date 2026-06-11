# Hack VM Translator

A Python implementation of a Virtual Machine (VM) to Hack Assembly translator developed as part of the Nand2Tetris computer systems toolchain.

The translator converts Hack VM programs into Hack Assembly language, enabling execution on the Hack computer architecture. It supports stack operations, memory access commands, branching, function calls, function returns and bootstrap initialization.

---

## Project Overview

The Hack VM is an intermediate stack-based language used in the Nand2Tetris platform. Programs written in VM language cannot be executed directly on Hack hardware and must first be translated into Hack Assembly.

This project implements a complete VM translator that reads one or more `.vm` files and generates equivalent `.asm` code.

---

## Features

### Arithmetic and Logical Operations

Supported commands:

```text
add
sub
neg
eq
gt
lt
and
or
not
```

### Memory Access Commands

Supported segments:

```text
constant
local
argument
this
that
temp
pointer
static
```

### Program Flow Commands

```text
label
goto
if-goto
```

### Function Commands

```text
function
call
return
```

### Bootstrap Code

When a directory is provided, the translator automatically:

- Initializes the stack pointer
- Generates bootstrap code
- Calls `Sys.init`

---

## Project Structure

```text
hack-vm-translator/
│
├── src/
│   ├── main.py
│   └── HackVM.py
│
├── test-programs/
│   ├── SimpleAdd.vm
│   ├── StackTest.vm
│   ├── PointerTest.vm
│   ├── A_matmul.vm
│   └── B_rowxcol.vm
│
├── report.pdf
│
└── README.md
```

---

## Implementation Details

### main.py

Entry point of the translator.

Responsible for:

- Reading command-line arguments
- Loading VM files
- Invoking the translation process

### HackVM.py

Core translation engine.

Responsible for:

- Parsing VM commands
- Translating stack operations
- Handling memory segments
- Generating assembly code
- Managing labels
- Function call and return handling
- Bootstrap initialization

---

## How the Translator Works

```text
VM Program
     │
     ▼
Command Parsing
     │
     ▼
Instruction Translation
     │
     ▼
Assembly Generation
     │
     ▼
Hack Assembly (.asm)
```

---

## Requirements

- Python 3.8+
- No external libraries required

---

## Running the Translator

### Translate a Single VM File

```bash
python3 src/main.py SimpleAdd.vm
```

Output:

```text
SimpleAdd.asm
```

### Translate a Directory

```bash
python3 src/main.py test-programs/
```

Output:

```text
test-programs.asm
```

Bootstrap code is automatically generated when translating directories.

---

## Example Test Programs

### SimpleAdd.vm

Tests:

- Push
- Pop
- Arithmetic operations

### StackTest.vm

Tests:

- Stack manipulation
- Comparison operations

### PointerTest.vm

Tests:

- THIS and THAT pointers

### A_matmul.vm

Matrix multiply-accumulate implementation using matrix multiplication.

### B_rowxcol.vm

Matrix multiply-accumulate implementation using row-column dot products.

---

## Results

The translator successfully generates executable Hack Assembly programs that can be run using the Nand2Tetris CPU Emulator.

Supported functionality includes:

- Stack arithmetic
- Memory access
- Program flow
- Function calls
- Function returns
- Bootstrap initialization

---

## Technologies Used

- Python
- Stack-Based Virtual Machines
- Assembly Code Generation
- Nand2Tetris Architecture
- Computer Systems Design

---

## Author

Krish Yadav  
DA24B043  
IIT Madras
