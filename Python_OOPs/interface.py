from abc import ABC, abstractmethod

# Interface
class Flyable(ABC):
    @abstractmethod
    def fly(self):   # declaration only, no body
        pass

    @abstractmethod
    def speed(self):  # another declaration
        pass


# Class 1 implementing Flyable
class Bird(Flyable):
    def fly(self):
        print("Bird is flying with wings 🐦")

    def speed(self):
        print("Bird speed: 20 km/h")


# Class 2 implementing Flyable
class Airplane(Flyable):
    def fly(self):
        print("Airplane is flying with engines ✈️")

    def speed(self):
        print("Airplane speed: 900 km/h")


# Test objects
b = Bird()
b.fly()
b.speed()

a = Airplane()
a.fly()
a.speed()
