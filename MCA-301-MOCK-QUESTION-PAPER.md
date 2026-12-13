# 📝 MCA-301: Python Programming — Mock Question Paper

**Course**: Master of Computer Applications (MCA) — Semester III  
**Subject Code**: `MCA-301` | **Time**: `3 Hours` | **Maximum Marks**: `60`

---

## General Instructions:
1. All sections are structured as per the End-Term External Exam pattern (`60 Marks`).
2. **Section A**: Attempt **all 5** questions (`5 × 2 = 10 Marks`). Keep answers brief (1–2 sentences or exact output).
3. **Section B**: Attempt **any 5** out of 7 questions (`5 × 4 = 20 Marks`). Include short code examples where applicable.
4. **Section C**: Attempt **any 2** out of 4 questions (`2 × 15 = 30 Marks`). Provide detailed explanations, diagrams/steps, and complete programs.

---

## Section A — Very Short Answer Questions (`5 × 2 = 10 Marks`)
*Attempt all five questions.*

**Q1.** What is the difference between `/` and `//` operators in Python? Give one example of each. *(2 Marks)*  
**Q2.** Why does `eval(input())` behave differently from `input()`? *(2 Marks)*  
**Q3.** Differentiate between a **tuple** `(5)` and `(5,)` in Python. *(2 Marks)*  
**Q4.** What is the purpose of `seek(0)` in file handling? *(2 Marks)*  
**Q5.** Name any four built-in class attributes in Python (e.g., `__doc__`). *(2 Marks)*  

---

## Section B — Short Answer Questions (`5 × 4 = 20 Marks`)
*Attempt any **five** questions.*

**Q6.** Explain **mutable vs. immutable** data types in Python with examples and show how `id()` behaves for both. *(4 Marks)*  
**Q7.** Differentiate between **`break`**, **`continue`**, and **`pass`** statements with a short loop example. *(4 Marks)*  
**Q8.** Explain **formal vs. actual parameters** and **default arguments** in Python functions with an example. *(4 Marks)*  
**Q9.** What are **Python Modules and Packages**? Explain the role of `__init__.py` and `if __name__ == "__main__":`. *(4 Marks)*  
**Q10.** Explain **exception handling** in Python using `try`, `except`, `else`, and `finally`. How do you create a **user-defined exception**? *(4 Marks)*  
**Q11.** Compare **`read()`**, **`readline()`**, and **`readlines()`** in Python file handling. *(4 Marks)*  
**Q12.** Write short notes on **NumPy Universal Functions (`ufunc`)** and **Array I/O** (`np.save`, `np.load`, `np.savetxt`). *(4 Marks)*  

---

## Section C — Long Answer Questions (`2 × 15 = 30 Marks`)
*Attempt any **two** questions.*

### **Q13.** *(Unit II — Searching, Sorting & Data Structures)*
* **(a)** Write a Python program to implement **Binary Search** on a sorted list and explain how it differs from Linear Search. *(7 Marks)*
* **(b)** Write a Python program for **Bubble Sort** (or **Selection Sort**) and trace it on the list `[34, 12, 5, 66, 20]`. *(8 Marks)*

---

### **Q14.** *(Unit III — Object-Oriented Programming)*
* **(a)** Explain **Inheritance** and **`super()`** in Python. Illustrate with a `Shape` parent class and `Circle` & `Rectangle` child classes demonstrating **Method Overriding (Polymorphism)**. *(8 Marks)*
* **(b)** Explain **Operator Overloading** with an example of `__add__`, and explain how Python destroys objects using **`__del__`** and Garbage Collection. *(7 Marks)*

---

### **Q15.** *(Unit IV — Databases & Pandas)*
* **(a)** Explain **DDL** and **DML** operations in Python using **`sqlite3`**. Write a complete program to connect to a database, create a `student` table, insert a record, read it, and update it. *(8 Marks)*
* **(b)** Explain **Series**, **DataFrame**, and **Panel** in Pandas. Write short code examples demonstrating **re-indexing (`reindex`)**, **sorting (`sort_values`)**, and **row iteration (`iterrows`)**. *(7 Marks)*

---

