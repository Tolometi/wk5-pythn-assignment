# Class for a vehicle that drives
class Car:
    def __init__(self, make):
        self.make = make

    def move(self):
        """A car's specific move action."""
        print(f"The {self.make} is driving 🚗.")

# Class for a vehicle that flies
class Plane:
    def __init__(self, model):
        self.model = model

    def move(self):
        """A plane's specific move action."""
        print(f"The {self.model} is flying ✈️.")

# Class for an animal that runs
class Animal:
    def __init__(self, name):
        self.name = name

    def move(self):
        """An animal's specific move action."""
        print(f"The {self.name} is running 🏃.")

# A polymorphic function that can handle different objects
def perform_move(item):
    """
    This function takes any object and calls its move() method.
    The output changes depending on the object's type.
    """
    item.move()

# Create objects of different classes
my_car = Car("Toyota")
my_plane = Plane("Boeing 747")
my_animal = Animal("Cheetah")

print("--- Polymorphism Demonstration ---")
perform_move(my_car)
perform_move(my_plane)
perform_move(my_animal)
