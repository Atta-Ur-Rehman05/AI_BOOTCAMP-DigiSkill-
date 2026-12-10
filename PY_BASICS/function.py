# this file contain definition of function in python which are follows

# function is defined by def keyword and it is used to perform a specific task.
def my_function():
    print("Hello from a function")


# function with parameters
def my_function_with_parameters(name):
    print("Hello " + name)


# fuction with return value
def my_function_with_return_value(x, y):
    return x + y

def square(num):
    return num * num







# main function
if __name__ == "__main__":
    my_function()
    my_function_with_parameters("Alice")
    result = my_function_with_return_value(5, 10)
    print(result)  # prints 15

    square_result = square(5)
    print(square_result)  # prints 25