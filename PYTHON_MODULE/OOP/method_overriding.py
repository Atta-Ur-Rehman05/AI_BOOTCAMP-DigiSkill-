# method overriding:
# ITS a feature of OOP that allows a subclass to provide a specific implementation of a method that is already defined in its superclass.

class ParentClass:
    def display(self):
        print("This is the parent class method.")

class ChildClass(ParentClass):
    def display(self):
        print("This is the child class method.")

if __name__ == "__main__":
    parent = ParentClass()
    child = ChildClass()

    parent.display()  # Output: This is the parent class method.
    child.display()   # Output: This is the child class method.

