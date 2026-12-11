# Inheritance in Python (OOP)
# Inheritance allows a child class (subclass) to inherit attributes and methods
# from a parent class (superclass), promoting code reuse and logical hierarchy.


# Parent Class (Superclass)
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def tell_model(self):
        return f"{self.brand} {self.model}"


# Child Class (Subclass)
# Electric_Car inherits attributes and methods from Car
class Electric_Car(Car):
    def __init__(self, brand, model, battery_size):
        # super() calls the parent (Car) constructor to initialize brand and model
        super().__init__(brand, model)
        # Child-specific instance attribute
        self.battery_size = battery_size


# Instantiating the child class
my_tesla = Electric_Car("Tesla", "Roadster", "85kWH")

# Accessing inherited attributes directly
print(f"Car's name is {my_tesla.brand} and model is {my_tesla.model}")
print(f"Battery capacity: {my_tesla.battery_size}")

# Calling an inherited method from the parent Car class -> Output: Tesla Roadster
print(my_tesla.tell_model())
