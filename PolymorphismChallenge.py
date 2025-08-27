# Base class for vehicles
class Vehicle:
    def move(self):
        # Generic move method (can be overridden)
        print("Moving...")

# Car class with its own move() implementation


class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

# Plane class with its own move() implementation


class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

# Bicycle class with its own move() implementation


class Bicycle(Vehicle):
    def move(self):
        print("Pedaling 🚲")


# Demonstrate polymorphism
vehicles = [Car(), Plane(), Bicycle()]
for v in vehicles:
    v.move()
