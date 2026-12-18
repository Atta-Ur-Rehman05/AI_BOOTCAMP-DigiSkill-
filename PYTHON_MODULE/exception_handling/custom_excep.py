# we can create custom exceptions by creating a new class that inherits from the built-in Exception class. This allows us to define our own error messages and behavior for specific situations in our code.

class invalidageError(Exception):  # creating a custom exception class
   pass 




age = input("Enter your age: ")
print("Age entered:", age)

if int(age) < 0:
    raise invalidageError("Age cannot be negative.")  # raising the custom exception

if __name__ == "__main__":
    try:
        age = input("Enter your age: ")
        print("Age entered:", age)

    
    except invalidageError as e:
        print("Error:", e)

    else:
        print("Age is valid.")
        
    finally:
        print("Execution completed.")