### **Q16.** *(Unit I, II & IV — Functions, Visualization & Machine Learning)*
* **(a)** Explain **Recursion** vs. **Lambda functions** in Python. Write a recursive function for **Factorial** and a `lambda` example passed as data to another function. *(7 Marks)*
* **(b)** Explain the standard **Scikit-learn (`sklearn`)** workflow (loading a dataset, training with `fit()`, predicting with `predict()`, and **Model Persistence** using `joblib`/`pickle`) and write a short **Matplotlib** script to plot a line chart. *(8 Marks)*

---

## ✅ Complete Model Answers

### Section A — Answers (`2 Marks Each`)

**Ans 1.** `/` performs **true (float) division** and always returns a float (`10 / 4 = 2.5`), whereas `//` performs **floor (integer) division** and discards the decimal remainder (`10 // 4 = 2`).

**Ans 2.** `input()` always returns user input as a **string (`str`)**, whereas `eval(input())` parses and evaluates the entered string as a valid **Python expression** and returns its actual type (e.g., typing `10 + 5` returns `15` as an `int`, or `[1, 2]` as a `list`).

**Ans 3.** `(5)` without a comma is evaluated as normal mathematical parentheses and has type **`int`**, whereas `(5,)` with a trailing comma creates a **single-element `tuple`**.

**Ans 4.** `seek(0)` moves the file pointer (cursor) back to **byte position `0` (the start of the file)**, allowing you to re-read a file after writing or reading it.

**Ans 5.** Four built-in class attributes in Python are:
1. `__doc__` (class docstring)
2. `__name__` (class name)
3. `__module__` (module name where the class is defined)
4. `__bases__` (tuple of parent classes) *(also `__dict__`)*

---

### Section B — Answers (`4 Marks Each`)

**Ans 6. Mutable vs. Immutable Data Types:**
* **Mutable types** (`list`, `dict`, `set`) can be modified **in-place** after creation, so their memory address (`id()`) stays the **same**.
* **Immutable types** (`int`, `float`, `str`, `tuple`, `bool`) **cannot** be modified after creation; changing the variable creates a **new object** at a different `id()`.
```python
x = 10
print(id(x))     # e.g., 140701001
x = x + 5        # New object created -> DIFFERENT id()
print(id(x))

L = [1, 2]
print(id(L))     # e.g., 210452008
L.append(3)      # Modified in-place -> SAME id()
print(id(L))
```

**Ans 7. `break` vs. `continue` vs. `pass`:**
* **`break`**: Terminates the entire loop immediately.
* **`continue`**: Skips only the current iteration and jumps to the next iteration.
* **`pass`**: A null placeholder statement that does nothing (prevents syntax errors in empty blocks).
```python
for i in range(1, 6):
    if i == 2:
        continue       # Skips 2
    if i == 5:
        break          # Exits loop at 5
    print(i, end=" ")  # Output: 1 3 4

def future_func():
    pass               # Empty placeholder
```

**Ans 8. Formal vs. Actual Parameters & Default Arguments:**
* **Formal Parameters**: Variable names listed in the function definition (`def add(a, b):`).
* **Actual Parameters (Arguments)**: Real values passed when calling the function (`add(10, 20)`).
* **Default Arguments**: Provide a fallback value if an argument is omitted during the call (must always follow non-default parameters).
```python
def greet(name, msg="Welcome"):  # name, msg = Formal parameters; msg has default
    print(f"{msg}, {name}!")

greet("Sans")                    # "Sans" = Actual parameter -> Welcome, Sans!
greet("Sans", "Hello")           # Hello, Sans!
```

**Ans 9. Modules, Packages, `__init__.py` & `__name__ == "__main__"`:**
* **Module**: Any `.py` file containing reusable Python code (functions, classes, variables) imported using `import module_name`.
* **Package**: A directory containing multiple related modules and a special **`__init__.py`** file, which tells Python to treat the folder as a package.
* **`if __name__ == "__main__":`**: Ensures that the block inside it runs **only when the file is executed directly**, and **not** when it is imported into another file as a module.

