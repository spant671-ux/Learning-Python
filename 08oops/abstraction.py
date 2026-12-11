# Abstraction in Python (OOP)
# Abstraction hides complex internal implementation details and exposes only
# essential features/contracts to the user.
#
# Python implements abstraction using the built-in 'abc' (Abstract Base Classes) module:
# - Inherit from 'ABC' to make a class abstract.
# - Use '@abstractmethod' decorator to force child classes to implement specific methods.

from abc import ABC, abstractmethod


# Abstract Base Class (Blueprint/Contract — cannot be instantiated directly)
class Shape(ABC):
    @abstractmethod
    def area(self):
        """Every subclass MUST implement its own area() method."""
        pass

    @abstractmethod
    def perimeter(self):
        """Every subclass MUST implement its own perimeter() method."""
        pass


# Concrete Subclass 1: Circle
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def perimeter(self):
        return 2 * 3.14 * self.radius


# Concrete Subclass 2: Square
class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

    def perimeter(self):
        return 4 * self.side


# --- Testing Abstraction ---
# Trying to instantiate an abstract class directly raises TypeError:
# s = Shape()  # TypeError: Can't instantiate abstract class Shape without an implementation for abstract methods 'area', 'perimeter'

circle = Circle(5)
square = Square(4)

print(f"Circle (r=5) -> Area: {circle.area()}, Perimeter: {circle.perimeter()}")
print(f"Square (s=4) -> Area: {square.area()}, Perimeter: {square.perimeter()}")
