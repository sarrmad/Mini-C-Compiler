====================================
MINI LANGUAGE COMPILER – README
====================================

Project Title:
--------------
Mini Language Compiler using Python

Author:
-------
Sarmad Ali

Course:
-------
Compiler Construction

Description:
------------
This project is a complete implementation of a Mini Language Compiler.
It follows the standard phases of compiler design and is written entirely
in Python.

The compiler processes a source file written in a simplified C-like
language (.mini) and produces multiple outputs including tokens, symbol
table, intermediate code, optimized code, register-based code, and
final target code.


------------------------------------
PROJECT DIRECTORY STRUCTURE
------------------------------------

.vscode/                  → VS Code configuration files
__pycache__/               → Python cache files
minlang-env/               → Python virtual environment

Assignment 1.docx          → Assignment documentation
notes.txt                  → Project notes
task.txt                   → Task description

Source Files:
-------------
compiler.py                → Main compiler driver
lexer.py                   → Lexical analyzer
parser.py                  → Syntax parsing logic
semantic_analyzer.py       → Semantic analysis & symbol table
ir_generator.py            → Intermediate representation generator
code_generator.py          → IR code generation
optimizer.py               → IR optimization
register_allocator.py      → Register allocation logic
target_codegen.py          → Target code generator
cli.py                     → Command-line interface (optional)

Input File:
-----------
test.mini                  → Mini language source code
clean_source.mini          → Source code after comment removal

Generated Output Files:
-----------------------
tokens.txt                 → Token stream
token_stats.txt            → Token statistics
lexical_errors.txt         → Lexical error report

symbol_table.txt            → Symbol table
semantic_analysis.txt       → Semantic analysis results

ir.txt                      → Intermediate representation (3-address code)
optimized_ir.txt            → Optimized IR
reg_ir.txt                  → Register-based IR
target_code.txt             → Final target code

reg.txt                     → Regex patterns
requirements.txt            → Project dependencies
setup.py                    → Project setup file
output.py                   → Python-equivalent output (testing)


------------------------------------
SUPPORTED LANGUAGE FEATURES
------------------------------------
✔ int data type  
✔ Variable declaration  
✔ Assignment statements  
✔ Arithmetic expressions (+, -, *, /)  
✔ if statement  
✔ return statement  
✔ main() function  


------------------------------------
EXAMPLE INPUT (test.mini)
------------------------------------

int main() {
    int x = 5;
    int y = 10;
    int z = x + y;
    return z;
}


------------------------------------
COMPILER PHASES
------------------------------------

1. Lexical Analysis
   - Implemented in lexer.py
   - Converts source code into tokens
   - Detects lexical errors

2. Syntax Analysis
   - Implemented in parser.py
   - Checks grammar structure

3. Semantic Analysis
   - Implemented in semantic_analyzer.py
   - Builds symbol table
   - Performs type checking

4. Intermediate Code Generation
   - Implemented in ir_generator.py / code_generator.py
   - Generates three-address code

5. Code Optimization
   - Implemented in optimizer.py
   - Performs constant folding
   - Removes redundant code

6. Register Allocation
   - Implemented in register_allocator.py
   - Assigns virtual registers

7. Target Code Generation
   - Implemented in target_codegen.py
   - Produces final register-based target code


------------------------------------
HOW TO RUN THE COMPILER
------------------------------------

1. Activate virtual environment (if used)
2. Open terminal in project directory
3. Run:

   python compiler.py

4. Output files will be generated automatically.


------------------------------------
LIMITATIONS
------------------------------------
- Only single function (main)
- No loops (for / while)
- No arrays or pointers
- Limited data types


------------------------------------
FUTURE ENHANCEMENTS
------------------------------------
- Loop support
- Function calls
- Assembly-level target code (MIPS / x86)
- Advanced optimizations
- Error recovery


------------------------------------
CONCLUSION
------------------------------------
This project demonstrates a full compiler pipeline from source code to
target code. It provides a strong foundation for understanding compiler
construction concepts and practical implementation.


====================================
END OF README
====================================
