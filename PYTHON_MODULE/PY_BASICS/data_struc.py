# this file contain the data structures in python which are follows
# list
# tuple
# dictionary
# set


# 1. List
# list is defined by square brackets [] and it is mutable which means we can change the values of list after it is created. 
# It can contain duplicate values and it is ordered.

my_list = [1, 2, 3, 4, 5]

# accessing elements of list
print(my_list[0])  # prints 1
print(my_list[2])  # prints 3

#  methods of list
my_list.append(6)  # adds 6 to the end of the list
my_list.remove(3)  # removes 3 from the list
my_list.insert(2, 10)  # inserts 10 at index 2
my_list.pop()  # removes the last element of the list
my_list.sort()  # sorts the list in ascending order
my_list.reverse()  # reverses the list


# looing through list

for i in my_list:
    print(i)  # prints each element of the list



#  tuple
# tuple is defined by parentheses () and it is immutable which means we cannot change the values of tuple after it is created.

my_tuple = (1, 2, 3, 4, 5)

# accessing elements of tuple
print(my_tuple[0])  # prints 1

# tuple properties
immutability = True  # tuples are immutable
# its value don't change after it is created

# methods of tuple
print(my_tuple.count(3))  # prints the number of times 3 appears in the tuple
print(my_tuple.index(4))  # prints the index of 4 in the tuple


# set
# set is defined by curly braces {} and it is mutable which means we can change the values of set after it is created.

my_set = {1, 2, 3, 4, 5}

# accessing elements of set
for i in my_set:
    print(i)  # prints each element of the set

#  set methods
my_set.add(6)  # adds 6 to the set
my_set.remove(3)  # removes 3 from the set
my_set.discard(4)  # removes 4 from the set if it exists
my_set.clear()  # removes all elements from the set

# set properties
unique_elements = True  # sets contain only unique elements
# its value don't change after it is created
# its unordered which means the order of elements in a set is not guaranteed
# its operation is faster than list and tuple because it uses hash table to store the elements


# dictionary
# dictionary is defined by curly braces {} and it is mutable which means we can change the values of dictionary after it is created.

dictionary = {"name": "Atau", "age": 20, "gender": "male"}

# accessing elements of dictionary
print(dictionary["name"])  # prints "Atau"
print(dictionary["age"])   # prints 20
print(dictionary["gender"])  # prints "male"

# methods of dictionary
dictionary["city"] = "New York"  # adds a new key-value pair to the dictionary
dictionary["age"] = 21  # updates the value of the "age" key
del dictionary["gender"]  # removes the "gender" key-value pair from the dictionary
dictionary.clear()  # removes all key-value pairs from the dictionary

# looping through dictionary
for key, value in dictionary.items():
    print(key, value)


# quick comparison between list, tuple, set and dictionary
# following are the differences between list, tuple, set and dictionary in python
# list is mutable, ordered, allows duplicate values and defined by square brackets []
# tuple is immutable, ordered, allows duplicate values and defined by parentheses ()
# set is mutable, unordered, does not allow duplicate values and defined by curly braces {}

# dictionary is mutable, unordered, allows duplicate values and defined by curly braces {}