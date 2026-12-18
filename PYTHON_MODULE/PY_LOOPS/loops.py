# types of loop in python
# 1. for loop
# 2. while loop
# 3. do-while loop

# for loop
for i in range(10):   # it print from 0 to 9
    print(i)  

# differente ways of writing for loop
# print even number from 1 to 10
for i in range(1, 10, 2):  # it print from 1 to 9 with step of 2
    print(i)

# print odd number from 1 to 10
for i in range(2, 10, 2):  # it print from 2 to 9 with step of 2
    print(i)    
       





# while loop
i = 1
while i < 10:
    print(i)           # it print from 0 to 9
    i += 1

# different ways of writing while loop
# print even number from 1 to 10
i = 2
while i < 10:
    print(i)
    i += 2

# print odd number from 1 to 10
i = 1
while i < 10:
    print(i)
    i += 2


# do-while loop in python
i = 0
while True:
    print(i)          # it print from 0 to 9
    i += 1
    if i == 10:
        break 


# print factorial of a number
n = 5
factorial = 1
for i in range(1, n+1):
    factorial *= i
print(factorial)   # output: 120   



# nested loop
# print the table of a number

n = 5
for i in range(1, 11):
    for j in range(1, 11):
        print(n, "x", j, "=", n*j)
    print()  # print a new line after each table


# nested loop is used to print the pattern
# its used in matrix multiplication and in many other applications.


# looping over data structures

# looping over list
my_list = [1, 2, 3, 4, 5]
for i in my_list:
    print(i)  # prints each element of the list

# looping over string
str = "hello"
for i in str:
    print(i)  # prints each character of the string

# looping over string counting the number of vowels in a string
string = "hello world"
vowels = "aeiou"
for i in string:
    if i in vowels:
        print(i)  # prints each vowel in the string



# lpooping over dictionary

dict = {"name": "John", "age": 30, "city": "New York"}
for key, value in dict.items():
    print(key, value)  # prints each key-value pair of the dictionary

# used in accesing structured data like json, xml, csv and many other data formats.
# example of json data

data = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

for key, value in data.items():
    print(key, value)  # prints each key-value pair of the json data


