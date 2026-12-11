# Class/Static Methods, Class Attributes & Dunder Methods in Python (OOP)
# Methods define behaviors inside a class, while dunder (double-underscore) methods
# let custom objects work seamlessly with Python's built-in functions and operators.
#
# Core Concepts Covered:
# - Class vs Instance Attributes : Shared across all objects vs unique per object.
# - Instance / Class / Static    : Different method bindings (self, cls, or neither).
# - Dunder (Magic) Methods       : Special methods like __init__, __str__, and __add__.


# --- 1. Attributes, Method Types & __str__ ---
class Car:
    # Class Attribute: Shared across ALL instances of the Car class
    total_cars = 0

    def __init__(self, brand, model):
        # Instance Attributes: Unique to each individual Car object
        self.brand = brand
        self.model = model
        Car.total_cars += 1

    # --- Instance Method ---
    # Regular method bound to an object instance ('self'); accesses/modifies object-specific data.
    def tell_model(self):
        return f"{self.brand} {self.model}"

    # --- Class Method (@classmethod) ---
    # Bound to the class itself rather than an instance; receives 'cls' as its first parameter.
    # Used to read or modify class-level attributes (shared across all objects) without needing an instance.
    @classmethod
    def get_total_cars(cls):
        return f"Total cars created: {cls.total_cars}"

    # --- Static Method (@staticmethod) ---
    # A standalone helper/utility function placed inside a class for logical grouping.
    # Takes neither 'self' nor 'cls', so it cannot access or modify object or class state.
    @staticmethod
    def general_description():
        return "Cars are wheeled motor vehicles used for transportation."

    # Dunder Method (__str__): Controls what print(obj) displays instead of a memory address
    def __str__(self):
        return f"Car(brand='{self.brand}', model='{self.model}')"


# --- 2. Operator Overloading with Dunder __add__ ---
# Allows standard operators like '+' to work on custom objects.
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Automatically called when you write 'p1 + p2' (p1.__add__(p2))
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Point({self.x}, {self.y})"


# --- Testing ---
c1 = Car("Toyota", "Corolla")
c2 = Car("Honda", "Civic")

print("Instance method:", c1.tell_model())
print("Using __str__:", c1)                        # Calls c1.__str__()
print("Class method:", Car.get_total_cars())       # Called directly on the class
print("Static method:", Car.general_description()) # No object or class state needed

p1 = Point(2, 3)
p2 = Point(4, 5)
print("Dunder __add__ (p1 + p2):", p1 + p2)        # Calls p1.__add__(p2)
