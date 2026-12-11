# Inheritance in Python (OOP)
# Inheritance allows a child class (subclass) to inherit attributes and methods
# from a parent class (superclass), promoting code reuse and logical hierarchy.
#
# 5 Types of Inheritance in Python:
# 1. Single Inheritance       : 1 Parent -> 1 Child
# 2. Multilevel Inheritance   : Grandparent -> Parent -> Child (chain)
# 3. Multiple Inheritance     : Parent1 + Parent2 -> 1 Child
# 4. Hierarchical Inheritance : 1 Parent -> Child1, Child2, ...
# 5. Hybrid Inheritance       : Combination of two or more inheritance types


# --- 1. Single Inheritance (1 Parent -> 1 Child) ---
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def tell_model(self):
        return f"{self.brand} {self.model}"


class Electric_Car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)  # Calls parent (Car) constructor
        self.battery_size = battery_size


my_tesla = Electric_Car("Tesla", "Roadster", "85kWH")
print("1. Single Inheritance ->", my_tesla.tell_model(), "| Battery:", my_tesla.battery_size)


# --- 2. Multilevel Inheritance (Grandparent -> Parent -> Child) ---
class Vehicle:
    def start(self):
        return "Vehicle started"


class FourWheeler(Vehicle):
    def wheels(self):
        return "Has 4 wheels"


class Sedan(FourWheeler):
    def style(self):
        return "Comfortable sedan"


s = Sedan()
print("2. Multilevel         ->", s.start(), "|", s.wheels(), "|", s.style())


# --- 3. Multiple Inheritance (2+ Parents -> 1 Child) ---
# Python resolves method conflicts left-to-right using MRO (Method Resolution Order).
class Father:
    def skills(self):
        return "Driving"


class Mother:
    def hobby(self):
        return "Painting"


class Child(Father, Mother):
    pass


c = Child()
print("3. Multiple           ->", c.skills(), "&", c.hobby())


# --- 4. Hierarchical Inheritance (1 Parent -> Multiple Children) ---
class Shape:
    def info(self):
        return "2D Geometric Shape"


class Circle(Shape):
    def shape_name(self):
        return "Circle"


class Rectangle(Shape):
    def shape_name(self):
        return "Rectangle"


print("4. Hierarchical       ->", Circle().info(), ":", Circle().shape_name(), "&", Rectangle().shape_name())


# --- 5. Hybrid Inheritance (Combination of Hierarchical + Multiple) ---
class A:
    def show_a(self):
        return "Class A"


class B(A):
    def show_b(self):
        return "Class B"


class C(A):
    def show_c(self):
        return "Class C"


class D(B, C):  # Inherits from both B and C (which both inherit from A)
    def show_d(self):
        return "Class D"


d = D()
print("5. Hybrid             ->", d.show_a(), "->", d.show_b(), "&", d.show_c(), "->", d.show_d())
