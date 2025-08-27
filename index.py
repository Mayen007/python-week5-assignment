
# Assignment 1: Design your own class
# Superhero base class
class Superhero:
    def __init__(self, name, power, city):
        # Initialize superhero attributes
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        # Print superhero introduction
        print(
            f"Hello, I am {self.name} from {self.city}. My superpower is {self.power}.")
        print(
            f"I fight for justice and protect the innocent using my {self.power} superpower!")
        

# FlyingSuperhero inherits from Superhero

class FlyingSuperhero(Superhero):
    def __init__(self, name, power, city, flight_speed):
        super().__init__(name, power, city)  # Call parent constructor
        self.flight_speed = flight_speed  # Extra attribute for flying ability

    def introduce(self):
        super().introduce()  # Call parent method
        print(f"I can fly at {self.flight_speed} km/h!")


# Create and introduce a regular superhero
hero1 = Superhero("Captain Python", "Web Development", "Metropolis")
hero1.introduce()

# Create and introduce a flying superhero
hero2 = FlyingSuperhero("Sky Swift", "Flight", "Cloud City", 800)
hero2.introduce()
