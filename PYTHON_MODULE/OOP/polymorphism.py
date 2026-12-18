# polymorphism in python:
#  its a concept in object-oriented programming that allows objects of different classes to be treated as objects of a common superclass. 
# It enables a single interface to represent different types of objects,
# allowing for flexibility and extensibility in code design.


# code syntax of polymorphism is as follows:
class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Woof!"


class Cat(Animal):
    def speak(self):
        return "Meow!"





# function overriding with polymorphism:

class vehicle:
    def start(self):
        return "Vehicle is starting..."

class Car(vehicle):
    def start(self):
        return "Car is driving..."

class Motorcycle(vehicle):
    def start(self):
        return "Motorcycle is revving..."


# fuction overloading with polymorphism: with different number of arguments

class Calculator:
    def add(self, a, b = 0, c = 0):
        return a + b + c




if __name__ == "__main__":
    animals = [Dog(), Cat()]

    for animal in animals:
        print(animal.speak())  # Output: Woof! Meow!


vehicles = [Car(), Motorcycle()]

for vehicle in vehicles:
    print(vehicle.start())  # Output: Car is driving... Motorcycle is revving...


calc = Calculator()
print(calc.add(5))          # Output: 5
print(calc.add(5, 10))      # Output: 15
print(calc.add(5, 10, 15))  # Output: 30  




