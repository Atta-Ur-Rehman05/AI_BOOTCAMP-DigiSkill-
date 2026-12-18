# this file contain key concepts of object oriented programming in python which are follows
# class 
# object


# it simplifies code and complexity of the problem and provide team calloboration and code reusability. It is a programming paradigm that uses objects and classes to organize code and data.
# it encourages reusibility and modularity of code by allowing developers to create reusable classes and objects that can be used in different parts of the program or in different programs altogether.

# clsass is a blueprint for creating objects. It defines a set of attributes and methods that the objects created from the class will have.
# syntax of class is as follows:

# class ClassName:
#     def __init__(self, attribute1, attribute2):
#         self.attribute1 = attribute1
#         self.attribute2 = attribute2
#
#     def method1(self):
#         # implementation
#
#     def method2(self):
#         # implementation

# attributes are variables that belong to the class and methods are functions that belong to the class.
# methods are used to define the behavior of the objects created from the class.

# self in method is a reference to the current instance of the class. It is used to access the attributes and methods of the class.
class Car:
    def __init__(self, make, model, year):   # constructor method __init__() is a special method that is called when an object is created from the class. It is used to initialize the attributes of the class.
        self.make = make
        self.model = model             # attributes of the class are defined in the constructor method __init__() and they are initialized with the values passed as arguments when the object is created.
        self.year = year

    def start(self):                    # methods of the class are defined outside the constructor method and they are called on the objects created from the class.
        print("Car is starting...")

    def stop(self):
        print("Car is stopping...")


# object is an instance of a class. It is created from the class and it has the attributes and methods defined in the class.
# its is created by calling the class name and passing the values for the attributes defined in the constructor method __init__().

# main function

if __name__ == "__main__":

    my_car = Car("Toyota", "Camry", 2020)  # creating an object of the class Car
    print(my_car.make)  # accessing the attribute make of the object my_car
    print(my_car.model)  # accessing the attribute model of the object my_car
    print(my_car.year)  # accessing the attribute year of the object my_car

    my_car.start()  # calling the method start() of the object my_car
    my_car.stop()  # calling the method stop() of the object my_car




    # accessing object attributes and methods using dot notation



    # getter and setters
    

    # getter : it is a method that is used to access the value of an attribute of an object.
    #  It is defined using the @property decorator and it returns the value of the attribute.

    # setter : it is a method that is used to set the value of an attribute of an object.
    #  It is defined using the @attribute_name.setter decorator and it takes the value to be set as an argument.        
# example with code 

class Person:
    def __init__(self, name, age):
        self._name = name  # private attribute
        self._age = age    # private attribute

    @property
    def name(self):  # getter method for name
        return self._name

    @name.setter
    def name(self, value):  # setter method for name
        if isinstance(value, str) and value.strip():
            self._name = value
        else:
            raise ValueError("Name must be a non-empty string.")

    @property
    def age(self):  # getter method for age
        return self._age

    @age.setter
    def age(self, value):  # setter method for age
        if isinstance(value, int) and value >= 0:
            self._age = value
        else:
            raise ValueError("Age must be a non-negative integer.") 

        

