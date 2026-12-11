# Object-Oriented Programming (OOP) in Python: Classes & Objects

# A class is a blueprint/template used to create objects (instances)
class Car:
    # Constructor method (__init__): automatically runs when a new object is created.
    # 'self' refers to the current instance of the class being created or accessed.
    def __init__(self, brand, model):
        # Instance attributes: variables unique to each object
        self.brand = brand
        self.model = model

    def get_brand(self):
        return self.brand + "!"

    # Instance method: a function defined inside a class that operates on the object's data
    def tell_model(self):
        return f"{self.brand} {self.model}"


# Creating an object (instantiation) of the Car class
my_car = Car("Ferrari", "GT")

# Calling the instance method on my_car -> Output: Ferrari GT
print(my_car.tell_model())
