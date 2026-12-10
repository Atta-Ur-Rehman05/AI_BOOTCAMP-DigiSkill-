# python module and how to import it??

# a module is a file containing python code which can be imported and used in another python file.
# we can import a module using the import statement and use its functions, classes, and variables in our code.
# we can reuse the code in a module by importing it in another python file.
# python has a large standard library of modules which can be imported and used in our code.

# like rondom number generation, math operations, date and time operations, file operations, etc.
# os, sys, math, random, datetime, json, re, etc.

import math
from math import sqrt, pi
from math import *  # import all functions, classes, and variables from math module

from mymodule import greet  # import greet function from mymodule.py

print(sqrt(16))  # prints 4.0
print(pi)  # prints 3.141592653589793
print(greet("Alice"))  # prints "Hello, Alice!"