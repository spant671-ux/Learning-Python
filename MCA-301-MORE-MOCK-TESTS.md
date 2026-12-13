# 📝 MCA-301: Additional Mock Question Papers (Set 2 & Set 3)

Two additional full **60-mark** mock papers following your exact exam format (**Section A: `5 × 2 = 10`**, **Section B: `5/7 × 4 = 20`**, **Section C: `2/4 × 15 = 30`**), featuring the recurring **`Animal` → `Dog` / `Cat`** and **`Shape` → `Circle` / `Rectangle`** OOP questions, with complete model answers below each paper.

---

# 📘 MOCK TEST — SET 2 (`60 Marks | 3 Hours`)

## Section A — Very Short Answer Questions (`5 × 2 = 10 Marks`)
*Attempt all five questions.*

**Q1.** What are **Python Keywords**? Give any four examples. *(2 Marks)*  
**Q2.** What is the output of `print("Python"[::-1])` and `print("Python"[1:4])`? *(2 Marks)*  
**Q3.** Differentiate between `{}` and `set()` in Python. *(2 Marks)*  
**Q4.** What is the difference between `local` and `global` variables? *(2 Marks)*  
**Q5.** What does `conn.commit()` do in Python database programming? *(2 Marks)*  

---

## Section B — Short Answer Questions (`5 × 4 = 20 Marks`)
*Attempt any **five** questions.*

**Q6.** Explain the **LEGB rule (Namespaces)** in Python with a short code example. *(4 Marks)*  
**Q7.** Write a Python program using a `while` loop to check whether a number is a **Palindrome** (e.g., `121`). *(4 Marks)*  
**Q8.** Explain **Command Line Arguments** in Python using `sys.argv` with a program to multiply two numbers passed from the terminal. *(4 Marks)*  
**Q9.** Write a Python program to demonstrate **Set operations** (Union, Intersection, Difference, Symmetric Difference) on two sets `A` and `B`. *(4 Marks)*  
**Q10.** Explain **Class Variables vs. Instance Variables** in Python OOP with an example. *(4 Marks)*  
**Q11.** What is the difference between **`w`**, **`a`**, and **`r+`** file modes? What does `tell()` return? *(4 Marks)*  
**Q12.** Write short notes on **Pandas `reindex()`** and **`sort_index()`** with a small example. *(4 Marks)*  

---

## Section C — Long Answer Questions (`2 × 15 = 30 Marks`)
*Attempt any **two** questions.*

### **Q13.** *(Recurring OOP Question — `Animal` → `Dog` & `Cat`)*
* **(a)** Create a parent class **`Animal`** with attribute `name` and method `speak()`. Extend it to create two child classes **`Dog`** and **`Cat`** that use `super().__init__()` and override `speak()` to demonstrate **Hierarchical Inheritance** and **Polymorphism**. *(9 Marks)*
* **(b)** Differentiate between **Method Overriding** and **Operator Overloading** with a short example of each. *(6 Marks)*

### **Q14.** *(Unit II — Searching & Sorting)*
* **(a)** Write a Python program to implement **Linear Search** and trace it on `[14, 7, 23, 9, 42]` to search for `23`. *(7 Marks)*
* **(b)** Write a Python program for **Selection Sort** and show each pass on `[29, 10, 14, 37, 13]`. *(8 Marks)*

### **Q15.** *(Unit II & III — Dictionary & Exception Handling)*
* **(a)** Write a Python program using a **Dictionary** to store 5 subjects' marks for multiple students and find the student with the **maximum** and **minimum** average marks. *(8 Marks)*
* **(b)** Explain **Python Standard Exceptions** (any 4) and write a program demonstrating **`try-except-else-finally`** with a custom user-defined exception. *(7 Marks)*

### **Q16.** *(Unit IV — NumPy & Matplotlib)*
* **(a)** Explain **NumPy Array Creation**, **Indexing/Slicing**, and **Array Transposition (`.T`)** with examples. *(7 Marks)*
* **(b)** Write a Python script using **Matplotlib** to draw a **Bar Chart** showing marks of 5 students, including title, axis labels, and `plt.show()`. *(8 Marks)*

---

## ✅ Model Answers — Set 2

### Section A (`2 Marks Each`)
* **Ans 1.** Keywords are reserved words in Python with predefined meanings that cannot be used as variable names. Examples: `if`, `else`, `for`, `def` *(also `class`, `while`, `return`, `True`)*.
* **Ans 2.** `"Python"[::-1]` prints **`nohtyP`**; `"Python"[1:4]` prints **`yth`**.
* **Ans 3.** `{}` creates an **empty dictionary (`dict`)**, whereas `set()` creates an **empty set (`set`)**.
* **Ans 4.** A **local** variable is declared inside a function and accessible only within it; a **global** variable is declared outside all functions and accessible throughout the module.
* **Ans 5.** `conn.commit()` permanently saves all pending DML changes (`INSERT`, `UPDATE`, `DELETE`) made in the current transaction to the database file.

