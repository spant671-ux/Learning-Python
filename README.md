# 🐍 Learning-Python

Welcome to my Python learning repository! This repo documents my journey mastering Python from the ground up, covering core fundamentals through hands-on code examples, structured notes, and practical problem-solving.

---

## 📚 Table of Contents
- [📂 Topics Directory](#-topics-directory)
- [📖 Study Handbook & Notes](#-study-handbook--notes)
- [🚀 Getting Started](#-getting-started)
- [🛠️ Tech Stack & Tools](#️-tech-stack--tools)
- [📝 Progress Tracker](#-progress-tracker)
- [🤝 Contributing](#-contributing)

---

## 📂 Topics Directory

| # | Folder | File | Description | Key Learnings |
|---|---|---|---|---|
| 01 | [`01basics`](./01basics) | [`01comms-and-var.py`](./01basics/01comms-and-var.py) | Comments & Variables | Single & multi-line comments, dynamic typing, variable naming rules, PEP 8 conventions |
| 02 | [`01basics`](./01basics) | [`02datatypes.py`](./01basics/02datatypes.py) | Data Types & Conversion | Built-in types (`int`, `float`, `complex`, `str`, `bool`, `None`), `type()`, type casting (`str()`, `int()`) |
| 03 | [`01basics`](./01basics) | [`03strings.py`](./01basics/03strings.py) | String Basics & Slicing | Unicode representations (`ord()`, `chr()`), positive & negative indexing, slice syntax `[start:stop:step]` |
| 04 | [`01basics`](./01basics) | [`04in-out.py`](./01basics/04in-out.py) | Input & Output (I/O) | `print()` formatting, f-strings, reading user input with `input()`, typecasting input |
| 05 | [`01basics`](./01basics) | [`05operators.py`](./01basics/05operators.py) | Operators | Arithmetic (`+`, `-`, `*`, `/`, `%`, `//`, `**`), compound assignment (`+=`, `-=`, etc.), comparison (`==`, `!=`), and logical (`and`, `or`, `not`) |
| 06 | [`02control-flow`](./02control-flow) | [`if-else.py`](./02control-flow/if-else.py) | Conditionals & Control Flow | `if`, `if-else`, `if-elif-else` ladder, single-line shorthand syntax, user-input decision making |
| 07 | [`03iterations`](./03iterations) | [`for-loop.py`](./03iterations/for-loop.py) | Loops & Iterations | `for` loops, `range()`, `break`, `continue`, `for...else`, and practice problems (factorial, prime check, perfect number, string reversal, palindromes) |
| 08 | [`03iterations`](./03iterations) | [`while-loop.py`](./03iterations/while-loop.py) | While Loops & Projects | `while` loops, digit extraction (`% 10`, `// 10`), reverse number, palindrome check, number guessing game project (`while True`, `break`, `random`) |
| 09 | [`04functions`](./04functions) | [`function.py`](./04functions/function.py) | Functions | `def`, parameters vs arguments, positional & keyword arguments, default parameters, palindrome logic, `return` values |
| 10 | [`05data-structures`](./05data-structures) | [`lists.py`](./05data-structures/lists.py) | Data Structures - Lists | List properties (mutable, ordered, duplicates, heterogeneous), indexing, direct traversal, methods (`append`, `insert`, `extend`, `remove`), filtering, aggregate calculations, maximum element, second greatest, and sorted check with `for...else` |
| 11 | [`05data-structures`](./05data-structures) | [`tuples.py`](./05data-structures/tuples.py) | Data Structures - Tuples | Tuple characteristics (immutable, ordered, duplicates, heterogeneous), single-element trailing comma rule `(1,)`, immutability principles, iteration, built-in methods (`index`, `count`), packing/unpacking, variable swapping, slicing, and list conversions |
| 12 | [`05data-structures`](./05data-structures) | [`sets.py`](./05data-structures/sets.py) | Data Structures - Sets | Set properties (unordered, unique/no duplicates, mutable container, hashable elements), empty set quirk `set()`, `hash()`, fast O(1) membership testing, modification (`add`, `remove`, `discard`, `pop`, `clear`), and mathematical set operations (union `|`, intersection `&`, difference `-`, symmetric difference `^`) |
| 13 | [`05data-structures`](./05data-structures) | [`dictionary.py`](./05data-structures/dictionary.py) | Data Structures - Dictionaries | Key-Value mappings, key hashability rules, accessing via `[]` vs `.get()`, adding/updating, iteration (`keys`, `values`, `items`), removal (`del`, `pop`, `popitem`, `clear`), word frequency counter, and nested dictionaries |
| 14 | [`06exception-handling`](./06exception-handling) | [`new.py`](./06exception-handling/new.py) | Exception Handling | Errors vs Exceptions, `try`, `except`, `else`, `finally`, manual exception triggering via `raise` |
| 15 | [`07file-handling`](./07file-handling) | [`main.py`](./07file-handling/main.py) | File Handling | Persistent file storage, access modes (`'r'`, `'w'`, `'a'`), reading methods (`read`, `readline`, line iteration), writing (`write`, `writelines`), resource cleanup (`close`), and the `with` context manager |
| 16 | [`07file-handling/project`](./07file-handling/project) | [`main.py`](./07file-handling/project/main.py) | Project: File Management System | CLI CRUD File Manager using `pathlib` and file handling: directory listing (`glob`), creating files, reading content, updating (append/overwrite), deleting (`unlink`), and menu navigation |
| 17 | [`08oops`](./08oops) | [`main.py`](./08oops/main.py) | OOP — Classes & Objects | Classes & objects, `__init__` constructor, `self`, instance attributes, and instance methods |
| 18 | [`08oops`](./08oops) | [`inheritance.py`](./08oops/inheritance.py) | OOP — Inheritance | All 5 types (Single, Multilevel, Multiple + MRO, Hierarchical, Hybrid) and `super().__init__()` |
| 19 | [`08oops`](./08oops) | [`encapsulation.py`](./08oops/encapsulation.py) | OOP — Encapsulation | Public (`var`), Protected (`_var`), Private (`__var` name mangling), and controlled access via getter/setter methods |
| 20 | [`08oops`](./08oops) | [`polymorphism.py`](./08oops/polymorphism.py) | OOP — Polymorphism | Method overriding (`fuel_type()`), duck typing (`move()`), and built-in operator polymorphism (`+`) |
| 21 | [`08oops`](./08oops) | [`abstraction.py`](./08oops/abstraction.py) | OOP — Abstraction | Abstract Base Classes (`ABC`), `@abstractmethod` contracts (`Shape` → `Circle`, `Square`) |
| 22 | [`08oops`](./08oops) | [`dunder_and_methods.py`](./08oops/dunder_and_methods.py) | OOP — Methods & Dunders | Class vs instance attributes (`total_cars`), `@classmethod`, `@staticmethod`, and dunder methods (`__str__`, `__add__`) |
| 23 | [`09decorators`](./09decorators) | [`main.py`](./09decorators/main.py) | Decorators | Higher-order functions, `@decorator` syntax, `wrapper(*args, **kwargs)`, call logging, and execution timer decorator |
| 24 | [`10numpy`](./10numpy) | [`main.ipynb`](./10numpy/main.ipynb) | NumPy & Jupyter | JupyterLab notebook setup & starter cell |
| 25 | [`10numpy`](./10numpy) | [`phase-1.ipynb`](./10numpy/phase-1.ipynb) | NumPy — Phase 1 | `np.array` (1D/2D/3D Vector, Matrix, Tensor), List vs NumPy speed benchmark, `zeros`/`ones`/`full`/`random`/`arange`, properties (`shape`, `ndim`, `size`, `dtype`), `reshape`, `flatten` vs `ravel`, and `.T` transpose |
| 26 | [`10numpy`](./10numpy) | [`phase-2.ipynb`](./10numpy/phase-2.ipynb) | NumPy — Phase 2 | 1D/2D indexing & slicing, sorting (`axis=0`/`1`), boolean masking, fancy indexing, `np.where()`, `concatenate`, `vstack`/`hstack`, shape compatibility, and `np.delete()` |
| 27 | [`10numpy`](./10numpy) | [`phase-3.ipynb`](./10numpy/phase-3.ipynb) | NumPy — Phase 3 | Zomato sales analysis: axis aggregations (`sum`, `min`, `max`, `mean`), `cumsum` + Matplotlib plot, vector dot product & angle (`linalg.norm`), `np.vectorize()`, and scalar broadcasting |

---

## 🚀 Getting Started

Make sure you have **Python 3** installed. Check your installation:

```bash
python --version
```

### Quick Examples:
Run any file directly from the root directory:

```bash
# Comments & Variables
python "01basics/01comms-and-var.py"

# Data Types & Conversion
python "01basics/02datatypes.py"

# Strings & Slicing
python "01basics/03strings.py"

# Input & Output
python "01basics/04in-out.py"

# Operators
python "01basics/05operators.py"

# Conditionals & Control Flow
python "02control-flow/if-else.py"

# Loops & Iterations
python "03iterations/for-loop.py"
python "03iterations/while-loop.py"

# Functions
python "04functions/function.py"

# Data Structures - Lists, Tuples, Sets & Dictionaries
python "05data-structures/lists.py"
python "05data-structures/tuples.py"
python "05data-structures/sets.py"
python "05data-structures/dictionary.py"

# Exception Handling
python "06exception-handling/new.py"

# File Handling Basics & Project
python "07file-handling/main.py"
python "07file-handling/project/main.py"

# Object-Oriented Programming (OOP)
python "08oops/main.py"
python "08oops/inheritance.py"
python "08oops/encapsulation.py"
python "08oops/polymorphism.py"
python "08oops/abstraction.py"
python "08oops/dunder_and_methods.py"

# Decorators
python "09decorators/main.py"
```

---

## 🛠️ Tech Stack & Tools
- **Language:** [Python](https://www.python.org/) (Python 3.14+)
- **IDE:** VS Code / Antigravity IDE
- **Runtime:** CPython
- **Version Control:** Git & GitHub

---

## 📝 Progress Tracker

- [x] Comments & Multi-line strings
- [x] Variables & Naming Rules (PEP 8)
- [x] Data Types (`int`, `float`, `complex`, `str`, `bool`, `None`)
- [x] Type Checking (`type()`) & Type Conversion (`int()`, `str()`, etc.)
- [x] Strings (Unicode `ord`/`chr`, Indexing, Slicing)
- [x] Input & Output (`print()`, f-strings, `input()`)
- [x] Operators (Arithmetic, Assignment, Comparison, Logical)
- [x] Conditionals (`if`, `elif`, `else`, Shorthand syntax)
- [x] Loops (`for`, `while`, `range`, `break`, `continue`, `for...else`)
- [x] Lists (Properties, Traversal, Built-in Methods, Practice Algorithms)
- [x] Tuples (Immutability, Single-element Trailing Comma, Packing/Unpacking, `index`/`count`)
- [x] Sets (Unique Elements, Hashing, `add`/`remove`/`discard`, Set Operations: `|`, `&`, `-`, `^`)
- [x] Dictionaries (Key-Value Pairs, Hashability, Methods: `.get()`, `.items()`, Nested Dicts, Frequency Counter)
- [ ] List Comprehension & Advanced Slicing
- [x] Functions (`def`, parameters, positional & keyword args, default values, `return`)
- [x] Exception Handling (`try`, `except`, `else`, `finally`, `raise`)
- [x] File Handling (Modes: r/w/a, read/readline, write/writelines, with Context Manager)
- [x] Object-Oriented Programming — Basics & Inheritance (Classes, Objects, `__init__`, `self`, `super()`)
- [x] Object-Oriented Programming — Advanced (Encapsulation, Polymorphism, Abstraction, `@classmethod`/`@staticmethod`, Dunder Methods)
- [x] Decorators (`@decorator`, `wrapper(*args, **kwargs)`, Practical Timer & Logging)
- [x] NumPy — Phase 1 (Arrays, Speed Benchmark, Vector/Matrix/Tensor, Properties, `reshape`, `flatten`/`ravel`, `.T`)
- [x] NumPy — Phase 2 (Indexing, Slicing, Sorting, Boolean Masking, Fancy Indexing, `np.where`, `vstack`/`hstack`, `np.delete`)
- [x] NumPy — Phase 3 (Aggregations, `cumsum` + Matplotlib Visualization, Vector Math/`linalg.norm`, `np.vectorize`, Broadcasting)

---

## 📖 Study Handbook & Notes

- **[NOTES.md](./NOTES.md)**: Curated, balanced conceptual study notes across all modules (Basics, Control Flow, Iterations, Functions, Data Structures, Exception Handling, File Handling, OOP, Decorators, NumPy) with hand-drawable visual Mermaid architecture diagrams, code patterns, and golden interview rules.
- **[MCA-301-THEORY-NOTES.md](./MCA-301-THEORY-NOTES.md)**: Complete MCA Semester 3 (`MCA-301`) exam-ready theory guide covering Units I–IV (including Searching, Sorting, OOP, Databases, NumPy, Pandas, Matplotlib, and Scikit-learn).

---

## 🤝 Contributing

This is a personal learning repository. Feel free to fork it and use it for your own Python journey!

---

*Happy Coding & Learning! 🚀*
