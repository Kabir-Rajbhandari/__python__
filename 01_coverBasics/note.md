## Python

=> Python is a programming language.
=> It is a interpreted language (runs code line by line while program executes) via PVM (Python Virtual Machine).

=> Compiler vs Interpreter

- Compiler: A compiler translates an entire program into low-level languague/code (machine or assembly language) before it runs while,
- Interpreter: An interpreter translates and runs code line by line while the program executes.

### Python Virtual Machine (PVM)

- Code loop to iterate byte code
- Run time engine [each and every Programming Language have engine i.e. in JS - v8 engine, in python - PVM]
- Also known as Python Interpreter

### Byte Code

=> ByteCode and machine code are different layers of program execution. While both are low-level representations of source code, they differ in how they run and what hardware they target.
=> on Execution part: Bytecode runs inside a virtual machine or interpreter whereas the Machine code is executed direcly by the physical CPU.
Byte Code is not a machine code, Python specific interpretation,
=> cpython(standard implementation), jython, IronPython, Stackless, PyPy

### Basic Covers

In python, the Byte Code is mostly hidden, but can be visible when the import is done i.e. as we can see that we have imported function or "\*" from the hello_python.py, when it runs a new folder is created named as **pycache** with a file .pyc which is basically Byte Code

=> Byte Code: Low Level Language & Platform Independent

```python
    from hello_python import my_function;

    my_function("Passing Arguments");
```

![inner concept - byte code](../assets/diagram-1.jpg)

Python Statement

- A computer program is a list of instructions to be executed by a computer.
- In a programming language, these programming instructions are called statements.
- In Python, a statement usually ends when the line ends don't need to use a semicolon (;)

**About Python:**

Python is a popular programming language. It was created by **Guido van Rossum**, and released in **1991**.

Why Python: Python can be treated in a procedural way, an object-oriented way or a functional way.

Uses for:

→ Web development (server-side),

→ software development,

→ mathematics,

→ system scripting.

Python can do:

- can be used on a server to create web applications.
- can be used alongside software to create workflows.
- can connect to database systems. It can also read and modify files.
- can be used to handle big data and perform complex mathematics.
- can be used for rapid prototyping, or for production-ready software development.

python extension (.py), for naming convention of a file mostly coders uses underscore convention ⇒ “hello_python.py” instead of camelCase (”helloPython.py”)..

use “#” for comment,

print(”Hello World”);

both (python & py) are python command line

to check the installed python version in a local device, → [python —-version]

to run file from the terminal (dedicated folder path): python/py hello_python.py

# define function:

def my_function():

print (”Something that is in your mind..”);

my_funcion();

# import any function from the file:

# from <filename [without extension] import <functionName> > i.e. from hello_python import my_function or \* (all)

- while running that file, a new folder is created named as [__pycache__]

PVM (Python Virtual Machine) - software that runs a continuous loop, execute the file

Module is a already written file code by others and to use it we need to import it ..

Data Types: Data types are the types of the data that can be stored in a variable.

### Immutable and Mutable Data Types

- Immutable Data Types
  - String
  - Integer
  - Bytes
  - Boolean
  - Tuple
  - Floating-Point Numbers
- Mutable Data Types
  - List
  - Dictionary
  - Set
  - Array
  - User-defined Class

Immutable cannot be changed after creation, whereas the mutableis changed after creation.

![Immutable data types creation in memory slot (RAM)](../assets/immutable%20indepth.png)

Here you can see that, the x value is 10, and y is assigned to the x, whereas later on the value of x is assigned to 15, as in the memory new memory reference is assigned to the variables with new value while the output of both the variables x and y are different, x = 15, and y = 10, as y is pointing the same memory reference created on x = 10 value..
