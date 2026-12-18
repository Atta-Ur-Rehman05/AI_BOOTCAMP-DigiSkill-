# this file contains inheritance in python in oop

# inheritance is a mechanism in object-oriented programming that allows a class to inherit properties and behaviors from another class. The class that inherits is called the child class or subclass, 
# and the class being inherited from is called the parent class or superclass. 

# code syntax of inheritance is as follows:

class ParentClass:
    def __init__(self, attribute1, attribute2):
        self.attribute1 = attribute1
        self.attribute2 = attribute2

    def method1(self):
        # implementation of method1
        pass

    def method2(self):
        # implementation of method2
        pass


class ChildClass(ParentClass):
    # child class inherits attributes and methods from parent class
    # child class can also have its own attributes and methods

    def __init__(self, attribute1, attribute2, attribute3):
        super().__init__(attribute1, attribute2)  # calling the constructor of the parent class
        self.attribute3 = attribute3  # initializing the attribute of the child class

    def method3(self):
        # implementation of method3
        pass

    if __name__ == "__main__":
        # Example usage
        parent = ParentClass("value1", "value2")
        child = ChildClass("value1", "value2", "value3")

        parent.method1()
        child.method1()
        child.method3()