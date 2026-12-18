# this file contains raising exceptions in python

# it means that we can raise an exception in python using the 'raise' keyword.
# it mean we genetate an exception intentionally in our code when a certain condition is met.

# negative age is not allowed, so we can raise a ValueError exception if the age is negative.

age = input("Enter your age: ")
print("Age entered:", age)

if int(age) < 0:
    raise ValueError("Age cannot be negative.")  # raising a ValueError exception