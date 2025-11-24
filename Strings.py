mystory = "He doesn't like to eat \"CHEESE\"" + ' Hello'
print (mystory)

print (30* "Hello" +"\nthe end")

print ("Hello" * 3)

age =42
pi =3.14
print ("My age is {} and pi is {}".format(age,pi))

name = "Julie"

age = "42"

# use .format(attribute1, attribute2) in the order of occurance of {} curly braces
sentence = "Hi my name is {} and I am {} years old".format(name,age)

print(sentence)

# method & Functions
# .upper()
op1  = "Nick".upper()
op2  = "Nick"
print (op1)
#  .lower()
print (op2.lower())
# .replace ("OLD STR","NEW STR"))
op3 = "Hi my name is Arun"
print (op3.replace ("Arun","Arya"))
# replace is case sensitive
op4 = "Hi my name is arun"
print (op4.replace ("Arun","Arya"))

# .split ()
op5 = "Hi my name is Arun Raja"
print (op5.split())


tdfw = "turn down for what"
print(tdfw.replace("what","cheese").upper())

# Index ... Characters... Slicing
print(len(tdfw))

stringsind = "hello world"[0]
print (stringsind)
stringsind = "hello world"[1]
print (stringsind)
stringsind = "hello world"[2]
print (stringsind)
stringsind = "hello world"[10]
print (stringsind)

# start position and end position
stringsind = "hello world"[0:5]
print (stringsind)

stringsind = "hello world"[6:11]
print (stringsind)

# leaving start position as blank
stringsind = "hello world"[:11]
print ("START_BLANK",stringsind)


# leaving end position as blank
stringsind = "hello world"[6:]
print ("END_BLANK",stringsind)

# no return of the data as end position is lesser than start position
stringsind = "hello world"[6:3]
print (stringsind)

# Negative -1 starts from the last character
stringsind = "hello world"[-1]
print (stringsind)

# Negative -1 starts from the last character
stringsind = "hello world"[-3]
print (stringsind)

# Positive & Negative combo starts from the last character
stringsind = "Hello World"[3:-2]
print (stringsind)

lyric = """Can't stop, addicted to the shindig
Chop top, he says I'm gonna win big
Choose not a life of imitation
Distant cousin to the reservation
Defunct, the pistol that you pay for
This punk, the feeling that you stay for
In time, I want to be your best friend
Eastside love is living on the West End
Knock out, but boy you better come to
Don't die, you know the truth is some do
Go write your message on the pavement
Burn so bright, I wonder what the wave meant
White heat is screaming in the jungle
Complete the motion if you stumble
Go ask the dust for any answers
Come back strong with 50 belly dancers"""

# Syntax of String Slicing in Python
# substring = s[start : end : step]
# Parameters:
#s: The original string.
# start (optional): Starting index (inclusive). Defaults to 0 if omitted.
# end (optional): Stopping index (exclusive). Defaults to the end of the string if omitted.
# step (optional): Interval between indices. A positive value slices from left to right, while a negative value slices from right to left. If omitted, it defaults to 1 (no skipping of characters).


s = "Python"

# Reverse the string
print(s[::-1])

s = "abcdefghi"

# Every second character
print(s[::2])

# Every third character from index 1 to 8 (exclusive)
print(s[1:8:3])

s = "abcdefghijklmno"

print(s[-4:])

print(s[:-3])

print(s[-5:-2])

print(s[-8:-1:2])

#  A docstring is a special type of multiline string used to describe a module, function, class, or method. Unlike regular comments, docstrings are stored as metadata and can be accessed using the __doc__ attribute.

def docstring():
    """This is a docstring.
    It describes what the function does.
    """
    print("geeks for geeks tutorial")

print(docstring.__doc__)  # Access the docstring
