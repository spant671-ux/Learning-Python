# 📘 MCA-301: Python Programming — Complete Theory Exam Guide

A complete, exam-focused study guide covering **Units I to IV** of the **MCA Semester 3 (`MCA-301`)** syllabus. Every topic includes a clear **exam-ready definition**, **key points**, and a **short, memorable code example** you can easily write in theoretical answers.

---

## 📑 Table of Contents
- [Unit I: Fundamentals, Data Types & Decision Statements](#unit-i-fundamentals-data-types--decision-statements)
- [Unit II: Loops, Data Structures, Functions & Modules](#unit-ii-loops-data-structures-functions--modules)
- [Unit III: File Handling, OOP & Exception Handling](#unit-iii-file-handling-oop--exception-handling)
- [Unit IV: Databases & Python for Data Analysis](#unit-iv-databases--python-for-data-analysis)

---

# Unit I: Fundamentals, Data Types & Decision Statements

## 1. Introduction, History & Features of Python
* **Definition**: Python is a high-level, interpreted, dynamically typed, object-oriented programming language created by **Guido van Rossum** and first released in **1991** (named after *Monty Python's Flying Circus*).
* **Key Features**:
  1. **Simple & Readable**: English-like syntax using indentation instead of `{}`.
  2. **Interpreted**: Executes line-by-line via the Python Virtual Machine (PVM); no separate compilation step.
  3. **Dynamically Typed**: Variable types are determined at runtime (`x = 10` $\rightarrow$ `x = "Hi"`).
  4. **Platform Independent (Portable)**: Write once, run anywhere (Windows, Linux, macOS).
  5. **Extensive Standard Library & Open Source**: "Batteries included" with rich modules (`math`, `os`, `sqlite3`, `numpy`).
  6. **Multi-Paradigm**: Supports procedural, object-oriented, and functional programming.

## 2. Character Set, Identifiers, Keywords, Indentation & Comments
* **Character Set**: Valid characters recognized by Python — letters (`A-Z`, `a-z`), digits (`0-9`), special symbols (`+`, `-`, `*`, `_`, `@`, etc.), and whitespace.
* **Keywords**: Reserved words with predefined meanings that cannot be used as variable names (e.g., `if`, `else`, `for`, `while`, `def`, `class`, `return`, `True`, `False`, `None`).
* **Identifiers**: Names given to variables, functions, or classes.
  * **Rules**: Must start with a letter or `_` (never a digit); can contain letters, digits, `_`; case-sensitive (`age` $\neq$ `Age`); no spaces or special characters; cannot be a keyword.
* **Indentation**: Leading whitespace (standard **4 spaces**) used to define code blocks. Incorrect indentation raises `IndentationError`.
* **Comments**: Non-executable notes ignored by the interpreter. Single-line (`# comment`) and multi-line docstrings (`""" ... """`).

## 3. Command Line Arguments
* **Definition**: Inputs passed to a Python script from the terminal/command prompt at the time of execution, accessed using the built-in `sys` module's `sys.argv` list.
* `sys.argv[0]` is always the **script name**, and `sys.argv[1:]` are the arguments passed.
```python
import sys

# Run in terminal: python script.py 10 20
print("Script Name:", sys.argv[0])
a = int(sys.argv[1])
b = int(sys.argv[2])
print("Sum:", a + b)
```

## 4. `print()`, `input()` & `eval()` Functions
* **`print(*objects, sep=' ', end='\n')`**: Displays output to the screen.
* **`input(prompt)`**: Reads user input from the keyboard and **always returns a string (`str`)**.
* **`eval(expression)`**: Parses and evaluates a string as a valid Python expression and returns the actual result/type (`int`, `float`, `list`, etc.).
```python
name = input("Enter name: ")                 # Always returns str
age = int(input("Enter age: "))              # Typecasted to int
result = eval(input("Enter expression: "))   # e.g., "10 + 20 * 2" -> 50
print("Name:", name, "Result:", result, sep=" | ")
```

## 5. Operators & Expressions
* **Expression**: A valid combination of operands (values/variables) and operators that evaluates to a value.
* **Categories**:
  1. **Arithmetic**: `+`, `-`, `*`, `/` (float division), `//` (floor division), `%` (modulus/remainder), `**` (exponent).
  2. **Assignment**: `=`, `+=`, `-=`, `*=`, `/=`, `//=`, `%=`.
  3. **Comparison (Relational)**: `==`, `!=`, `>`, `<`, `>=`, `<=` (return `bool`).
  4. **Logical**: `and`, `or`, `not`.
  5. **Identity**: `is`, `is not` (checks if two variables point to the same memory object).
  6. **Membership**: `in`, `not in` (checks presence in a sequence/collection).

## 6. Data Types, Variables, Mutable vs Immutable & Namespaces
* **Numeric Data Types**:
  * `int`: Whole numbers (`10`, `-45`).
  * `float`: Decimal numbers (`3.14`, `-0.5`).
  * `complex`: Real + imaginary part (`3 + 4j`).
* **Mutable vs. Immutable Variables**:
  * **Mutable**: Content can be modified in-place at the same memory address (`list`, `dict`, `set`).
  * **Immutable**: Content cannot be modified after creation; reassignment creates a new object in memory (`int`, `float`, `complex`, `str`, `tuple`, `bool`).
```python
# Immutable example (new memory ID on change)
x = 10
x = x + 5         # Creates a new int object 15

# Mutable example (same memory ID)
lst = [1, 2, 3]
lst.append(4)     # Modifies existing list in-place
```
* **Namespaces & Scope (LEGB Rule)**:
  * A **Namespace** is a mapping (dictionary) from variable names to objects.
  * **LEGB Resolution Order**: **L**ocal (inside function) $\rightarrow$ **E**nclosing (outer function) $\rightarrow$ **G**lobal (module level) $\rightarrow$ **B**uilt-in (`len`, `print`).

## 7. Decision Statements (`if`, `else`, `elif`, Nested)
* **Boolean Type & Operators**: `bool` has two values: `True` and `False`. Combined using `and`, `or`, `not`.
* **`if`, `if-else`, `if-elif-else`, Nested `if`**:
```python
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:           # Multi-way decision
    if marks >= 80:         # Nested conditional
        print("Grade B+")
    else:
        print("Grade B")
else:
    print("Grade C")
```

---

# Unit II: Loops, Data Structures, Functions & Modules

## 1. Loop Control Statements
* **`while` Loop**: Repeats a block while a condition remains `True`.
* **`range(start, stop, step)`**: Generates a sequence of numbers (`stop` is exclusive).
* **`for` Loop**: Iterates over a sequence (`list`, `str`, `tuple`, `range`).
* **Nested Loops**: A loop inside another loop (e.g., printing 2D matrices or star patterns).
* **Infinite Loop**: A loop whose condition never becomes `False` (e.g., `while True:` without `break`).
* **`break`, `continue`, `pass`**:
  * `break`: Immediately terminates the loop.
  * `continue`: Skips the rest of the current iteration and jumps to the next iteration.
  * `pass`: Null/empty placeholder statement (does nothing; prevents syntax errors in empty blocks).
```python
for i in range(1, 6):
    if i == 2:
        continue    # Skips 2
    if i == 4:
        break       # Stops loop at 4
    print(i)        # Prints: 1, 3

def future_function():
    pass            # Empty placeholder
```

## 2. Strings (`str`)
* **Definition**: Immutable sequence of Unicode characters enclosed in quotes.
* **Indexing & Slicing**: `s[start : stop : step]` (positive index starts at `0`, negative starts at `-1`).
* **Common Methods**: `.upper()`, `.lower()`, `.strip()`, `.split()`, `.replace(old, new)`, `.find()`.
```python
s = "Python"
print(s[0], s[-1])    # P n
print(s[0:4])         # Pyth
print(s[::-1])        # nohtyP (reverse)
```

## 3. Lists (`list`) — Operations, Searching & Sorting
* **Definition**: Mutable, ordered collection allowing duplicates (`[10, 20, 30]`).
* **Slicing & Inbuilt Functions**: `len(L)`, `sum(L)`, `max(L)`, `min(L)`, `sorted(L)`, `.append()`, `.insert()`, `.pop()`, `.remove()`, `.sort()`.

### Searching Algorithms (Common Exam Questions)
```python
# 1. Linear Search (O(n)) - Works on unsorted or sorted lists
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# 2. Binary Search (O(log n)) - Requires a SORTED list
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
```

### Sorting Algorithms (Common Exam Questions)
```python
# 1. Bubble Sort - Repeatedly swaps adjacent elements if in wrong order
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# 2. Selection Sort - Selects minimum element and places it at the beginning
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

# 3. Insertion Sort - Inserts each element into its proper place in sorted left half
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
```

## 4. Dictionaries, Tuples & Sets
* **Dictionary (`dict`)**: Stores `{key: value}` pairs with unique, immutable keys for fast $O(1)$ lookup.
  * **Operations**: Creation (`d = {"a": 1}`), Addition/Update (`d["b"] = 2`), Retrieval (`d.get("a")`), Deletion (`del d["a"]`, `d.pop("b")`, `d.clear()`).
* **Tuple (`tuple`)**: Ordered, **immutable** sequence (`t = (1, 2, 3)`). Single-item tuple requires a trailing comma `(1,)`. Inbuilt functions/methods: `len()`, `max()`, `min()`, `.count()`, `.index()`.
* **Set (`set`)**: Unordered collection of **unique, hashable** items (`s = {1, 2, 3}`; empty set is `set()`). Operations: Union (`|`), Intersection (`&`), Difference (`-`), Symmetric Difference (`^`), `.add()`, `.remove()`, `.discard()`.

## 5. Functions, Parameters, Scope, Recursion & `lambda`
* **Inbuilt vs. User-Defined**: Built-ins (`len()`, `print()`) vs. `def my_func():`.
* **`main()` Function Pattern**: `if __name__ == "__main__": main()` ensures code runs only when executed directly, not when imported as a module.
* **Formal vs. Actual Parameters**:
  * **Formal Parameters**: Variables listed in the function definition (`def add(a, b):`).
  * **Actual Parameters (Arguments)**: Values passed during the call (`add(5, 10)`).
* **Default Parameters**: Fallback values when arguments are omitted (`def greet(name="Guest"):`).
* **Global vs. Local Variables**: Local variables exist inside a function; global variables exist outside. Use the `global` keyword to modify a global variable inside a function.
* **Recursion**: A function calling itself with a **base case** to stop.
* **Passing Functions as Data & `lambda`**: Functions are first-class objects; `lambda` creates small anonymous one-line functions (`lambda args: expression`).
```python
# 1. Recursion: Factorial
def factorial(n):
    if n == 0 or n == 1:        # Base case
        return 1
    return n * factorial(n - 1) # Recursive call

# 2. Lambda Function
square = lambda x: x * x
print(square(5))                # 25

# 3. Passing Function as Data
def apply(func, val):
    return func(val)

print(apply(square, 6))         # 36
```

## 6. Modules & Packages
* **Module**: Any `.py` file containing Python definitions and statements. Imported via `import my_module` or `from my_module import func`.
* **Creating & Importing Own Module**: Save `calc.py` with `def add(a, b): return a + b`, then in `main.py` write `import calc; print(calc.add(2, 3))`.
* **Package**: A directory containing multiple related modules and a special `__init__.py` file that tells Python to treat the directory as a package (`from my_package import calc`).

---

# Unit III: File Handling, OOP & Exception Handling

## 1. File Operations & `seek()`
* **Modes**: `'r'` (read), `'w'` (write/overwrite), `'a'` (append), `'r+'` (read+write), `'rb'`/`'wb'` (binary).
* **Reading**:
  * `read(n)`: Reads entire file (or `n` characters).
  * `readline()`: Reads one line at a time.
  * `readlines()`: Returns a list of all lines.
* **Writing**: `write(str)` writes a single string; `writelines(list)` writes a list of strings.
* **`seek(offset)` & `tell()`**: `tell()` returns the current byte position of the file pointer; `seek(0)` moves the file pointer back to the start (or any byte offset).
```python
with open("data.txt", "w+") as f:
    f.write("Hello Python\nLine 2")
    print("Current pointer:", f.tell())
    f.seek(0)                   # Move pointer back to beginning
    print(f.read())             # Reads from start
```

## 2. Object-Oriented Programming (OOP)
* **Class & Object**: A class is a blueprint (`class Car:`); an object is an instance (`c = Car()`).
* **Attributes & Methods**: Instance variables (`self.brand`), Class variables (shared across all objects), Instance methods (`self`), `@classmethod` (`cls`), `@staticmethod`.
* **Built-In Class Attributes**:
  * `__doc__`: Class docstring.
  * `__name__`: Class name.
  * `__module__`: Module where class is defined.
  * `__bases__`: Tuple of parent classes.
  * `__dict__`: Dictionary containing class/object namespace.
* **Destroying Objects (`__del__`)**: Python uses automatic **Garbage Collection** (reference counting). The destructor method `def __del__(self):` runs automatically just before an object is destroyed (`del obj`).
* **Inheritance & `super()`**: Child class acquires parent attributes/methods; `super().__init__(...)` invokes the parent constructor.
* **Polymorphism & Method Overriding**: Child class redefines a parent method with the same name (`ElectricCar.fuel_type()` overrides `Car.fuel_type()`).
* **Operator Overloading**: Redefining operators (`+`, `-`, `*`) for custom classes using dunder methods like `__add__`.
```python
class Point:
    """Represents a 2D point."""
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):   # Operator Overloading (+)
        return Point(self.x + other.x, self.y + other.y)

    def __del__(self):          # Destructor
        print("Point object destroyed")

p1 = Point(1, 2)
p2 = Point(3, 4)
p3 = p1 + p2
print(Point.__name__, "|", Point.__doc__)
```

## 3. Exception Handling
* **Standard Exceptions**: `ZeroDivisionError`, `ValueError`, `TypeError`, `IndexError`, `KeyError`, `FileNotFoundError`.
* **`try-except-else-finally`**:
  * `try`: Risky code.
  * `except`: Handles specific/generic errors.
  * `else`: Runs only if **no** exception occurred.
  * `finally`: **Always** runs (cleanup).
* **User-Defined Exceptions**: Custom exception classes created by inheriting from `Exception` and triggered with `raise`.
```python
class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Age: "))
    if age < 0:
        raise InvalidAgeError("Age cannot be negative!")
except InvalidAgeError as e:
    print("Custom Error:", e)
except ValueError:
    print("Please enter a valid integer.")
else:
    print("Valid age:", age)
```

---

# Unit IV: Databases & Python for Data Analysis

## 1. Databases in Python (`sqlite3` / DB-API)
* **DDL (Data Definition Language)**: Commands that define structure — `CREATE`, `ALTER`, `DROP`.
* **DML (Data Manipulation Language)**: Commands that manipulate data — `INSERT`, `UPDATE`, `DELETE`, `SELECT`.
* **Workflow**: `connect()` $\rightarrow$ `cursor()` $\rightarrow$ `execute(SQL)` $\rightarrow$ `commit()` $\rightarrow$ `close()`.
```python
import sqlite3

conn = sqlite3.connect("college.db")   # 1. Create/open database connection
cur = conn.cursor()                    # 2. Create cursor

# DDL: Create Table
cur.execute("CREATE TABLE IF NOT EXISTS student (id INT, name TEXT)")

# DML: Insert, Read, Update, Delete
cur.execute("INSERT INTO student VALUES (1, 'Sans')")
cur.execute("UPDATE student SET name='Sans P' WHERE id=1")
cur.execute("SELECT * FROM student")
print(cur.fetchall())                  # Fetch all rows
cur.execute("DELETE FROM student WHERE id=1")

conn.commit()                          # 3. Save changes
conn.close()                           # 4. Close connection
```

## 2. NumPy (Numerical Python)
* **Creating Arrays & Scalars**: `np.array([1, 2, 3])`, `np.zeros((2, 3))`, `np.ones((2, 2))`, `np.arange(0, 10, 2)`. Scalar operations apply element-wise (`arr * 2`).
* **Indexing & Slicing**: `arr[0]`, `mat[1, 2]`, `mat[:, 1]` (all rows, col 1), boolean masking (`arr[arr > 5]`).
* **Array Transposition**: Swaps rows and columns using `mat.T` or `np.transpose(mat)`.
* **Universal Array Functions (`ufunc`)**: Fast element-wise math functions — `np.sqrt(arr)`, `np.exp(arr)`, `np.sin(arr)`, `np.add(a, b)`, `np.maximum(a, b)`.
* **Array Processing**: `np.sum(arr)`, `np.mean(arr)`, `np.std(arr)`, `np.sort(arr)`, `np.where(arr > 0, 1, 0)`.
* **Array Input & Output**:
  * Binary format: `np.save("data.npy", arr)` and `np.load("data.npy")`.
  * Text/CSV format: `np.savetxt("data.txt", arr)` and `np.loadtxt("data.txt")`.
```python
import numpy as np

a = np.array([[1, 2], [3, 4]])
print("Transpose:\n", a.T)
print("Square root:\n", np.sqrt(a))    # ufunc
print("Filtered:", a[a > 2])           # [3, 4]
np.save("my_arr.npy", a)               # Save binary
loaded = np.load("my_arr.npy")         # Load binary
```

## 3. Pandas (Data Analysis Library)
* **Core Data Structures**:
  1. **`Series`**: 1D labeled array (`pd.Series([10, 20, 30], index=['a', 'b', 'c'])`).
  2. **`DataFrame`**: 2D labeled table with rows and columns (`pd.DataFrame({'Name': ['A', 'B'], 'Marks': [85, 90]})`).
  3. **`Panel`**: Legacy 3D data container (axes: items, major_axis, minor_axis; deprecated in modern Pandas in favor of MultiIndex DataFrames).
* **Index Objects**: Immutable labels holding axis names/indices (`df.index`, `df.columns`).
* **Re-indexing**: `s.reindex(['a', 'b', 'c', 'd'], fill_value=0)` conforms data to a new index.
* **Iteration**: `for idx, row in df.iterrows():` (row-by-row) or `df.itertuples()`.
* **Sorting**: `df.sort_index()` (by index labels) and `df.sort_values(by='Marks', ascending=False)` (by column values).
```python
import pandas as pd

df = pd.DataFrame({"Name": ["Aman", "Riya"], "Marks": [78, 92]})
print(df.sort_values(by="Marks", ascending=False))
for i, row in df.iterrows():
    print(row["Name"], row["Marks"])
```

## 4. Matplotlib (Data Visualization)
* **Definition**: Python's standard 2D plotting library (`import matplotlib.pyplot as plt`) used to create line charts, bar graphs, histograms, and scatter plots.
```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [10, 20, 25, 30]
plt.plot(x, y, marker='o')
plt.title("Sales Growth")
plt.xlabel("Quarter")
plt.ylabel("Revenue")
plt.show()
```

## 5. Scikit-learn (`sklearn`) — Machine Learning Basics
* **Workflow**:
  1. **Load Dataset**: `from sklearn.datasets import load_iris`
  2. **Split Data**: `train_test_split(X, y, test_size=0.2)`
  3. **Learning (Training)**: `model.fit(X_train, y_train)`
  4. **Predicting**: `predictions = model.predict(X_test)`
  5. **Model Persistence**: Saving and reloading a trained model to disk without retraining using **`pickle`** or **`joblib`**.
```python
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
import joblib

# 1. Load dataset & train model
iris = load_iris()
model = DecisionTreeClassifier()
model.fit(iris.data, iris.target)

# 2. Predict
print("Prediction:", model.predict([iris.data[0]]))

# 3. Model Persistence (Save & Load)
joblib.dump(model, "iris_model.pkl")
loaded_model = joblib.load("iris_model.pkl")
```
