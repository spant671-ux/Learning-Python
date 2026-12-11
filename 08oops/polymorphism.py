# Polymorphism in Python (OOP)
# "Poly" = Many, "Morph" = Forms.
# Polymorphism allows the same method name or operator to behave differently
# depending on the object or data type using it.


# --- 1. Method Overriding (Inheritance-Based Polymorphism) ---
# A child class redefines a method that already exists in the parent class.

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def fuel_type(self):
        return "Petrol or Diesel"


class Electric_Car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

    # Overriding the parent's fuel_type() method with electric-specific behavior
    def fuel_type(self):
        return "Electric Charge"


safari = Car("Tata", "Safari")
nexon_ev = Electric_Car("Tata", "Nexon EV", "40kWH")

# Same method call (.fuel_type()), different output based on the object's class:
print(f"{safari.brand} {safari.model} uses: {safari.fuel_type()}")
print(f"{nexon_ev.brand} {nexon_ev.model} uses: {nexon_ev.fuel_type()}")


# --- 2. Duck Typing (Interface-Based Polymorphism) ---
# "If it walks like a duck and quacks like a duck, it's a duck."
# Unrelated classes can share the same method name and be used interchangeably.

class Bike:
    def move(self):
        return "Bike rides on two wheels"


class Airplane:
    def move(self):
        return "Airplane flies in the sky"


# Both objects respond to .move() without needing a common parent class
print("\n--- Duck Typing Demo ---")
for vehicle in [Bike(), Airplane()]:
    print(vehicle.move())


# --- 3. Operator Overloading (Built-in Example) ---
# The '+' operator performs arithmetic addition on ints, but concatenation on strings:
print("\n--- Operator Polymorphism ---")
print("10 + 20 =", 10 + 20)
print("'Hello ' + 'World' =", "Hello " + "World")
