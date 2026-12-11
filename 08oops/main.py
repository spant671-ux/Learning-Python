# Object-Oriented Programming (OOP) in Python: Classes & Objects

# A class is a blueprint/template used to create objects (instances)
class Car:
    # Constructor method (__init__): automatically runs when a new object is created.
    # 'self' refers to the current instance of the class being created or accessed.
    def __init__(self, brand, model):
        # Instance attributes: variables unique to each object
        self.brand = brand
        self.model = model

    # Instance method: a function defined inside a class that operates on the object's data
    def tell_model(self):
        return f"{self.brand} {self.model}"


# Creating an object (instantiation) of the Car class
my_car = Car("Ferrari", "GT")

# Calling the instance method on my_car -> Output: Ferrari GT
print(my_car.tell_model())

# --- Inheritance ---
# Child class (subclass) Electric_Car inherits attributes and methods from Parent class (superclass) Car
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

# Calling an inherited method from the parent Car class -> Output: Tesla Roadster
print(my_tesla.tell_model())


