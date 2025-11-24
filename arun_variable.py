pi =3.14
radius =10

areanew = pi*radius **2
print ( areanew)

myluckynumber = 19.49

print(round (myluckynumber,-1))

name = "Arun:-)"

print (name)

"""
Rules for Naming Variables
To use variables effectively, we must follow Python’s naming rules:

Variable names can only contain letters, digits and underscores (_).
A variable name cannot start with a digit.
Variable names are case-sensitive (myVar and myvar are different).
Avoid using Python keywords (e.g., if, else, for) as variable names."""

#Assigning the Same Value
a = b = c = 100
print(a, b, c)

# SHARED REFERENCE
# Python encounters the first statement, it creates an object for the value 5 and makes x reference it. The second statement creates y and references the same object as x, not x itself. This is called a Shared Reference, where multiple variables reference the same object.
#  x--> 5 <-- y

# Now, if we write    x = 'Geeks'
# Python creates a new object for the value "Geeks" and makes x reference this new object.
''' 
If we now assign a new value to y:
y = "Computer"  
The original object 5 no longer has any references and becomes eligible for GARBAGE COLLECTION.
'''

# Assigning Different Values
x, y, z = 1, 2.5, "Python"
print(x, y, z)

# Basic Casting Functions
#int() - Converts compatible values to an integer.
#float() - Transforms values into floating-point numbers.
# str() - Converts any data type into a string.

# Getting the Type of Variable type() function

# Define variables with different data types
n = 42
f = 3.14
s = "Hello, World!"
li = [1, 2, 3]
d = {'key': 'value'}
bool = True

# Get and print the type of each variable
print(type(n))
print(type(f))
print(type(s))
print(type(li))
print(type(d))
print(type(bool))

# Using multiple assignments, we can SWAP THE VALUES OF TWO VARIABLES WITHOUT NEEDING A TEMPORARY VARIABLE.

a, b = 5, 10
a, b = b, a
print(a, b)


# Assigning value to variable
x = 10
print(x)

# Removing the variable using del
del x