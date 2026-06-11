# Hack VM Translator & Matrix MAC Operations
**Course:** DA2304: Introduction to Computer Systems (Assignment 2)  
**By:** Krish Yadav (DA24B043)  

## What's This Project About?
I built a VM Translator in Python that takes Hack VM code (`.vm` files) and converts it into Hack Assembly (`.asm`) code. It handles all the stack operations, memory management, loops/conditionals, and function calls with proper frame setup. basically everything needed to run programs on the Hack computer.

Also included are two different approaches to doing matrix multiply-accumulate (MAC) operations. I wanted to see how different algorithmic choices affect the code output.


## What You Need
**Python 3.x:** That's it! Just run the script from the `src/` folder. No pip packages needed since we only use built-in stuff like `sys` and `os`.


## Directory Structure
DA2304_Assignment2_DA24B043 -- src - main.py  
                                   - HackVM.py # Core translation logic and pointer math
                                  
                            -- readme.md
                            -- A_matmul.vm # MAC logic using Matrix.matmul
                            -- B_rowxcol.vm # MAC logic using Math.multiply (Dot Product)
                            -- SimpleAdd.vm 
                            -- StackTest.vm
                            -- PointerTest.vm
                            -- KrishYadav_DA24B043.pdf # part 2 answers