### Section B (`4 Marks Each`)
* **Ans 6. LEGB Rule**: Python searches for variable names in **L**ocal $\rightarrow$ **E**nclosing $\rightarrow$ **G**lobal $\rightarrow$ **B**uilt-in order.
```python
x = "Global"
def outer():
    x = "Enclosing"
    def inner():
        x = "Local"
        print(x)   # Prints Local (L -> E -> G -> B)
    inner()
outer()
```
* **Ans 7. Palindrome Number (`while` loop)**:
```python
n = int(input("Enter number: "))
temp, rev = n, 0
while n > 0:
    rev = rev * 10 + (n % 10)
    n //= 10
print("Palindrome" if temp == rev else "Not Palindrome")
```
* **Ans 8. Command Line Arguments (`sys.argv`)**: `sys.argv` is a list where `sys.argv[0]` is the script name and `sys.argv[1:]` are CLI inputs as strings.
```python
import sys
# Run: python mul.py 4 5
print("Product:", int(sys.argv[1]) * int(sys.argv[2]))
```
* **Ans 9. Set Operations**:
```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print("Union:", A | B)           # {1, 2, 3, 4, 5, 6}
print("Intersection:", A & B)    # {3, 4}
print("Difference:", A - B)      # {1, 2}
print("Sym Diff:", A ^ B)        # {1, 2, 5, 6}
```
* **Ans 10. Class vs. Instance Variables**: Class variables are shared by all objects; instance variables (`self.x`) are unique per object.
```python
class Student:
    college = "ABC"        # Class variable
    def __init__(self, name):
        self.name = name   # Instance variable
```
* **Ans 11. File Modes & `tell()`**: `'w'` creates/overwrites file; `'a'` appends to end without wiping; `'r+'` opens existing file for both reading and writing. `f.tell()` returns the current byte position of the file pointer.
* **Ans 12. Pandas `reindex()` & `sort_index()`**:
```python
import pandas as pd
s = pd.Series([10, 20], index=["b", "a"])
print(s.sort_index())                       # Sorts by index: a, b
print(s.reindex(["a", "b", "c"], fill_value=0))  # Adds 'c' with 0
```

### Section C (`15 Marks Each`)
* **Ans 13.**
  * **(a) `Animal` → `Dog` & `Cat` (Hierarchical Inheritance + Polymorphism):**
```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"

class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        return f"{self.name} says: Woof!"

class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        return f"{self.name} says: Meow!"

pets = [Dog("Buddy"), Cat("Whiskers")]
for p in pets:
    print(p.speak())
```
  * **(b) Method Overriding vs. Operator Overloading**:
    * **Method Overriding**: A subclass redefines a parent method with the same name (`Dog.speak()` overrides `Animal.speak()`).
    * **Operator Overloading**: Redefining built-in operators (`+`, `*`) for custom objects using dunder methods like `def __add__(self, other):`.

* **Ans 14.**
  * **(a) Linear Search**: Scans from index `0` to `4` on `[14, 7, 23, 9, 42]`: `i=0` (`14 != 23`), `i=1` (`7 != 23`), `i=2` (`23 == 23` $\rightarrow$ returns index `2`).
```python
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
```
  * **(b) Selection Sort** on `[29, 10, 14, 37, 13]`:
    * Pass 1: min `10` swaps with `29` $\rightarrow$ `[10, 29, 14, 37, 13]`
    * Pass 2: min `13` swaps with `29` $\rightarrow$ `[10, 13, 14, 37, 29]`
    * Pass 3: min `14` stays $\rightarrow$ `[10, 13, 14, 37, 29]`
    * Pass 4: min `29` swaps with `37` $\rightarrow$ **`[10, 13, 14, 29, 37]`**
```python
def selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
```

* **Ans 15.**
  * **(a) Dictionary Max/Min Average Marks**:
```python
students = {
    "Aman": [80, 75, 90, 85, 70],
    "Riya": [92, 95, 88, 90, 95],
    "Karan": [60, 65, 58, 70, 62]
}
avgs = {name: sum(m) / len(m) for name, m in students.items()}
print("Max Avg:", max(avgs, key=avgs.get), max(avgs.values()))
print("Min Avg:", min(avgs, key=avgs.get), min(avgs.values()))
```
  * **(b) Standard Exceptions**: `ZeroDivisionError`, `ValueError`, `TypeError`, `KeyError`. (`try-except-else-finally` + custom `class MyError(Exception): pass`).

