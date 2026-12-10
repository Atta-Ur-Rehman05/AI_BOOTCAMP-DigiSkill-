# it contain the constructor method in python which is follows

# constructor method is a special method that is called when an object is created from the class. It is used to initialize the attributes of the class.
#  It is defined by __init__() method
#  and it is called automatically when an object is created from the class.


class dog:
    def __init__(self, name, age):  # constructor method __init__() is a special method that is called when an object is created from the class. 
        #It is used to initialize the attributes of the class.
        self.name = name
        self.age = age

    def bark(self):
        print("Woof!")


if __name__ == "__main__":
    my_dog = dog("Buddy", 3)  # creating an object of the class dog
    print(my_dog.name)  # accessing the attribute name of the object my_dog
    print(my_dog.age)  # accessing the attribute age of the object my_dog

    my_dog.bark()  # calling the method bark() of the object my_dog