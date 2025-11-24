##############################################################################

# Complex Numbers: It is represented by a complex class. It is specified as (real part) + (imaginary part)j.
# For example - 2+3j


##############################################################################
# Lists in Python can be created by just placing sequence inside the square brackets[].
# They are an ordered and mutable collection of items. It is very flexible as items in a list do not need to be of the same type.
# LIST []

# Empty list
a = []

# list with int values
a = [1, 2, 3]
print(a)

##############################################################################

# list with mixed values int and String
b = ["Geeks", "For", "Geeks", 4, 5]
print(b)

##############################################################################

# Tuples CANNOT BE MODIFIED after it is created.

# initiate empty tuple
tup1 = ()
tup2 = ('Geeks', 'For')
print("\nTuple with the use of String: ", tup2)

##############################################################################

# Set Data Type
"""
Set is an unordered collection of data types that is iterable, mutable, and has no duplicate elements. 
The order of elements in a set is undefined though it may consist of various elements.
"""

# initializing empty set
s1 = set()

s1 = set("GeeksForGeeks")  # only one string is split into alphabet
print("Set with the use of String: ", s1)

s2 = set(["Geeks", "For", "Geeks"])
print("Set with the use of List: ", s2)

##############################################################################

# Dictionary Data Type
"""
A dictionary in Python is a collection of data values, used to store data values like a map, unlike other Python Data Types,
a Dictionary holds a key: value pair. Key-value is provided in dictionary to make it more optimized. 
Each key-value pair in a Dictionary is separated by a colon : , whereas each key is separated by a ‘comma’.

Values in a dictionary can be of any datatype and can be duplicated, whereas keys can’t be repeated and must be immutable.
The dictionary can also be created by the built-in function dict().
"""
# - Accessing Key-value in Dictionary

d = {1: 'Geeks', 'name': 'For', 3: 'Geeks'}

# Accessing an element using key
print(d['name'])

# Accessing a element using get
print(d.get(3))

##############################################################################
"""
age = input("What is your age ?: ")
print (type(age))

age = float(input())
print (type(age))

#######################################

print(type (None))

def searchstring(search): # to return that the function did not return anything
    return None

print(searchstring (""))

"""