* **Ans 16.**
  * **(a) NumPy**: `np.array([[1, 2], [3, 4]])`, `arr[0, 1]`, `arr[:, 1]`, `arr.T` (swaps rows and columns).
  * **(b) Matplotlib Bar Chart**:
```python
import matplotlib.pyplot as plt
names = ["A", "B", "C", "D", "E"]
marks = [75, 88, 92, 65, 80]
plt.bar(names, marks, color="skyblue")
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()
```

---

# 📗 MOCK TEST — SET 3 (`60 Marks | 3 Hours`)

## Section A — Very Short Answer Questions (`5 × 2 = 10 Marks`)
*Attempt all five questions.*

**Q1.** What are **Python Identifiers**? Give one valid and one invalid example. *(2 Marks)*  
**Q2.** What is the use of the **`pass`** statement in Python? *(2 Marks)*  
**Q3.** Differentiate between **`append()`** and **`extend()`** in Python lists. *(2 Marks)*  
**Q4.** What is a **Lambda function**? Write its syntax. *(2 Marks)*  
**Q5.** What does **`np.linspace(0, 10, 5)`** return in NumPy? *(2 Marks)*  

---

## Section B — Short Answer Questions (`5 × 4 = 20 Marks`)
*Attempt any **five** questions.*

**Q6.** Explain **Nested Conditionals** and **`elif` ladder** in Python with a program to find the greatest of three numbers. *(4 Marks)*  
**Q7.** Write a Python program to generate the **Fibonacci series** up to `N` terms using a loop. *(4 Marks)*  
**Q8.** Explain **Passing Functions as Data** in Python with a short example. *(4 Marks)*  
**Q9.** Explain **with** statement (Context Manager) in File Handling and why it is better than manual `open()`/`close()`. *(4 Marks)*  
**Q10.** Explain **Built-in Class Attributes** (`__doc__`, `__name__`, `__dict__`, `__module__`, `__bases__`) with an example. *(4 Marks)*  
**Q11.** Explain **DDL** vs. **DML** operations in SQL with examples used in Python's `sqlite3`. *(4 Marks)*  
**Q12.** Write a Python program using the **`random`** module to generate `5` random integers between `100` and `500`. *(4 Marks)*  

---

## Section C — Long Answer Questions (`2 × 15 = 30 Marks`)
*Attempt any **two** questions.*

### **Q13.** *(Recurring OOP Question — `Shape` → `Circle` & `Rectangle` + Abstraction)*
* **(a)** Create an abstract base class **`Shape`** (using `ABC` and `@abstractmethod`) with abstract methods `area()` and `perimeter()`. Extend it into **`Circle`** and **`Rectangle`** classes and compute their area and perimeter. *(10 Marks)*
* **(b)** Explain **Encapsulation** (Public, Protected, Private attributes) with a brief code snippet. *(5 Marks)*

### **Q14.** *(Unit II — Insertion Sort & Recursion)*
* **(a)** Write a Python program for **Insertion Sort** and trace it on `[12, 11, 13, 5, 6]`. *(8 Marks)*
* **(b)** Explain **Recursion** and write a recursive Python function to find the **GCD** of two numbers (or **Fibonacci** term). *(7 Marks)*

### **Q15.** *(Unit III & IV — File Pointer & Pandas DataFrame)*
* **(a)** Write a Python program to demonstrate `write()`, `writelines()`, `read()`, `readlines()`, and **`seek()`** on a text file. *(7 Marks)*
* **(b)** Explain **Pandas `DataFrame`** creation, column selection, **sorting (`sort_values`)**, and **iteration (`iterrows`)** with a complete example. *(8 Marks)*

### **Q16.** *(Unit IV — NumPy Processing & Scikit-learn)*
* **(a)** Explain **NumPy Array Processing** (`sum`, `mean`, `where`, `sort`) and **Axis (`axis=0` vs `axis=1`)** with a 2D array example. *(8 Marks)*
* **(b)** Explain **Model Persistence** in Scikit-learn (`joblib`/`pickle`) and write the standard 4-step `sklearn` workflow (`load_iris`, `fit`, `predict`, `dump`). *(7 Marks)*

---

## ✅ Model Answers — Set 3

### Section A (`2 Marks Each`)
* **Ans 1.** Identifiers are user-defined names for variables, functions, or classes. Valid: `student_1`; Invalid: `1student` (cannot start with a digit).
* **Ans 2.** `pass` is an empty null statement used as a placeholder in loops, functions, or classes to avoid `IndentationError` when no code is written yet.
* **Ans 3.** `append(x)` adds `x` as a **single element** at the end (`[1, 2].append([3, 4])` $\rightarrow$ `[1, 2, [3, 4]]`); `extend(iter)` unpacks and adds **each element** individually (`[1, 2].extend([3, 4])` $\rightarrow$ `[1, 2, 3, 4]`).
* **Ans 4.** A Lambda function is an anonymous single-line function. Syntax: `lambda arguments: expression` (e.g., `add = lambda a, b: a + b`).
* **Ans 5.** `np.linspace(0, 10, 5)` returns `5` evenly spaced numbers from `0` to `10` (inclusive): `array([ 0. ,  2.5,  5. ,  7.5, 10. ])`.

