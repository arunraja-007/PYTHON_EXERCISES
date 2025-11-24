print ("Hello World")

"""
Operators: Special symbols like -, + , * , /, etc.
Operands: Value on which the operator is applied.
"""

# 1 - Arithmetic Operators  -- to perform basic mathematical operations like addition, subtraction, multiplication and division.

# Variables
a = 15
b = 4

# Addition
print("Addition:", a + b)

# Subtraction
print("Subtraction:", a - b)

# Multiplication
print("Multiplication:", a * b)

# Division
print("Division:", a / b)

# Floor Division
print("Floor Division:", a // b)

# Modulus
print("Modulus:", a % b)

# Exponentiation
print("Exponentiation:", a ** b)

# 2 - Comparison (or Relational) Operators - compares values. It either returns True or False according to the condition.
a = 13
b = 33

print(a > b)
print(a < b)
print(a == b)
print(a != b)
print(a >= b)
print(a <= b)

# 3 - Logical Operators
"""perform Logical AND, Logical OR and Logical NOT operations. It is used to combine conditional statements.
The precedence of Logical Operators in Python is as follows:

Logical not
logical and
logical or   

"""

a = True
b = False

print(a and b)
print(a or b)
print(not a)

a=6

if a%2 == 0:
        print ("Even")
if 7>= a >= 5:
    print("Between 5 and 7")


a=6

if 7>= a >= 5 and a%2 == 0:
    print("Between 5 and 7 and Even")

a=7

if 7>= a >= 5 or a%2 == 0:
    print("Between 5 and 7 or Even")

# a = None
if 7>= a >= 5 or a%2 == 0:
    print("Between 5 and 7 or Even")

a = 0
if 7>= a >= 5 or a%2 == 0:
    print("Between 5 and 7 or Even")

age = 14
height = 65

if age >= 18 or height >= 60:
    print("Hop on the coaster!")

else:
    print("You can't ride!")

#4 - Bitwise Operators -
"""
act on bits and perform bit-by-bit operations. These are used to operate on binary numbers.

Bitwise Operators in Python are as follows:

Bitwise NOT
Bitwise Shift
Bitwise AND
Bitwise XOR
Bitwise OR
"""
a = 10
b = 4

print(a & b)  # AND                     Sets each bit to 1 if both bits are 1
print(a | b)  # OR                      Sets each bit to 1 if one of two bits is 1
print(~a)     # NOT                     Inverts all the bits
print(a ^ b)  # XOR                     Sets each bit to 1 if only one of two bits is 1
print(a >> 2) # Signed right shift	    Shift right by pushing copies of the leftmost bit in from the left, and let the rightmost bits fall off
print(a << 2) # Zero fill left shift	Shift left by pushing zeros in from the right and let the leftmost bits fall off


# 5 - Assignment Operators - to assign values to the variables. This operator is used to assign the value of the right side of the expression to the left side operand.
print("Assignment Operators")
a = 10
b = a
print(b)
b += a
print(b)
b -= a
print(b)
b *= a
print(b)
b <<= a
print(b)


# 6 - Identity Operators -
"""In Python, is and is not are the identity operators both are used to check if two values are located on the same part of the memory. 
Two variables that are equal do not imply that they are identical. 

is          True if the operands are identical 
is not      True if the operands are not identical 

"""
a = 10
b = 20
c = a

print(a is not b)
print(a is c)

# 7 - Membership Operators
"""
in and not in are the membership operators that are used to test whether a value or variable is in a sequence.

in            True if value is found in the sequence
not in        True if value is not found in the sequence

"""

x = 24
y = 20
list = [10, 20, 30, 40, 50]

if (x not in list):
    print("x is NOT present in given list")
else:
    print("x is present in given list")

if (y in list):
    print("y is present in given list")
else:
    print("y is NOT present in given list")

# 8 - Ternary Operator  - also known as conditional expressions are operators
#     that evaluate something based on a condition being true or false
#     [on_true] if [expression] else [on_false]

a, b = 10, 20
min = a if a < b else b

print(min)

# Operators Precedence -
"""
If operators have same precedence, associativity decides whether they are evaluated left-to-right or right-to-left.
https://www.geeksforgeeks.org/python/precedence-and-associativity-of-operators-in-python/
"""


""" Operator Associativity
If an expression contains two or more operators with the same precedence then Operator Associativity is used to determine. It can either be Left to Right or from Right to Left.
"""

