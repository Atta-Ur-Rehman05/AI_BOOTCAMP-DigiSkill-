# this file contains the code for exception handling in python

# exception handling is a mechanism in python to handle runtime errors and prevent
#  the program from crashing. It allows us to catch and handle exceptions gracefully,
#  providing an opportunity to recover from errors or display meaningful error messages.

# following are the different types of exceptions in python:
# division by zero error, 
# file not found error, 
# value error,
#  type error, 
# index error,
#  key error,
#  attribute error,
#  import error, etc.

# here is the genral syntax of exception handling in python
"""
    try:
        # code that might raise an exception
        pass
    except ExceptionType:
        # code to handle the exception
        pass
    finally:
        # code that always executes
        pass
        
        """


# zero division error

print(num1 / num2)  # this will raise a ZeroDivisionError

try:
    num1 = 10
    num2 = 0
    result = num1 / num2
except ZeroDivisionError:   
    print("Error: Division by zero is not allowed.")



if __name__ == "__main__":
    try:
        num1 = 10
        num2 = 0
        result = num1 / num2
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")

    else:
        print("Result:", result)

    finally:
        print("Execution completed.")


    