**Ans 10. Exception Handling & User-Defined Exceptions:**
* `try`: Contains code that might raise an error.
* `except`: Catches and handles the exception.
* `else`: Executes **only if no exception** occurred in `try`.
* `finally`: **Always** executes (used for cleanup).
* **User-Defined Exception**: Created by inheriting from `Exception`.
```python
class AgeError(Exception):
    pass

try:
    age = int(input("Enter age: "))
    if age < 0:
        raise AgeError("Age cannot be negative!")
except AgeError as e:
    print("Error:", e)
else:
    print("Valid age:", age)
finally:
    print("Done.")
```

**Ans 11. `read()` vs. `readline()` vs. `readlines()`:**
| Method | Return Type | Behavior |
| :--- | :--- | :--- |
| **`read(n)`** | `str` | Reads the entire file (or `n` characters) as one single string. |
| **`readline()`** | `str` | Reads **one line** at a time (up to `\n`) and moves the pointer forward. |
| **`readlines()`** | `list[str]` | Reads **all lines** into a Python list, where each element is a line string. |

**Ans 12. NumPy `ufunc` & Array I/O:**
* **Universal Functions (`ufunc`)**: Fast, vectorized C-level functions that operate **element-by-element** on entire `ndarray` objects without Python loops (e.g., `np.sqrt(arr)`, `np.exp(arr)`, `np.add(a, b)`).
* **Array I/O**:
  * **Binary format (`.npy`)**: `np.save("data.npy", arr)` saves an array; `np.load("data.npy")` loads it back quickly with exact dtype/shape.
  * **Text format (`.txt`/`.csv`)**: `np.savetxt("data.txt", arr)` exports as plain text; `np.loadtxt("data.txt")` reads it back.

---

### Section C — Answers (`15 Marks Each`)

### **Ans 13.**
**(a) Binary Search vs. Linear Search (`7 Marks`)**
* **Linear Search** checks elements sequentially from index `0` to `n-1` ($O(n)$) and works on **unsorted or sorted** lists.
* **Binary Search** requires a **sorted** list and repeatedly halves the search space by comparing the target with `arr[mid]` ($O(\log n)$).
```python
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

nums = [5, 12, 20, 34, 66]
print("Found at index:", binary_search(nums, 34))  # Output: 3
```

**(b) Bubble Sort & Trace on `[34, 12, 5, 66, 20]` (`8 Marks`)**
```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

data = [34, 12, 5, 66, 20]
bubble_sort(data)
print("Sorted:", data)  # [5, 12, 20, 34, 66]
```
**Step-by-Step Trace:**
* **Initial**: `[34, 12, 5, 66, 20]`
* **Pass 1**: `(34,12)` swap $\rightarrow$ `[12, 34, 5, 66, 20]`; `(34,5)` swap $\rightarrow$ `[12, 5, 34, 66, 20]`; `(34,66)` ok; `(66,20)` swap $\rightarrow$ **`[12, 5, 34, 20, 66]`** (`66` fixed)
* **Pass 2**: `(12,5)` swap $\rightarrow$ `[5, 12, 34, 20, 66]`; `(12,34)` ok; `(34,20)` swap $\rightarrow$ **`[5, 12, 20, 34, 66]`** (`34` fixed)
* **Pass 3 & 4**: No swaps needed $\rightarrow$ Final sorted list: **`[5, 12, 20, 34, 66]`**.

---

### **Ans 14.**
**(a) Inheritance, `super()` & Method Overriding (`8 Marks`)**
* **Inheritance** allows a child class to reuse attributes/methods of a parent class. **`super()`** invokes the parent constructor/methods. **Method Overriding** occurs when a child class redefines a parent method with the same name for specialized behavior (Polymorphism).
```python
class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        return 0

class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):  # Method Overriding
        return 3.14 * self.radius * self.radius

class Rectangle(Shape):
    def __init__(self, length, width):
        super().__init__("Rectangle")
        self.length = length
        self.width = width

    def area(self):  # Method Overriding
        return self.length * self.width

for s in [Circle(5), Rectangle(4, 6)]:
    print(s.name, "Area:", s.area())
```

