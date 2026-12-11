# Encapsulation in Python (OOP)
# Encapsulation bundles data (attributes) and methods into a single unit (class)
# and restricts direct external access to sensitive internal data.
#
# Python Access Modifiers (by naming convention / name mangling):
# 1. Public    (var)   : Accessible from anywhere (inside & outside the class).
# 2. Protected (_var)  : Single underscore convention; meant for internal & subclass use.
# 3. Private   (__var) : Double underscore triggers Name Mangling (_ClassName__var),
#                        preventing accidental direct access from outside the class.


class Car:
    def __init__(self, brand, model, color):
        self.__brand = brand   # Private attribute (cannot be accessed directly as obj.__brand)
        self._color = color    # Protected attribute (convention: internal/subclass use)
        self.model = model     # Public attribute (freely accessible)

    # Getter method: Provides controlled read access to the private __brand attribute
    def get_brand(self):
        return f"{self.__brand}!"

    # Setter method: Provides controlled write access with validation
    def set_brand(self, new_brand):
        if isinstance(new_brand, str) and len(new_brand.strip()) > 0:
            self.__brand = new_brand
        else:
            print("Invalid brand name!")

    def tell_model(self):
        return f"{self.__brand} {self.model} ({self._color})"


class Electric_Car(Car):
    def __init__(self, brand, model, color, battery_size):
        super().__init__(brand, model, color)
        self.battery_size = battery_size

    def show_details(self):
        # Subclasses can access protected '_color' and public 'model',
        # and use the getter method for private '__brand'
        return f"{self.get_brand()} {self.model} - {self._color}, Battery: {self.battery_size}"


# --- Testing Access Modifiers ---
my_car = Car("Ferrari", "GT", "Red")

# 1. Public attribute access -> Works directly
print("Public model:", my_car.model)

# 2. Private attribute access -> Raises AttributeError if accessed directly:
# print(my_car.__brand)  # AttributeError: 'Car' object has no attribute '__brand'

# 3. Accessing & updating private data safely via Getter and Setter:
print("Private brand via getter:", my_car.get_brand())
my_car.set_brand("Lamborghini")
print("Updated car info:", my_car.tell_model())

# 4. Protected attribute in subclass:
my_tesla = Electric_Car("Tesla", "Roadster", "White", "85kWH")
print("Subclass details:", my_tesla.show_details())
