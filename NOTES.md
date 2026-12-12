# 📘 Python Study Handbook

A structured, balanced reference guide covering core Python fundamentals, control flow, functions, data structures, and exception handling. Each section includes **Key Concepts**, **Visual Architecture Diagrams**, **Syntax Formulas & Examples**, and **Common Traps & Gotchas**.

---

## 📑 Table of Contents
- [Module 1: Python Basics & Strings (`01basics`)](#module-1-python-basics--strings-01basics)
- [Module 2: Operators & Expressions (`01basics`)](#module-2-operators--expressions-01basics)
- [Module 3: Control Flow & Conditionals (`02control-flow`)](#module-3-control-flow--conditionals-02control-flow)
- [Module 4: Loops & Iterations (`03iterations`)](#module-4-loops--iterations-03iterations)
- [Module 5: Functions & Scope (`04functions`)](#module-5-functions--scope-04functions)
- [Module 6: Lists — Mutable Sequences (`05data-structures`)](#module-6-lists--mutable-sequences-05data-structures)
- [Module 7: Tuples — Immutable Sequences (`05data-structures`)](#module-7-tuples--immutable-sequences-05data-structures)
- [Module 8: Sets — Unique Unordered Collections (`05data-structures`)](#module-8-sets--unique-unordered-collections-05data-structures)
- [Module 9: Dictionaries — Key-Value Hashmaps (`05data-structures`)](#module-9-dictionaries--key-value-hashmaps-05data-structures)
- [Module 10: Exception Handling (`06exception-handling`)](#module-10-exception-handling-06exception-handling)
- [Module 11: File Handling (`07file-handling`)](#module-11-file-handling-07file-handling)
- [Module 12: Object-Oriented Programming (`08oops`)](#module-12-object-oriented-programming-08oops)
- [Module 13: Decorators (`09decorators`)](#module-13-decorators-09decorators)
- [Module 14: NumPy — Numerical Python (`10numpy`)](#module-14-numpy--numerical-python-10numpy)
- [📊 Quick Revision Matrix](#-quick-revision-matrix)

---

## Module 1: Python Basics & Strings (`01basics`)

### 1. Key Concepts
* **Interpreted & Dynamically Typed**: Variables do not need type declarations; types are bound at runtime based on assigned values.
* **Primitive Data Types**: `int` (42), `float` (3.14), `str` ("hello"), `bool` (`True`/`False`), `NoneType` (`None`).

### 2. Architecture Diagram: Python Execution Pipeline
```mermaid
graph LR
    Source[".py Source Code"] --> Compiler["CPython Compiler"]
    Compiler --> Bytecode[".pyc Bytecode"]
    Bytecode --> PVM["Python Virtual Machine (PVM)"]
    PVM --> Output["Terminal Output"]
```

### 3. String Indexing & Slicing Formula
```text
  +Index :   0   1   2   3   4   5
  Chars  : | P | Y | T | H | O | N |
  -Index :  -6  -5  -4  -3  -2  -1
```
* **Slicing Syntax**: `string[start : stop : step]`
  * `start` = inclusive (default: `0`)
  * `stop`  = exclusive (default: `len`)
  * `step`  = step size / direction (default: `1`)

### 4. Syntax & Examples
```python
s = "PYTHON"
print(s[0:4])    # 'PYTH' (stops before index 4)
print(s[::-1])   # 'NOHTYP' (Reverse string trick)
print(ord("A"))  # 65 (Character to Unicode)
print(chr(65))   # 'A' (Unicode to Character)

# User Input & Typecasting
age = int(input("Enter age: "))
print(f"Next year: {age + 1}")
```

### 5. ⚠️ Common Traps & Gotchas
* **Strings are Immutable**: `s[0] = 'J'` raises `TypeError`. Slicing always returns a new string.
* **`input()` Always Returns `str`**: Forgetting `int()` or `float()` causes string concatenation instead of arithmetic (`"5" + "5"` = `"55"`).

---

## Module 2: Operators & Expressions (`01basics`)

### 1. Key Concepts
Operators perform computations on variables and values. Python supports arithmetic, relational, logical, and assignment operations.

### 2. Operator Reference Table
| Category | Operator | Example | Result / Meaning |
| :--- | :--- | :--- | :--- |
| **Float Division** | `/` | `10 / 4` | `2.5` (Always returns float) |
| **Floor Division** | `//` | `10 // 4` | `2` (Discards decimal remainder) |
| **Modulo** | `%` | `10 % 3` | `1` (Returns remainder) |
| **Power / Exponent**| `**` | `2 ** 3` | `8` ($2^3$) |
| **Comparison** | `==`, `!=` | `5 != 3` | `True` (Checks equality/inequality) |
| **Logical** | `and`, `or`, `not` | `x and y` | Short-circuit boolean evaluation |

### 3. ⚠️ Common Traps & Gotchas
* `/` vs `//`: `10 / 2` gives `5.0` (float), while `10 // 2` gives `5` (int).
* Precedence: `**` (highest) $\rightarrow$ `*`, `/`, `//`, `%` $\rightarrow$ `+`, `-`. Use parentheses `()` to enforce order.

---

## Module 3: Control Flow & Conditionals (`02control-flow`)

### 1. Key Concepts
Directs program execution based on condition tests. Python uses **4 spaces indentation** to define blocks instead of `{}`.

### 2. Decision Tree Diagram
```mermaid
graph TD
    Start["Condition 1 (if)"] -->|True| Block1["Execute Block 1"]
    Start -->|False| Cond2["Condition 2 (elif)"]
    Cond2 -->|True| Block2["Execute Block 2"]
    Cond2 -->|False| ElseBlock["Execute else Fallback"]
    Block1 --> Exit["Resume Code"]
    Block2 --> Exit
    ElseBlock --> Exit
```

### 3. Syntax & Examples
```python
# 1. Standard if-elif-else Ladder
score = 82
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"

# 2. Ternary / One-Liner Shorthand
# Formula: value_if_true if condition else value_if_false
status = "Pass" if score >= 50 else "Fail"

# 3. Falsy Values in Python
# Evaluates to False: 0, 0.0, "", [], (), {}, set(), None, False
cart = []
if not cart:
    print("Cart is empty!")  # Clean, Pythonic falsy check
```

### 4. ⚠️ Common Traps & Gotchas
* **First Match Wins**: Once any `if` or `elif` evaluates to `True`, the remaining ladder is completely skipped.
* **Indentation Rules**: Never mix tabs and spaces. Use 4 spaces consistently.

---

## Module 4: Loops & Iterations (`03iterations`)

### 1. Key Concepts
* **`for` loop**: Definite loop used when the number of iterations or the collection is known.
* **`while` loop**: Indefinite loop that repeats as long as a condition evaluates to `True`.

### 2. The `for...else` Execution Diagram
```mermaid
graph TD
    Start["Loop Iteration"] --> Check{"More items to loop?"}
    Check -- "Yes" --> Body["Execute Body"]
    Body --> BreakTest{"Hit break?"}
    BreakTest -- "Yes" --> Exit["Exit Loop: SKIP else block"]
    BreakTest -- "No" --> Check
    Check -- "No (Finished Naturally)" --> ElseBlock["Execute else Block"]
    ElseBlock --> Done["Continue Program"]
    Exit --> Done
```

### 3. Syntax & Examples

```python
# 1. range(start, stop, step) -> stop is EXCLUSIVE
for i in range(1, 10, 2):  # 1, 3, 5, 7, 9
    print(i, end=" ")

# 2. Loop Control
# break    -> Terminates loop immediately
# continue -> Skips only current iteration

# 3. The for...else Pattern (Search Target)
items = [2, 4, 6, 8]
for x in items:
    if x == 5:
        print("Found!")
        break
else:
    print("Not Found!")  # Runs ONLY if loop finished WITHOUT break

# 4. Math Digit Extraction Pattern (Classic while loop)
n = 1234
rev = 0
while n > 0:
    digit = n % 10         # 1. Extract last digit
    rev = rev * 10 + digit # 2. Shift left & append
    n = n // 10            # 3. Discard last digit
print(rev)  # 4321
```

### 4. ⚠️ Common Traps & Gotchas
* `range(1, 5)` yields `1, 2, 3, 4` — it stops **before** `5`.
* Forgetting `n //= 10` or `i += 1` inside a `while` loop creates an **infinite loop**.

---

## Module 5: Functions & Scope (`04functions`)

### 1. Key Concepts
Functions are reusable blocks of code defined by `def`. They help structure programs modularly and eliminate redundant code (DRY principle).

### 2. Function Call Pipeline Diagram
```mermaid
graph LR
    Call["Call: calc_tax(100, 0.18)"] --> Params["Bind Arguments to Parameters"]
    Params --> Logic["Execute Body"]
    Logic --> Ret{"return value?"}
    Ret -- "Yes" --> Val["Return Value"]
    Ret -- "No" --> NoneVal["Return None"]
    Val --> Caller["Caller gets result"]
    NoneVal --> Caller
```

### 3. Syntax & Examples
```python
# 1. Basic Function & Return
def add(a, b):
    return a + b

# 2. Types of Arguments
def profile(name, role="Student", age=20):
    return f"{name} ({role}), Age: {age}"

# Positional:
print(profile("Sans", "Dev", 21))

# Keyword (order doesn't matter):
print(profile(age=21, name="Sans"))

# Default (uses fallback for role & age):
print(profile("Sans"))

# 3. Functions without return implicitly return None:
def greet():
    print("Hello")

res = greet()
print(res)  # Output: None
```

### 4. ⚠️ Common Traps & Gotchas
* **Default Argument Order**: Default parameters must **always follow** positional parameters.
  * `def f(a=1, b):` ❌ `SyntaxError: non-default parameter follows default parameter`
  * `def f(b, a=1):` ✅ Correct.

---

## Module 6: Lists — Mutable Sequences (`05data-structures`)

### 1. Key Concepts
A **List** (`[]`) is an ordered, mutable sequence that allows duplicate elements of heterogeneous data types.

### 2. Overview Box
```text
List = [ Item 0, Item 1, Item 2, ... ]
Characteristics: [✔] Mutable   [✔] Ordered   [✔] Duplicates   [✔] Any Type
```

### 3. Essential List Methods Cheat Sheet
| Method | Action | Time Complexity |
| :--- | :--- | :--- |
| `l.append(x)` | Appends `x` to the end | $O(1)$ |
| `l.insert(i, x)`| Inserts `x` at index `i` | $O(n)$ |
| `l.extend(iter)`| Appends all items from iterable | $O(k)$ |
| `l.remove(x)` | Removes first occurrence of value `x` | $O(n)$ (raises `ValueError` if absent) |
| `l.pop(i)` | Removes and returns item at index `i` | $O(1)$ for end, $O(n)$ for middle |
| `l.clear()` | Empties the list (`[]`) | $O(1)$ |

### 4. Syntax & Examples
```python
nums = [10, 20, 30]
nums[0] = 99             # In-place mutation: [99, 20, 30]
nums.append(40)          # [99, 20, 30, 40]
nums.insert(1, 15)       # [99, 15, 20, 30, 40]
nums.remove(20)          # [99, 15, 30, 40]

# Traversal
for val in nums:
    print(val, end=" ")
```

---

## Module 7: Tuples — Immutable Sequences (`05data-structures`)

### 1. Key Concepts
A **Tuple** (`()`) is an ordered, immutable sequence. Once created, its elements cannot be changed, added, or deleted.

### 2. Overview Box
```text
Tuple = ( Item 0, Item 1, Item 2, ... )
Characteristics: [❌] Immutable   [✔] Ordered   [✔] Duplicates   [✔] Hashable
```

### 3. Why Use Tuples over Lists?
1. **Data Integrity**: Protects constants/coordinates from accidental mutation.
2. **Performance**: Allocates faster and consumes less memory than lists.
3. **Dictionary Keys**: Can be used as dict keys and set items (because they are hashable).

### 4. Syntax & Examples
```python
# The Single-Item Comma Quirk:
not_a_tuple = (5)   # Type: int (evaluated as math parentheses!)
is_a_tuple  = (5,)  # Type: tuple (trailing comma is REQUIRED)

# Only 2 Built-in Methods:
t = (1, 2, 2, 3)
print(t.count(2))   # 2 (occurrences of 2)
print(t.index(3))   # 3 (first index of 3)

# Tuple Unpacking & Variable Swap:
x, y = 10, 20
x, y = y, x         # Clean swap without temporary variable!
```

---

## Module 8: Sets — Unique Unordered Collections (`05data-structures`)

### 1. Key Concepts
A **Set** (`{}`) is an unordered collection of **unique, hashable elements**. Sets automatically eliminate duplicate entries.

### 2. Overview Box
```text
Set = { Element 1, Element 2, Element 3, ... }
Characteristics: [✔] Mutable Container   [❌] Unordered   [❌] No Duplicates   [✔] Hashable Items Only
```

### 3. Set Operations (Math Operators vs Methods)
| Operation | Operator | Method | Meaning |
| :--- | :---: | :--- | :--- |
| **Union** | `A \| B` | `A.union(B)` | All elements from both sets |
| **Intersection** | `A & B` | `A.intersection(B)` | Common elements present in both |
| **Difference** | `A - B` | `A.difference(B)` | Elements in A but not in B |
| **Symmetric Diff**| `A ^ B` | `A.symmetric_difference(B)` | Elements in either A or B, but not both |

### 4. Syntax & Examples
```python
# 1. Automatic Deduplication
s = {1, 2, 2, 3, 3, 3}
print(s)  # {1, 2, 3}

# 2. The Empty Set Quirk:
empty_dict = {}     # type is dict!
empty_set  = set()  # type is set (MUST use constructor)

# 3. Adding & Safe Removing:
s.add(4)
s.remove(2)   # Raises KeyError if 2 is missing
s.discard(99) # Safe: does NOT throw error if item missing

# 4. Fast O(1) Membership Test:
if 3 in s:
    print("Found in O(1) time!")
```

---

## Module 9: Dictionaries — Key-Value Hashmaps (`05data-structures`)

### 1. Key Concepts
A **Dictionary** (`{key: value}`) stores associative key-value mappings. It uses hash tables under the hood, enabling instant $O(1)$ lookups.

### 2. Overview Box
```text
Dict = { Key1: Val1, Key2: Val2, ... }
Characteristics: [✔] Mutable   [✔] Ordered (3.7+)   [❌] Unique Keys   [✔] Hashable Keys Only
```

### 3. Syntax & Examples
```python
# 1. Key Rule: Keys must be immutable (str, int, tuple). Lists CANNOT be keys!
user = {"name": "Sans", "role": "Dev"}

# 2. Safe Access with .get():
# user["age"]        -> ❌ Raises KeyError!
print(user.get("age", 21))  # ✅ Returns 21 (fallback default)

# 3. Iteration Patterns:
for k in user:               # Keys
    print(k)
for v in user.values():      # Values
    print(v)
for k, v in user.items():    # Both (Tuple Unpacking)
    print(f"{k} -> {v}")

# 4. Word Frequency Counter:
words = ["apple", "banana", "apple"]
freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1
print(freq)  # {'apple': 2, 'banana': 1}
```

### 4. ⚠️ Common Traps & Gotchas
* `del d[k]` and `d.pop(k)` raise `KeyError` if `k` is missing. Use `d.pop(k, None)` or `d.get()` to avoid crashes.
* Duplicate keys in a literal overwrite previous values: `{"a": 1, "a": 2}` becomes `{"a": 2}`.

---

## Module 10: Exception Handling (`06exception-handling`)

### 1. Key Concepts
Exception handling intercepts runtime errors to prevent program crashes, allowing graceful error logging, user notifications, and resource cleanup.

### 2. Lifecycle Diagram: `try-except-else-finally`
```mermaid
graph TD
    TryBlock["1. try: Run risky code"] --> Check{"Exception raised?"}
    Check -- "Yes" --> Except["2. except: Catch & handle error"]
    Check -- "No" --> Else["3. else: Runs if NO error"]
    Except --> Finally["4. finally: ALWAYS executes (cleanup)"]
    Else --> Finally
    Finally --> Resume["5. Resume Normal Program"]
```

### 3. Syntax & Examples
```python
# 1. Compile Errors vs Runtime Exceptions
# - SyntaxError / IndentationError: Parsing phase (cannot be caught by try-except)
# - Exceptions: Runtime phase (ZeroDivisionError, ValueError, TypeError, KeyError)

# 2. Complete Handler Suite
try:
    num = int(input("Divisor: "))
    result = 10 / num
except ValueError:
    print("Error: Input must be a number!")
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
except Exception as err:
    print(f"Generic error: {err}")
else:
    print(f"Success! Result: {result}")
finally:
    print("Always runs: closing resources / cleanup.")

# 3. Triggering Custom Domain Errors with 'raise'
age = -5
if age < 0:
    raise ValueError("Age cannot be negative!")
```

### 4. ⚠️ Common Traps & Gotchas
* **Order of `except` Blocks**: Always place specific exceptions (`ValueError`, `KeyError`) **above** the generic `except Exception:`.
* **`finally` Execution Guarantee**: The `finally` block runs even if a `return` or `break` is executed inside `try`.

---

## Module 11: File Handling (`07file-handling`)

### 1. Key Concepts
* **Persistence**: Files store data permanently on secondary storage (hard drive/SSD) beyond program execution lifetime.
* **The File Lifecycle**: 1. `open()` $\rightarrow$ 2. Read/Write operations $\rightarrow$ 3. `close()`.
* **The `with` Context Manager**: The industry-standard pattern that automatically closes file streams upon block exit, preventing memory leaks and data corruption.

### 2. Architecture Diagram: File Lifecycle & Context Manager
```mermaid
graph LR
    Open["open('file.txt', mode)"] --> Action["Execute I/O: read() / write()"]
    Action --> Close["Automatic close via with block"]
    Close --> Disk["Flushed & Saved to Disk"]
```

### 3. File Access Modes Reference
| Mode | Meaning | Creates if missing? | Truncates (Overwrites)? | Pointer Position |
| :---: | :--- | :---: | :---: | :--- |
| `'r'` | **Read** (Default) | No (Raises `FileNotFoundError`) | No | Start of file |
| `'w'` | **Write** | Yes | **Yes** (Wipes all content) | Start of file |
| `'a'` | **Append** | Yes | No (Preserves content) | End of file |
| `'r+'`| Read & Write | No | No | Start of file |
| `'w+'`| Write & Read | Yes | **Yes** | Start of file |
| `'a+'`| Append & Read | Yes | No | End of file |
| `'b'` | Binary (e.g. `'rb'`, `'wb'`) | - | - | For images, audio, PDFs |

### 4. Syntax & Examples
```python
# 1. Reading using the 'with' Context Manager (Recommended)
with open("file.txt", "r") as f:
    content = f.read()          # Reads entire file as single string
    # line = f.readline()       # Reads next single line
    # lines = f.readlines()     # Reads all lines into a list of strings

# 2. Writing (Overwrites existing content)
with open("output.txt", "w") as f:
    f.write("First line of text\n")

# 3. Appending (Adds to end without wiping)
with open("output.txt", "a") as f:
    f.write("Second appended line\n")

# 4. Writing multiple lines at once:
lines = ["Alpha\n", "Beta\n", "Gamma\n"]
with open("list.txt", "w") as f:
    f.writelines(lines)
```

### 5. ⚠️ Common Traps & Gotchas
* **`'w'` Mode Overwrites**: Opening an existing file in `'w'` mode wipes all previous content immediately, even before you call `write()`. Use `'a'` to preserve data.
* **Always Close or Use `with`**: Failing to close files can leave unwritten buffer data in memory and lock files in the operating system.
* **Windows File Paths**: Use raw strings (`r'C:\path\to\file'`) or forward slashes (`'C:/path/to/file'`) to prevent backslashes from being treated as escape characters like `\n` or `\t`.

---

## Module 12: Object-Oriented Programming (`08oops`)

### 1. Key Concepts
* **Class & Object**: A **Class** is a blueprint/template (`Car`), while an **Object** is a concrete instance created from that blueprint (`my_car`).
* **`__init__` Constructor**: A special dunder method that runs automatically when a new object is instantiated to initialize its attributes.
* **`self` Reference**: Refers to the current object instance calling the method, giving access to its own attributes and methods.
* **Inheritance**: Allows a child class (`Electric_Car`) to inherit attributes and methods from a parent class (`Car`), promoting code reuse.
* **`super()`**: Calls the parent class's constructor or methods from inside the child class.

### 2. Architecture Diagram: Class Inheritance
```mermaid
graph TD
    Parent["Parent Class: Car<br/>brand, model, tell_model()"] --> Child["Child Class: Electric_Car(Car)<br/>+ battery_size (via super())"]
    Parent --> Obj1["Object: my_car ('Ferrari', 'GT')"]
    Child --> Obj2["Object: my_tesla ('Tesla', 'Roadster', '85kWH')"]
```

### 3. Syntax & Examples
```python
# 1. Parent Class (Blueprint)
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def tell_model(self):
        return f"{self.brand} {self.model}"

my_car = Car("Ferrari", "GT")
print(my_car.tell_model())  # Ferrari GT

# 2. Child Class (Inheritance + super())
class Electric_Car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)  # Initialize parent attributes
        self.battery_size = battery_size

my_tesla = Electric_Car("Tesla", "Roadster", "85kWH")
print(my_tesla.tell_model())  # Inherited method -> Tesla Roadster
```

### 4. ⚠️ Common Traps & Gotchas
* **Forgetting `self`**: Every instance method must take `self` as its first parameter; omitting it raises a `TypeError` when called on an object.
* **Overriding `__init__` Without `super()`**: If a child class defines its own `__init__`, the parent's `__init__` will not run automatically unless you explicitly call `super().__init__(...)`.

### 5. The 4 Pillars of OOP & Advanced Features

```mermaid
graph TD
    OOP["4 Pillars of OOP"] --> P1["1. Inheritance<br/>Electric_Car(Car) + super()"]
    OOP --> P2["2. Encapsulation<br/>__private, _protected, getters/setters"]
    OOP --> P3["3. Polymorphism<br/>Method overriding, Duck typing"]
    OOP --> P4["4. Abstraction<br/>ABC & @abstractmethod"]
```

#### A. Encapsulation (`encapsulation.py`)
```python
class Car:
    def __init__(self, brand, model, color):
        self.__brand = brand   # Private (name-mangled: _Car__brand)
        self._color = color    # Protected (internal/subclass convention)
        self.model = model     # Public

    def get_brand(self):       # Getter
        return f"{self.__brand}!"

    def set_brand(self, new_brand):  # Setter with validation
        if new_brand.strip():
            self.__brand = new_brand
```

#### B. Polymorphism (`polymorphism.py`)
```python
class Car:
    def fuel_type(self): return "Petrol or Diesel"

class Electric_Car(Car):
    def fuel_type(self): return "Electric Charge"  # Method Overriding

# Same method call, different behavior:
print(Car().fuel_type())           # Petrol or Diesel
print(Electric_Car().fuel_type())  # Electric Charge
```

#### C. Abstraction (`abstraction.py`)
```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): pass       # Subclasses MUST implement this

class Square(Shape):
    def __init__(self, side): self.side = side
    def area(self): return self.side * self.side
```

#### D. Class/Static Methods & Dunder Methods (`dunder_and_methods.py`)
```python
class Car:
    total_cars = 0  # Class attribute (shared across all objects)
    def __init__(self, brand):
        self.brand = brand
        Car.total_cars += 1

    @classmethod
    def get_total_cars(cls): return cls.total_cars

    @staticmethod
    def general_description(): return "Wheeled motor vehicle"

    def __str__(self): return f"Car({self.brand})"
```

| Concept | File | Key Syntax / Mechanism | Purpose |
| :--- | :--- | :--- | :--- |
| **Classes & Objects** | `main.py` | `class Car:`, `__init__`, `self` | Define blueprints and instantiate object instances |
| **Inheritance** | `inheritance.py` | `class Electric_Car(Car):`, `super().__init__()` | 5 types: Single, Multilevel, Multiple (MRO), Hierarchical, Hybrid |
| **Encapsulation** | `encapsulation.py` | `self.__brand`, `get_brand()`, `set_brand()` | Hide internal data via name mangling (`__var`) and validate updates |
| **Polymorphism** | `polymorphism.py` | Method overriding (`fuel_type()`), Duck typing | Same method name behaves differently across classes |
| **Abstraction** | `abstraction.py` | `from abc import ABC, abstractmethod` | Enforce method contracts on subclasses without exposing internals |
| **Class & Static Methods** | `dunder_and_methods.py` | `@classmethod` (`cls`), `@staticmethod`, `total_cars` | Shared class state and utility functions without instance state |
| **Dunder Methods** | `dunder_and_methods.py` | `__init__`, `__str__`, `__add__` | Customize object string display and operator (`+`) behavior |

---

## Module 13: Decorators (`09decorators`)

### 1. Key Concepts
* **First-Class Functions**: In Python, functions can be passed as arguments, returned from other functions, and assigned to variables.
* **Decorator**: A higher-order function that wraps another function to add behavior **before/after** it executes without modifying its source code.
* **`@decorator` Syntax**: Syntactic sugar for `fn = decorator(fn)`.

### 2. Architecture Diagram: Decorator Execution Flow
```mermaid
graph LR
    Call["Call: add(10, 20)"] --> Wrapper["wrapper(*args, **kwargs)"]
    Wrapper --> Before["1. Run Before Logic"]
    Before --> Orig["2. Call Original func(*args, **kwargs)"]
    Orig --> After["3. Run After Logic & Return Result"]
```

### 3. Syntax & Examples
```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before function runs")
        result = func(*args, **kwargs)   # Forward args & capture return value
        print("After function runs")
        return result
    return wrapper

@my_decorator
def add(a, b):
    return a + b

print(add(5, 3))
```

### 4. ⚠️ Common Traps & Gotchas
* **Forgetting `return result`**: If `wrapper` doesn't `return func(...)`, the decorated function will always return `None`.
* **Missing `*args, **kwargs`**: Without them, the decorator crashes on any function that accepts parameters.

---

## Module 14: NumPy — Numerical Python (`10numpy`)

### 1. Key Concepts — Why NumPy Over Python Lists?
NumPy (`import numpy as np`) provides the **`ndarray`** (N-dimensional array) object, which stores elements of the **same data type** in a **contiguous block of memory**. This allows C-speed **vectorized operations** (math on entire arrays without Python `for` loops).

| Feature | Python `list` | NumPy `ndarray` |
| :--- | :--- | :--- |
| **Data Types** | Heterogeneous (mixed types) | **Homogeneous** (single fixed `dtype`, e.g., `int64`, `float64`) |
| **Memory Layout** | Array of pointers to scattered objects | **Contiguous memory block** (compact & cache-friendly) |
| **Speed** | Slower (type checks per iteration in loops) | **10x–100x faster** (compiled C/SIMD vectorized execution) |
| **Math Operations** | `[1, 2] * 2` $\rightarrow$ `[1, 2, 1, 2]` (repeats) | `np.array([1, 2]) * 2` $\rightarrow$ `[2, 4]` (element-wise) |

### 2. Architecture Diagram: List vs `ndarray` Memory & Axis Rules
```mermaid
graph LR
    List["Python List: [10, 20, 30]"] --> Ptrs["Scattered Object Pointers (Slow)"]
    ND["NumPy ndarray: np.array([10, 20, 30])"] --> Contig["Contiguous Typed Memory Block (Fast C Vectorization)"]
```

### 3. Creating Arrays & Inspecting Attributes
```python
import numpy as np

# 1. From Python Lists
a = np.array([1, 2, 3, 4])                 # 1D array
b = np.array([[1, 2, 3], [4, 5, 6]])       # 2D matrix (2 rows, 3 cols)

# 2. Built-in Array Generators
zeros = np.zeros((2, 3))                   # 2x3 matrix of 0.0
ones  = np.ones((2, 3))                    # 2x3 matrix of 1.0
full  = np.full((2, 2), 7)                 # 2x2 matrix filled with 7
ident = np.eye(3)                          # 3x3 Identity matrix

# 3. Sequences & Random Arrays
seq1 = np.arange(0, 10, 2)                 # [0, 2, 4, 6, 8] (stop exclusive)
seq2 = np.linspace(0, 1, 5)                # 5 evenly spaced points: [0., 0.25, 0.5, 0.75, 1.]
rand = np.random.randint(1, 100, size=(2, 3))  # 2x3 random ints in [1, 100)

# 4. Essential Inspection Attributes
print(b.shape)     # (2, 3) -> (rows, columns)
print(b.ndim)      # 2      -> number of dimensions
print(b.size)      # 6      -> total number of elements
print(b.dtype)     # int64  -> data type of elements
```

### 4. Indexing, Slicing & Boolean Masking
```python
mat = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]])

# 1. 2D Indexing & Slicing: mat[row_slice, col_slice]
print(mat[0, 1])       # 20 (row 0, col 1)
print(mat[:2, 1:])     # [[20, 30], [50, 60]] (first 2 rows, cols 1 onward)

# 2. Fancy Indexing (pick specific indices)
arr = np.array([10, 20, 30, 40, 50])
print(arr[[0, 2, 4]])  # [10, 30, 50]

# 3. Boolean Masking (Filtering)
mask = arr > 25        # [False, False, True, True, True]
print(arr[mask])       # [30, 40, 50]
print(arr[arr % 20 == 0])  # [20, 40]
```

### 5. Reshaping & Combining Arrays
```python
x = np.arange(1, 7)          # [1, 2, 3, 4, 5, 6]

# 1. Reshape (-1 lets NumPy auto-calculate that dimension)
m = x.reshape(2, 3)          # [[1, 2, 3], [4, 5, 6]]
m_auto = x.reshape(3, -1)    # [[1, 2], [3, 4], [5, 6]]

# 2. Flatten to 1D
flat_copy = m.flatten()      # Returns a NEW copy
flat_view = m.ravel()        # Returns a view (faster, shares memory)

# 3. Stacking / Concatenating
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
np.vstack((a, b))            # Stack vertically (4x2) -> same as axis=0
np.hstack((a, b))            # Stack horizontally (2x4) -> same as axis=1
```

### 6. Vectorized Math, Broadcasting & `axis` Aggregations
* **Broadcasting**: NumPy automatically expands smaller arrays (like a scalar or 1D row) to match larger shapes during arithmetic without duplicating data in memory.
* **The `axis` Rule**:
  * **`axis=0`**: Collapses rows $\rightarrow$ operates **down each column** ($\downarrow$).
  * **`axis=1`**: Collapses columns $\rightarrow$ operates **across each row** ($\rightarrow$).

```python
a = np.array([[1, 2, 3],
              [4, 5, 6]])

# 1. Vectorized Math & Broadcasting
print(a + 10)                # Adds 10 to every element (scalar broadcast)
print(a * np.array([1, 2, 3]))  # Multiplies each row by [1, 2, 3]

# 2. Matrix Multiplication
m1 = np.array([[1, 2], [3, 4]])
m2 = np.array([[5, 6], [7, 8]])
print(m1 @ m2)               # Matrix dot product (also np.dot(m1, m2))

# 3. Aggregations & Axis
print(a.sum())               # 21 (all elements)
print(a.sum(axis=0))         # [5, 7, 9] (column-wise sums)
print(a.sum(axis=1))         # [6, 15]   (row-wise sums)
print(a.mean(), a.std())     # Mean = 3.5, Standard Deviation
print(a.argmax())            # 5 (index of maximum value in flattened array)
```

### 7. ⚠️ Common Traps & Gotchas
* **Slices Return Views, Not Copies**: Unlike Python lists, slicing a NumPy array shares the same memory! Changing `sub = arr[0:2]; sub[0] = 999` **also modifies `arr`**. Always call `arr[0:2].copy()` if you need an independent copy.
* **Fixed `dtype` Truncation**: Assigning a float (`3.9`) into an integer array silently truncates it to `3`. Specify `dtype=float` when creating arrays if decimals are needed.
* **`arange` vs `linspace`**: `np.arange(0, 10, 2)` excludes `10` (uses step size), whereas `np.linspace(0, 10, 5)` **includes** `10` (uses total number of points).

---

## 📊 Quick Revision Matrix

### The 4 Python Data Structures

| Structure | Literal Syntax | Mutable? | Ordered? | Duplicates? | Element Constraints | Primary Purpose |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **List** | `[1, 2, 3]` | **Yes** | Yes | Yes | Any data type | Dynamic arrays, stacks, ordered data |
| **Tuple** | `(1, 2, 3)` | **No** | Yes | Yes | Any data type | Read-only constants, coordinate pairs, dict keys |
| **Set** | `{1, 2, 3}` | **Yes** | No | **No** | **Hashable only** | Deduplication, fast $O(1)$ membership, math set ops |
| **Dictionary**| `{"k": "v"}` | **Yes** | Yes (3.7+) | Keys: **No** | Keys: **Hashable only** | Key-value records, fast lookups ($O(1)$), JSON |

### Golden 1-Line Memory Hooks
1. **String Reversal**: `text[::-1]` reverses any sequence via negative step.
2. **Single Tuple**: `(1,)` needs a trailing comma; `(1)` is just an integer.
3. **Empty Set**: `set()` creates an empty set; `{}` creates an empty dictionary.
4. **Safe Dict Access**: `d.get(k, default)` avoids `KeyError`.
5. **Loop Else**: `else:` on loops runs only if the loop finishes **without** encountering a `break`.
6. **Floor Division**: `//` truncates decimals; `/` always produces a float.
7. **Cleanup Guarantee**: `finally:` is guaranteed to execute, making it ideal for closing files/connections.
8. **Raise Exceptions**: `raise ValueError("msg")` manually triggers an exception.
9. **File Context Manager**: `with open(f, 'r') as f:` automatically closes files safely even on exceptions.
10. **OOP Inheritance**: `super().__init__(...)` delegates parent attribute initialization from a subclass.
11. **Encapsulation**: `__var` triggers name mangling; expose via getter/setter methods.
12. **Abstraction**: Inherit `ABC` and use `@abstractmethod` to enforce required methods on subclasses.
13. **NumPy Views**: Slicing an `ndarray` creates a view (shares memory); use `.copy()` to avoid mutating the original.