### Section B (`4 Marks Each`)
* **Ans 6. Greatest of 3 Numbers (`if-elif-else` / Nested)**:
```python
a, b, c = 10, 25, 15
if a >= b and a >= c:
    print("Greatest:", a)
elif b >= a and b >= c:
    print("Greatest:", b)
else:
    print("Greatest:", c)
```
* **Ans 7. Fibonacci Series**:
```python
n = int(input("Terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
```
* **Ans 8. Passing Functions as Data**:
```python
def shout(text): return text.upper()
def greet(func): print(func("hello python"))
greet(shout)  # Output: HELLO PYTHON
```
* **Ans 9. `with` Statement**: `with open("file.txt", "r") as f:` automatically flushes and closes the file as soon as the block exits—even if an exception occurs—preventing memory leaks or file corruption.
* **Ans 10. Built-in Class Attributes**:
```python
class Demo:
    """Sample demo class"""
    x = 10
print(Demo.__name__, Demo.__doc__, Demo.__module__, Demo.__bases__, Demo.__dict__)
```
* **Ans 11. DDL vs. DML**: **DDL** defines structure (`CREATE TABLE`, `DROP TABLE`); **DML** manipulates data (`INSERT`, `SELECT`, `UPDATE`, `DELETE`).
* **Ans 12. `random` Module**:
```python
import random
for _ in range(5):
    print(random.randint(100, 500))
```

### Section C (`15 Marks Each`)
* **Ans 13.**
  * **(a) `Shape` → `Circle` & `Rectangle` (Abstraction + Inheritance):**
```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): pass

    @abstractmethod
    def perimeter(self): pass

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14 * self.r * self.r
    def perimeter(self):
        return 2 * 3.14 * self.r

class Rectangle(Shape):
    def __init__(self, l, w):
        self.l, self.w = l, w
    def area(self):
        return self.l * self.w
    def perimeter(self):
        return 2 * (self.l + self.w)

c = Circle(5)
r = Rectangle(4, 6)
print("Circle:", c.area(), c.perimeter())
print("Rectangle:", r.area(), r.perimeter())
```
  * **(b) Encapsulation**: Public (`self.a`), Protected (`self._b` — convention for class + subclasses), Private (`self.__c` — name-mangled, accessed via getters/setters).

* **Ans 14.**
  * **(a) Insertion Sort** on `[12, 11, 13, 5, 6]`:
    * `key=11`: `[11, 12, 13, 5, 6]`
    * `key=13`: `[11, 12, 13, 5, 6]`
    * `key=5`: `[5, 11, 12, 13, 6]`
    * `key=6`: **`[5, 6, 11, 12, 13]`**
```python
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key, j = arr[i], i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
```
  * **(b) Recursive GCD**:
```python
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)
print("GCD:", gcd(48, 18))  # 6
```

* **Ans 15.**
  * **(a) File Operations + `seek()`**:
```python
with open("test.txt", "w+") as f:
    f.write("Line 1\n")
    f.writelines(["Line 2\n", "Line 3\n"])
    f.seek(0)
    print("All:", f.read())
    f.seek(0)
    print("Lines list:", f.readlines())
```
  * **(b) Pandas `DataFrame`**:
```python
import pandas as pd
df = pd.DataFrame({"Name": ["Aman", "Riya", "Karan"], "Marks": [78, 92, 85]})
print(df.sort_values(by="Marks", ascending=False))
for idx, row in df.iterrows():
    print(row["Name"], row["Marks"])
```

* **Ans 16.**
  * **(a) NumPy Processing & Axes**: `axis=0` operates **column-wise** ($\downarrow$); `axis=1` operates **row-wise** ($\rightarrow$).
```python
import numpy as np
a = np.array([[10, 20], [30, 40]])
print("Col sum:", np.sum(a, axis=0))   # [40, 60]
print("Row mean:", np.mean(a, axis=1)) # [15., 35.]
print("Where:", np.where(a > 20, 1, 0))
```
  * **(b) Scikit-learn + Model Persistence**: Saving trained models with `joblib.dump(model, "model.pkl")` and reloading with `joblib.load("model.pkl")` avoids retraining.
```python
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
import joblib

iris = load_iris()
clf = DecisionTreeClassifier().fit(iris.data, iris.target)
print("Pred:", clf.predict([iris.data[0]]))
joblib.dump(clf, "iris.pkl")
```