**(b) Operator Overloading (`__add__`) & Object Destruction (`__del__`) (`7 Marks`)**
* **Operator Overloading**: Lets standard operators (`+`, `-`, `*`) work on user-defined objects by defining dunder methods like `__add__`.
* **Destroying Objects (`__del__` & Garbage Collection)**: Python automatically reclaims unused memory via **reference counting** and **garbage collection**. The destructor `def __del__(self):` runs right before an object is destroyed (via `del obj` or program exit).
```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):     # Overloads '+'
        return Point(self.x + other.x, self.y + other.y)

    def __del__(self):            # Destructor
        print(f"Point({self.x}, {self.y}) destroyed")

p1, p2 = Point(2, 3), Point(4, 5)
p3 = p1 + p2                      # Calls p1.__add__(p2)
print(p3.x, p3.y)                 # Output: 6 8
del p1                            # Triggers __del__
```

---

### **Ans 15.**
**(a) `sqlite3` DDL & DML Operations (`8 Marks`)**
* **DDL (Data Definition Language)**: Defines database/table structure (`CREATE`, `ALTER`, `DROP`).
* **DML (Data Manipulation Language)**: Inserts, updates, deletes, and queries data (`INSERT`, `UPDATE`, `DELETE`, `SELECT`).
```python
import sqlite3

conn = sqlite3.connect("college.db")  # 1. Connect
cur = conn.cursor()                   # 2. Cursor

# DDL: Create table
cur.execute("CREATE TABLE IF NOT EXISTS student (id INT, name TEXT)")

# DML: Insert, Select, Update
cur.execute("INSERT INTO student VALUES (1, 'Aman')")
cur.execute("SELECT * FROM student")
print("Before update:", cur.fetchall())
cur.execute("UPDATE student SET name = 'Aman Verma' WHERE id = 1")

conn.commit()                         # 3. Save changes
conn.close()                          # 4. Close connection
```

**(b) Pandas `Series`, `DataFrame`, `Panel`, Re-indexing, Sorting & Iteration (`7 Marks`)**
* **`Series`**: 1D labeled array (single column).
* **`DataFrame`**: 2D labeled table of rows and columns (like Excel/SQL).
* **`Panel`**: Legacy 3D labeled container (`items`, `major_axis`, `minor_axis`; deprecated in modern Pandas in favor of MultiIndex DataFrames).
```python
import pandas as pd

# Re-indexing
s = pd.Series([10, 20], index=["a", "b"])
print(s.reindex(["a", "b", "c"], fill_value=0))

# Sorting & Iteration
df = pd.DataFrame({"Name": ["Aman", "Riya"], "Marks": [78, 92]})
print(df.sort_values(by="Marks", ascending=False))

for idx, row in df.iterrows():
    print(row["Name"], "->", row["Marks"])
```

---

### **Ans 16.**
**(a) Recursion vs. Lambda Functions (`7 Marks`)**
* **Recursion**: A function calling itself repeatedly until a **base case** is reached.
* **Lambda Function**: An anonymous single-expression function (`lambda args: expr`) that can be passed as data to other functions.
```python
# 1. Recursive Factorial
def factorial(n):
    if n <= 1:                    # Base case
        return 1
    return n * factorial(n - 1)   # Recursive call

print("5! =", factorial(5))       # 120

# 2. Lambda passed as data
def apply_op(func, val):
    return func(val)

print(apply_op(lambda x: x * x, 6))  # 36
```

**(b) Scikit-learn Workflow, Model Persistence & Matplotlib (`8 Marks`)**
* **Scikit-learn Steps**: (1) Load dataset (`load_iris`), (2) Split (`train_test_split`), (3) Train (`model.fit`), (4) Predict (`model.predict`), (5) **Model Persistence** (save/load trained model to disk via `joblib` or `pickle` so it doesn't need retraining).
```python
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
import joblib
import matplotlib.pyplot as plt

# Scikit-learn: Train, Predict & Persist
iris = load_iris()
model = DecisionTreeClassifier()
model.fit(iris.data, iris.target)
print("Prediction:", model.predict([iris.data[0]]))
joblib.dump(model, "iris_model.pkl")
loaded = joblib.load("iris_model.pkl")

# Matplotlib: Line Chart
x = [1, 2, 3, 4]
y = [10, 25, 18, 30]
plt.plot(x, y, marker="o")
plt.title("Sample Line Chart")
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")
plt.show()
```
