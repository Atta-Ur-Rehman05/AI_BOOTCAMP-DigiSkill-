# lambda functions in python

# lambda functions are anonymous functions which are defined using the lambda keyword.
# its used to create small, one-time, and inline functions without a name.
# write in single line of code and it can take any number of arguments but can only have one expression.
# its used with higher-order functions like map(), filter(), and reduce().
# syntax: lambda arguments: expression


square = lambda x: x * x
print(square(5))  # prints 25

# add two numbers using lambda function
add = lambda x, y: x + y







# main function
if __name__ == "__main__":
    print(add(5, 10))  # prints 15
    print(square(7))  # prints 49