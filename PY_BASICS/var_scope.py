# it contains the variable scope in python
# local scope: variable defined inside a function and it can only be accessed inside that function.
# global scope: variable defined outside a function and it can be accessed inside and outside the function.

# local scope
def my_function():
    x = 10  # local variable
    print(x)  # prints 10
    # print(y)  # this would cause an error because y is not defined in this scope

# global scope
y = 20  # global variable
def my_function_with_global():
    print(y)  # prints 20

if __name__ == "__main__":
    my_function()
    my_function_with_global()   