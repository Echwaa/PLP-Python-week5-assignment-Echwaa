# DESIGNING & ENCAPSULATING CLASSES

# Assignment 1: Design Your Own Class - Superhero example

class Superhero:
    def __init__(self, name, superpower, strength_level):
        self.name = name
        self.superpower = superpower
        self.strength_level = strength_level
    
    def display_info(self):
        print(f"Superhero: {self.name}")
        print(f"Power: {self.superpower}")
        print(f"Strength Level: {self.strength_level}")
    
    def use_power(self):
        print(f"{self.name} uses {self.superpower}!")
    
# Inheritance example - A specialized superhero: FlyingSuperhero
class FlyingSuperhero(Superhero):
    def __init__(self, name, superpower, strength_level, fly_speed):
        super().__init__(name, superpower, strength_level)
        self.fly_speed = fly_speed
    
    # Override use_power method (polymorphism)
    def use_power(self):
        print(f"{self.name} is flying at {self.fly_speed} km/h with {self.superpower}!")

# Example usage for Assignment 1
hero1 = Superhero("Strongman", "Super Strength", 90)
hero1.display_info()
hero1.use_power()

hero2 = FlyingSuperhero("Skyhawk", "Flight and Vision", 85, 600)
hero2.display_info()
hero2.use_power()

print("\n---\n")

# Activity 2: Polymorphism Challenge

class Vehicle:
    def move(self):
        pass   # Base method, to be overridden

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

# Using the polymorphic behavior
vehicles = [Car(), Plane()]

for v in vehicles:
    v.move()
