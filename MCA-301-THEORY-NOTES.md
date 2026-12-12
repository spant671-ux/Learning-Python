# 📘 MCA-301: Python Programming — Detailed Theory Exam Guide

A complete, easy-to-understand, exam-focused guide covering **100% of Units I–IV** of the **MCA Semester 3 (`MCA-301`)** syllabus. Every topic is written with **simple intuition**, **exam-ready definitions**, **comparison tables**, **step-by-step explanations**, and **short code examples with outputs** that you can easily remember and write in 5-mark and 10-mark exam answers.

---

## 📑 Table of Contents
- [Unit I: Fundamentals, Data Types & Decision Statements](#unit-i-fundamentals-data-types--decision-statements)
- [Unit II: Loops, Data Structures, Searching/Sorting, Functions & Modules](#unit-ii-loops-data-structures-searchingsorting-functions--modules)
- [Unit III: File Handling, OOP & Exception Handling](#unit-iii-file-handling-oop--exception-handling)
- [Unit IV: Databases & Python for Data Analysis](#unit-iv-databases--python-for-data-analysis)

---

# Unit I: Fundamentals, Data Types & Decision Statements

## 1. Introduction, History & Features of Python
* **What is Python?** Python is a high-level, general-purpose, interpreted, dynamically typed, and object-oriented programming language.
* **History**:
  * Conceived in the late 1980s and created by **Guido van Rossum** at Centrum Wiskunde & Informatica (CWI) in the Netherlands.
  * First released in **February 1991** (named after the BBC comedy show *Monty Python's Flying Circus*, not the snake).
  * **Python 2.0** (2000) introduced list comprehensions & garbage collection; **Python 3.0** (2008) modernized the language (e.g., `print()` as a function, Unicode strings by default).
* **Key Features (Exam Favorite — Write any 6)**:
  1. **Simple & Easy to Learn**: English-like syntax; uses clean indentation instead of `{}` braces or `;` semicolons.
  2. **Interpreted**: Code is executed line-by-line by the **Python Virtual Machine (PVM)** without a separate manual compilation step, making debugging fast.
  3. **Dynamically Typed**: You don't declare variable types (`int x = 5`). Python figures out the type automatically at runtime (`x = 5`, later `x = "Hi"`).
  4. **Platform Independent (Portable)**: Python bytecode (`.pyc`) runs on Windows, Linux, and macOS without changing your code.
  5. **Free & Open Source**: Anyone can download, inspect, and distribute Python freely.
  6. **Extensive Standard Library ("Batteries Included")**: Built-in modules for math, files, databases (`sqlite3`), networking, and data science (`numpy`, `pandas`).
  7. **Multi-Paradigm**: Supports procedural, object-oriented (OOP), and functional programming (`lambda`, `map`).

---

## 2. Character Set, Identifiers, Keywords, Indentation & Comments
* **Character Set**: The set of valid characters Python recognizes:
  * **Letters**: `A–Z`, `a–z`
  * **Digits**: `0–9`
  * **Special Symbols**: `+`, `-`, `*`, `/`, `_`, `=`, `(`, `)`, `[`, `]`, `{`, `}`, `@`, etc.
  * **Whitespace**: Space, Tab, Newline.
* **Keywords**: Reserved words whose meanings are fixed by Python. They **cannot** be used as variable or function names (e.g., `if`, `else`, `elif`, `for`, `while`, `def`, `class`, `return`, `import`, `True`, `False`, `None`, `try`, `except`).
* **Identifiers**: User-defined names given to variables, functions, classes, and modules.
  * **5 Rules for Valid Identifiers**:
    1. Must begin with a letter (`A-Z`, `a-z`) or an underscore (`_`).
    2. **Cannot** start with a digit (`1name` ❌, `name1` ✅).
    3. Can only contain letters, digits, and underscores (no spaces or symbols like `@`, `$`, `-`).
    4. Case-sensitive (`age`, `Age`, and `AGE` are 3 different identifiers).
    5. Cannot be a Python keyword (`class = 5` ❌).
* **Indentation**: Leading whitespace at the start of a line (standard **4 spaces**). Unlike C/Java which use `{ }`, Python uses indentation to group statements inside `if`, loops, functions, and classes. Wrong indentation raises `IndentationError`.
* **Comments**: Human-readable notes ignored by the Python interpreter.
  * **Single-line comment**: Starts with `#`
  * **Multi-line comment / Docstring**: Enclosed in triple quotes `""" ... """` or `''' ... '''`

---

## 3. Command Line Arguments
* **Simple Idea**: Instead of typing inputs after the program starts (`input()`), you pass values right next to the command when running the file in the terminal.
* Python stores all command-line arguments as **strings** inside a list called **`sys.argv`** (from the built-in `sys` module):
  * `sys.argv[0]` = always the **name of the Python script**
  * `sys.argv[1]`, `sys.argv[2]`, ... = the arguments passed by the user

```python
import sys

# Terminal command: python add.py 10 20
print("Script Name:", sys.argv[0])     # Output: add.py
num1 = int(sys.argv[1])                # Converts "10" -> 10
num2 = int(sys.argv[2])                # Converts "20" -> 20
print("Sum:", num1 + num2)             # Output: Sum: 30
```

---

## 4. `print()`, `input()` & `eval()` Functions
* **`print(*objects, sep=' ', end='\n')`**: Displays output on the screen.
  * `sep`: Separator placed between multiple values (default is space `' '`).
  * `end`: Character printed at the end (default is newline `'\n'`).
* **`input(prompt)`**: Pauses execution, waits for keyboard input, and **always returns a `str`**. You must typecast (`int()`, `float()`) for math.
* **`eval(expression)`**: Takes a string containing a valid Python expression, evaluates it, and returns the exact result/data type (`int`, `float`, `list`, etc.).

```python
name = input("Enter name: ")               # Returns str, e.g., "Sans"
age = int(input("Enter age: "))            # Converts str -> int

# eval() evaluates expressions dynamically:
ans = eval(input("Enter math expr: "))     # User types: 10 + 5 * 2 -> returns 20 (int)
lst = eval("[1, 2, 3]")                    # Returns actual list [1, 2, 3]
print(name, age, ans, sep=" | ")
```

---

## 5. Operators & Expressions
* **Expression**: A combination of operands (variables/constants) and operators that produces a single value (e.g., `a + b * 2`).
* **Assignment Operator (`=`)**: Assigns right-hand value to left-hand variable (`x = 10`). Compound assignments update in place (`x += 5` means `x = x + 5`).

| Category | Operators | Example & Meaning |
| :--- | :--- | :--- |
| **Arithmetic** | `+`, `-`, `*`, `/`, `//`, `%`, `**` | `10 / 4` $\rightarrow$ `2.5` (float), `10 // 4` $\rightarrow$ `2` (floor int), `10 % 3` $\rightarrow$ `1` (remainder), `2 ** 3` $\rightarrow$ `8` (power) |
| **Comparison** | `==`, `!=`, `>`, `<`, `>=`, `<=` | Compares two values and returns `True` or `False` |
| **Logical** | `and`, `or`, `not` | `and` (both True), `or` (at least one True), `not` (flips boolean) |
| **Membership** | `in`, `not in` | Checks if an item exists in a sequence (`'a' in 'cat'` $\rightarrow$ `True`) |
| **Identity** | `is`, `is not` | Checks if two variables refer to the **exact same object in memory** |

---

## 6. Data Types, Variables, Mutable vs. Immutable & Namespaces
* **Core Numeric Data Types**:
  * **`int`**: Whole numbers of unlimited precision (`10`, `-99`).
  * **`float`**: Floating-point decimal numbers (`3.14`, `-0.05`).
  * **`complex`**: Numbers with real and imaginary parts (`3 + 4j`, where `j` is $\sqrt{-1}$).
* **Variables**: Named references pointing to objects in memory.

### Mutable vs. Immutable Variables (Very Important Exam Question!)
* **Simple Analogy**:
  * **Immutable** is like writing in **permanent pen**: to change the value, you must get a **new** piece of paper (a new memory object is created).
  * **Mutable** is like writing on a **whiteboard**: you can erase and modify items **in-place** on the same board (same memory address).

| Feature | Mutable Types | Immutable Types |
| :--- | :--- | :--- |
| **Meaning** | Can be modified after creation | Cannot be modified after creation |
| **Memory Address (`id()`)** | Stays the **same** after modification | Changes (**new object** created) on reassignment |
| **Examples** | `list`, `dict`, `set` | `int`, `float`, `complex`, `str`, `tuple`, `bool` |

```python
# Immutable (str / int):
x = 10
print(id(x))      # e.g., 140701...
x = x + 5         # New object (15) created at a DIFFERENT memory address
print(id(x))

# Mutable (list):
nums = [1, 2, 3]
print(id(nums))   # e.g., 210452...
nums.append(4)    # Modified in-place -> SAME memory address!
print(id(nums))
```

### Namespaces & Variable Scope (LEGB Rule)
* **Namespace**: A dictionary-like container mapping every identifier (name) to its corresponding object in memory. It prevents naming conflicts across functions and files.
* **LEGB Rule (Order Python searches for a variable)**:
  1. **L — Local**: Inside the current function.
  2. **E — Enclosing**: Inside an outer (enclosing) nested function.
  3. **G — Global**: At the top level of the module/script.
  4. **B — Built-in**: Python's predefined names (`print`, `len`, `int`).

---

## 7. Decision Statements (Control Flow)
* **Boolean Type (`bool`)**: Has only two values: `True` and `False`.
* **4 Control Flow Forms**:
  1. **`if` statement**: Executes a block only if the condition is `True`.
  2. **`if-else` statement**: Chooses between two mutually exclusive paths.
  3. **Multi-way `if-elif-else`**: Checks multiple conditions in order; runs the **first** `True` branch and skips the rest.
  4. **Nested Conditionals**: An `if` statement placed inside another `if`/`else` block.

```python
marks = 84

if marks >= 90:
    print("Grade: A+")
elif marks >= 75:               # Multi-way decision
    if marks >= 80:             # Nested conditional
        print("Grade: A")
    else:
        print("Grade: B+")
else:
    print("Grade: B or below")
# Output: Grade: A
```

---

# Unit II: Loops, Data Structures, Searching/Sorting, Functions & Modules

## 1. Loop Control Statements
* **`while` Loop**: Entry-controlled loop that repeats as long as the condition is `True`. Best when the number of iterations is unknown beforehand.
* **`range(start, stop, step)`**: Generates integers from `start` (inclusive, default `0`) up to `stop` (**exclusive**), incrementing by `step` (default `1`).
* **`for` Loop**: Iterates over every element in a sequence (`list`, `str`, `tuple`, `range`).
* **Nested Loops**: A loop inside another loop (for every 1 iteration of the outer loop, the inner loop runs completely).
* **Infinite Loop**: A loop whose condition never becomes `False` (e.g., `while True:` without a `break`).

### `break` vs. `continue` vs. `pass` (Classic Exam Comparison!)
| Keyword | Effect on Loop / Code | Example Use Case |
| :--- | :--- | :--- |
| **`break`** | **Immediately exits** the entire loop | Stop searching once target is found |
| **`continue`** | **Skips only the current iteration** and jumps to the next | Skip printing negative or even numbers |
| **`pass`** | **Does nothing** (empty placeholder statement) | Avoid `IndentationError` inside an empty function/loop |

```python
for i in range(1, 6):
    if i == 2:
        continue        # Skips 2
    if i == 5:
        break           # Stops loop at 5
    print(i, end=" ")   # Output: 1 3 4

def todo_later():
    pass                # Placeholder so Python doesn't raise an error
```

---

## 2. Strings (`str`)
* **Definition**: An **immutable** sequence of Unicode characters enclosed in `'...'`, `"..."`, or `"""..."""`.
* **Indexing**: Positive indexing starts at `0` (left $\rightarrow$ right); negative indexing starts at `-1` (right $\rightarrow$ left).
* **Slicing (`s[start : stop : step]`)**: Extracts a substring (`stop` index is excluded).

```python
s = "PYTHON"
print(s[0], s[-1])      # P N
print(s[1:4])           # YTH (indices 1, 2, 3)
print(s[::-1])          # NOHTYP (reverse string)
print(s.lower(), s.replace("P", "J"))  # python JYTHON
```

---

## 3. Lists (`list`) — Operations, Searching & Sorting
* **Definition**: A **mutable, ordered** collection that allows duplicate and mixed-type elements (`L = [10, 20, "Hi"]`).
* **Inbuilt Functions & Methods**:
  * **Functions**: `len(L)`, `sum(L)`, `max(L)`, `min(L)`, `sorted(L)`.
  * **Methods**: `L.append(x)` (adds at end), `L.insert(i, x)` (inserts at index `i`), `L.extend(L2)`, `L.pop(i)` (removes by index), `L.remove(x)` (removes first value `x`), `L.sort()`.

### Searching Algorithms (Exam Programs)
1. **Linear Search** ($O(n)$): Checks each element one-by-one from index `0` until the target is found. Works on **both sorted and unsorted** lists.
2. **Binary Search** ($O(\log n)$): Repeatedly divides a **SORTED** list in half, comparing the target with the middle element (`mid`). Much faster than Linear Search on large lists.

```python
# 1. Linear Search
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# 2. Binary Search (List MUST be sorted!)
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1       # Search right half
        else:
            high = mid - 1      # Search left half
    return -1
```

### Sorting Algorithms (Exam Programs)
1. **Bubble Sort**: Compares adjacent elements (`arr[j]` and `arr[j+1]`) and swaps them if out of order. Largest elements "bubble" to the end in each pass.
2. **Selection Sort**: Finds the **smallest** element in the unsorted part and swaps it into its correct position at the front.
3. **Insertion Sort**: Builds the sorted list one item at a time by picking each element (`key`) and shifting larger elements right to insert it into place (like sorting playing cards).

```python
# 1. Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# 2. Selection Sort
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

# 3. Insertion Sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
```

---

## 4. Dictionaries, Tuples & Sets

| Feature | List `[ ]` | Tuple `( )` | Set `{ }` | Dictionary `{k: v}` |
| :--- | :--- | :--- | :--- | :--- |
| **Mutable?** | Yes | **No** | Yes | Yes |
| **Ordered?** | Yes | Yes | **No** | Yes (Python 3.7+) |
| **Duplicates?** | Yes | Yes | **No** | Keys: **No**, Values: Yes |
| **Key/Element Rule** | Any type | Any type | **Hashable only** | Keys: **Hashable only** |

* **Dictionaries (`dict`)**:
  * **Need**: Fast $O(1)$ lookup by meaningful names/keys (e.g., `student["roll_no"]`) instead of guessing numeric indices.
  * **Operations**: Creation (`d = {"name": "Aman", "age": 20}`), Addition/Update (`d["city"] = "Delhi"`), Retrieval (`d.get("name")` — safe, avoids `KeyError`), Deletion (`del d["age"]`, `d.pop("city")`, `d.clear()`).
* **Tuples (`tuple`)**:
  * **Immutable** ordered sequence. Single-item tuple needs a trailing comma: `t = (5,)`.
  * **Operations & Inbuilt Functions**: Indexing, slicing, `+`, `*`, `len(t)`, `max(t)`, `min(t)`, `t.count(x)`, `t.index(x)`.
* **Sets (`set`)**:
  * Unordered collection of **unique** items (`s = {1, 2, 3}`; empty set MUST use `set()` since `{}` creates a `dict`).
  * **Operations**: `.add()`, `.remove()`, `.discard()`, Union (`A | B`), Intersection (`A & B`), Difference (`A - B`), Symmetric Difference (`A ^ B`).

---

## 5. Functions, Parameters, Scope, Recursion & `lambda`
* **Inbuilt vs. User-Defined Functions**: Predefined (`len()`, `max()`, `abs()`) vs. custom functions defined with `def`.
* **`main()` Function Pattern**:
  ```python
  def main():
      print("Program started!")

  if __name__ == "__main__":  # Runs only when executed directly, not when imported
      main()
  ```
* **Formal vs. Actual Parameters**:
  * **Formal Parameters**: Variables listed inside the function definition (`def add(a, b):` $\rightarrow$ `a`, `b`).
  * **Actual Parameters (Arguments)**: Real values passed when calling the function (`add(10, 20)` $\rightarrow$ `10`, `20`).
* **Default Parameters**: Provide fallback values (`def greet(name="Guest"):`). Must always come **after** non-default parameters.
* **Local vs. Global Variables**:
  * **Local**: Defined inside a function; destroyed when the function exits.
  * **Global**: Defined outside all functions; accessible anywhere. Use the **`global`** keyword to modify a global variable inside a function.
* **Recursion**: A technique where a function calls **itself** to solve a smaller subproblem until it hits a **base case** (stopping condition).
* **Passing Functions as Data & `lambda`**:
  * Functions are first-class objects in Python—they can be assigned to variables and passed as arguments to other functions.
  * **`lambda`**: An anonymous, single-expression one-line function: `lambda args: expression`.

```python
# 1. Global keyword example
count = 0
def increment():
    global count
    count += 1

# 2. Recursion: Factorial (5! = 5 * 4 * 3 * 2 * 1 = 120)
def factorial(n):
    if n == 0 or n == 1:          # Base Case (stops recursion)
        return 1
    return n * factorial(n - 1)   # Recursive Case

# 3. Lambda & Passing Function as Data
square = lambda x: x * x
def apply_func(fn, value):
    return fn(value)

print("5! =", factorial(5))       # 120
print("Apply:", apply_func(square, 4))  # 16
```

---

## 6. Modules & Packages
* **Module**: Any `.py` file containing Python functions, classes, and variables. Helps organize large programs into reusable files.
  * **Creating & Importing Your Own Module**:
    1. Save `math_utils.py`: `def add(a, b): return a + b`
    2. In `main.py`: `import math_utils` $\rightarrow$ `math_utils.add(2, 3)` (or `from math_utils import add`).
* **Package**: A folder containing multiple related `.py` modules plus a special **`__init__.py`** file (which marks the folder as a Python package).
  * **Example**: `from my_package import math_utils`

---

# Unit III: File Handling, OOP & Exception Handling

## 1. File Handling Operations & `seek()`
* **Why Files?** RAM is temporary (volatile); files store data permanently on disk.
* **File Modes**:
  * `'r'`: Read (default; error if file missing).
  * `'w'`: Write (creates if missing; **erases/overwrites** existing file!).
  * `'a'`: Append (adds to end; preserves existing data).
  * `'r+'` / `'w+'` / `'a+'`: Read + Write modes.
* **Reading Methods**:
  * `f.read(n)`: Reads entire file (or `n` characters) as one string.
  * `f.readline()`: Reads one single line at a time.
  * `f.readlines()`: Returns a **list** of all lines.
* **Writing Methods**: `f.write(str)` writes one string; `f.writelines(list_of_strings)` writes multiple strings.
* **File Pointer (`tell()` & `seek()`)**:
  * `f.tell()`: Returns the current cursor/pointer position in bytes.
  * `f.seek(offset)`: Moves the file pointer to a specific byte position (e.g., `f.seek(0)` rewinds to the start).

```python
with open("notes.txt", "w+") as f:
    f.write("Hello Python\nMCA Sem 3")
    print("Pointer at:", f.tell())   # e.g., 23
    f.seek(0)                        # Rewind pointer to beginning
    print(f.readline())              # Output: Hello Python
```

---

## 2. Object-Oriented Programming (OOP)
* **Overview**: OOP organizes code around **objects** (real-world entities combining data + behavior) rather than just functions.
* **Class & Object**: A **class** is the blueprint (`class Student:`); an **object** is a real instance (`s1 = Student()`).
* **Accessing Attributes**: Using dot notation (`s1.name`) or `getattr(s1, 'name')`, `setattr()`, `hasattr()`, `delattr()`.
* **Class Variables vs. Instance Variables**:
  * **Class Variable**: Defined inside the class, outside `__init__`. Shared by **all** objects (`college = "ABC"`).
  * **Instance Variable**: Defined with `self.` inside `__init__`. Unique to **each** object (`self.name = name`).
* **Built-In Class Attributes** (Common Exam Question!): Every Python class automatically has 5 built-in attributes:
  1. `ClassName.__doc__`: Class documentation string.
  2. `ClassName.__name__`: Name of the class.
  3. `ClassName.__module__`: Module name where the class is defined (`'__main__'`).
  4. `ClassName.__bases__`: Tuple of parent base classes.
  5. `ClassName.__dict__`: Dictionary containing the class's namespace (attributes & methods).
* **Destroying Objects (`__del__` & Garbage Collection)**:
  * Python automatically frees unused objects from memory using **Reference Counting** and a **Garbage Collector**.
  * The **destructor** method `def __del__(self):` is called automatically right before an object is destroyed (e.g., via `del obj` or when the program ends).
* **Inheritance & `super()`**: Child class inherits parent attributes and methods; `super().__init__(...)` calls the parent constructor.
* **Polymorphism & Method Overriding**: Same method name behaves differently across classes; a child class overrides a parent method with its own implementation.
* **Operator Overloading**: Giving custom meaning to standard operators (`+`, `-`, `*`) for user-defined classes using dunder methods (`__add__`, `__sub__`).

```python
class Vector:
    """2D Vector class."""
    count = 0                        # Class variable

    def __init__(self, x, y):
        self.x = x                   # Instance variable
        self.y = y
        Vector.count += 1

    def __add__(self, other):        # Operator Overloading (+)
        return Vector(self.x + other.x, self.y + other.y)

    def __del__(self):               # Destructor
        print("Vector destroyed")

v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = v1 + v2                         # Calls v1.__add__(v2) -> Vector(6, 8)
print(v3.x, v3.y)                    # Output: 6 8
print(Vector.__name__, Vector.__doc__)
```

---

## 3. Exception Handling
* **What is an Exception?** A runtime error that disrupts normal program flow (unlike a `SyntaxError`, which happens before execution).
* **Common Standard Exceptions**:
  * `ZeroDivisionError`: Dividing by `0`.
  * `ValueError`: Right type, wrong value (`int("abc")`).
  * `TypeError`: Incompatible types (`"5" + 5`).
  * `IndexError` / `KeyError`: Out-of-bounds list index / missing dict key.
  * `FileNotFoundError`: Opening a non-existent file in `'r'` mode.
* **`try-except-else` (and `finally`)**:
  * `try`: Code that might fail.
  * `except`: Runs if a matching error occurs.
  * `else`: Runs **only if NO error** occurred in `try`.
  * `finally`: **Always** runs (ideal for closing files/DB connections).
* **User-Defined Exceptions**: Custom exceptions created by inheriting from Python's built-in `Exception` class and raised using `raise`.

```python
class NegativeMarksError(Exception):   # User-defined exception
    pass

try:
    m = int(input("Enter marks: "))
    if m < 0:
        raise NegativeMarksError("Marks cannot be negative!")
except NegativeMarksError as e:
    print("Custom Error:", e)
except ValueError:
    print("Invalid number entered!")
else:
    print("Marks recorded:", m)
```

---

# Unit IV: Databases & Python for Data Analysis

## 1. Databases in Python (`sqlite3` / DB-API)
* **DDL vs. DML**:
  * **DDL (Data Definition Language)**: Defines table structure (`CREATE`, `ALTER`, `DROP`).
  * **DML (Data Manipulation Language)**: Modifies/queries table data (`INSERT`, `UPDATE`, `DELETE`, `SELECT`).
* **5-Step Python Database Workflow**:
  1. **Connect**: `conn = sqlite3.connect("school.db")`
  2. **Cursor**: `cur = conn.cursor()` (object used to run SQL commands)
  3. **Execute SQL**: `cur.execute("...")`
  4. **Commit**: `conn.commit()` (saves INSERT/UPDATE/DELETE permanently)
  5. **Close**: `conn.close()`

```python
import sqlite3

conn = sqlite3.connect("college.db")
cur = conn.cursor()

# DDL: Create table
cur.execute("CREATE TABLE IF NOT EXISTS students (id INT, name TEXT)")

# DML: Create, Read, Update, Delete (CRUD)
cur.execute("INSERT INTO students VALUES (1, 'Riya')")
cur.execute("UPDATE students SET name='Riya Sharma' WHERE id=1")
cur.execute("SELECT * FROM students")
print("Rows:", cur.fetchall())
cur.execute("DELETE FROM students WHERE id=1")

conn.commit()
conn.close()
```

---

## 2. NumPy (Numerical Python)
* **Why NumPy?** Provides the `ndarray` (N-dimensional homogeneous array) stored in contiguous memory, making numerical math 10–100x faster than Python lists.
* **Key Syllabus Topics**:
  1. **Creating Arrays & Scalars**: `np.array([1, 2, 3])`, `np.zeros((2, 3))`, `np.ones((2, 2))`, `np.arange(0, 10, 2)`. Scalar operations apply to every element (`arr * 2`).
  2. **Indexing & Slicing**: `arr[0]`, `mat[1, 2]`, `mat[:, 1]` (all rows, col 1), boolean filtering `arr[arr > 5]`.
  3. **Array Transposition**: Swaps rows and columns via `mat.T` or `np.transpose(mat)`.
  4. **Universal Array Functions (`ufunc`)**: Fast element-wise mathematical functions that operate on entire arrays at once — `np.sqrt()`, `np.exp()`, `np.sin()`, `np.add()`, `np.maximum()`.
  5. **Array Processing**: `np.sum()`, `np.mean()`, `np.std()`, `np.sort()`, `np.where(cond, x, y)`.
  6. **Array Input & Output**:
     * Binary (`.npy`): `np.save("arr.npy", a)` and `np.load("arr.npy")`
     * Text (`.txt`/`.csv`): `np.savetxt("arr.txt", a)` and `np.loadtxt("arr.txt")`

```python
import numpy as np

a = np.array([[1, 4], [9, 16]])
print("Transpose:\n", a.T)            # [[1, 9], [4, 16]]
print("ufunc sqrt:\n", np.sqrt(a))    # [[1., 2.], [3., 4.]]
print("Mean:", np.mean(a))            # 7.5
np.save("data.npy", a)                # Save array to disk
b = np.load("data.npy")               # Load array from disk
```

---

## 3. Pandas (Data Analysis Library)
* **3 Core Data Structures**:
  1. **`Series`**: 1D labeled array (like a single Excel column).
  2. **`DataFrame`**: 2D labeled table with rows and columns (like an Excel sheet or SQL table).
  3. **`Panel`**: 3D labeled container (`items`, `major_axis`, `minor_axis`). *(Note: Removed/deprecated in modern Pandas in favor of MultiIndex DataFrames, but still appears in theory syllabi.)*
* **Index Objects**: Immutable sequence storing axis labels (`df.index`, `df.columns`).
* **Re-indexing**: `s.reindex(['a', 'b', 'c', 'd'], fill_value=0)` aligns data to a new set of labels (inserts `NaN` or `fill_value` for missing labels).
* **Iteration**: `for idx, row in df.iterrows():` iterates row-by-row; `df.itertuples()` is a faster tuple-based alternative.
* **Sorting**: `df.sort_index()` sorts by row/column labels; `df.sort_values(by='Marks', ascending=False)` sorts by data values.

```python
import pandas as pd

s = pd.Series([10, 20], index=["a", "b"])
print(s.reindex(["a", "b", "c"], fill_value=0))

df = pd.DataFrame({"Name": ["Aman", "Riya"], "Marks": [78, 92]})
print(df.sort_values(by="Marks", ascending=False))

for idx, row in df.iterrows():
    print(row["Name"], "->", row["Marks"])
```

---

## 4. Matplotlib (Data Visualization)
* **Purpose**: Standard 2D plotting library (`import matplotlib.pyplot as plt`) used to visualize trends, comparisons, and distributions using line plots (`plt.plot`), bar charts (`plt.bar`), histograms (`plt.hist`), and scatter plots (`plt.scatter`).

```python
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 150, 130, 200]

plt.plot(months, sales, marker="o", color="blue")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.show()
```

---

## 5. Scikit-learn (`sklearn`) — Machine Learning Basics
* **Definition**: Python's primary Machine Learning library providing built-in datasets, classification/regression/clustering algorithms, and evaluation tools.
* **4-Step ML Pipeline**:
  1. **Loading a Dataset**: `from sklearn.datasets import load_iris`
  2. **Splitting Data**: `train_test_split(X, y, test_size=0.2)` (80% training, 20% testing)
  3. **Learning (Training)**: `model.fit(X_train, y_train)`
  4. **Predicting**: `preds = model.predict(X_test)`
* **Model Persistence**: Saving a trained model to disk so it can be reused later without retraining, using **`pickle`** or **`joblib`**.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import joblib

# 1. Load dataset & split
iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2)

# 2. Train (Learning) & Predict
model = DecisionTreeClassifier()
model.fit(X_train, y_train)
print("Predictions:", model.predict(X_test[:3]))

# 3. Model Persistence (Save & Reload)
joblib.dump(model, "iris_model.pkl")
saved_model = joblib.load("iris_model.pkl")
```
