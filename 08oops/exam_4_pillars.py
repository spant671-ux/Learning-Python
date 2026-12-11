# Exam-Ready Short Examples: The 4 Pillars of OOP
# Sweet, simple, and easy-to-write examples for exam questions.


# ==========================================
# 1. ENCAPSULATION (Data Hiding + Getters/Setters)
# ==========================================
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance      # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):            # Getter method
        return self.__balance


acc = BankAccount(1000)
acc.deposit(500)
print("1. Encapsulation -> Balance:", acc.get_balance())


# ==========================================
# 2. INHERITANCE (Reusing Parent Properties)
# ==========================================
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)        # Calls Animal's constructor
        self.breed = breed

    def bark(self):
        return f"{self.name} ({self.breed}) is barking"


d = Dog("Buddy", "Labrador")
print("2. Inheritance   ->", d.eat(), "|", d.bark())


# ==========================================
# 3. POLYMORPHISM (Shape -> Circle & Rectangle)
# ==========================================
# Classic exam question: Same method name area() behaves differently per shape
class Shape:
    def area(self):
        return 0


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):                   # Method Overriding
        return 3.14 * self.radius * self.radius


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):                   # Method Overriding
        return self.length * self.width


shapes = [Circle(5), Rectangle(4, 6)]
print("3. Polymorphism  ->", [s.area() for s in shapes])


# ==========================================
# 4. ABSTRACTION (Hiding Details via ABC)
# ==========================================
from abc import ABC, abstractmethod


class AbstractShape(ABC):
    @abstractmethod
    def area(self):                   # Subclasses MUST implement this
        pass


class Rect(AbstractShape):
    def __init__(self, l, w):
        self.l = l
        self.w = w

    def area(self):
        return self.l * self.w


r = Rect(5, 3)
print("4. Abstraction   -> Rectangle Area:", r.area())
