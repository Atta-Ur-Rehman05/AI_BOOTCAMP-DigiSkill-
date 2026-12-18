# intro to object oriented programming

# OOP
# Object Oriented Programming is a programming paradigm that uses objects and classes to organize code and data.
# it has four main principles: 
#  encapsulation,
#  inheritance, 
# polymorphism, and
#  abstraction.


# encapsulation: it is the process of wrapping data and methods that operate on that data into a single unit called a class.

# code of encapsulation

import code


class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def start(self):
        print("Car is starting...")

    def stop(self):
        print("Car is stopping...")


# data abstraction: it is the process of hiding the implementation details and showing only the functionality to the user.
# it promotes code reusability and reduces complexity by providing a clear interface for the user to interact with the object.
# its promotes modularity and maintainability of the code by separating the implementation details from the user interface.

    
# code of abstraction


class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def start(self):
        print("Car is starting...")

    def stop(self):
        print("Car is stopping...")



# this files includes the code of encapsulation and abstraction in object oriented programming.