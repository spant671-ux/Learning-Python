# Class/Static Methods, Class Attributes & Dunder Methods in Python (OOP)
# Covers the remaining core OOP features:
# 1. Class Attributes vs Instance Attributes
# 2. Instance Methods (self) vs Class Methods (@classmethod) vs Static Methods (@staticmethod)
# 3. Dunder (Magic) Methods (__str__, __add__)


class Car:
    # Class Attribute: Shared across ALL instances of the Car class
    total_cars = 0

    def __init__(self, brand, model):
        # Instance Attributes: Unique to each individual object
        self.brand = brand
        self.model = model
        # Increment class-wide counter whenever a new Car is created
        Car.total_cars += 1

    # 1. Instance Method: Operates on a specific object instance (receives 'self')
    def tell_model(self):
        return f"{self.brand} {self.model}"

    # 2. Class Method: Operates on the class itself (receives 'cls')
    @classmethod
    def get_total_cars(cls):
        return f"Total cars created: {cls.total_cars}"

    # 3. Static Method: Utility function inside a class; does NOT receive 'self' or 'cls'
    @staticmethod
    def general_description():
        return "Cars are wheeled motor vehicles used for transportation."

    # 4. Dunder Method (__str__): Controls what print(obj) displays
    def __str__(self):
        return f"Car(brand='{self.brand}', model='{self.model}')"


# --- Operator Overloading with Dunder __add__ ---
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Defines custom behavior for '+' between two Point objects
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Point({self.x}, {self.y})"


# --- Testing ---
c1 = Car("Toyota", "Corolla")
c2 = Car("Honda", "Civic")

print("Using __str__:", c1)
print("Class method:", Car.get_total_cars())
print("Static method:", Car.general_description())

p1 = Point(2, 3)
p2 = Point(4, 5)
print("Dunder __add__ (p1 + p2):", p1 + p2)
