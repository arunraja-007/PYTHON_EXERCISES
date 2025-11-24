####################################################################
# If, Else, and Elif
####################################################################
sunny = False

if sunny:
    print ("Sunny")
    print ("Sunny")
    print ("Sunny")
else:
    print("Not Sunny")

####################################################################
# Conditional

a=-2
if a >=4:
    print ("Bigger than or equal to 4")
elif a <= 3 and a>0:
    print("Less than or equal to 3")
elif a == 0:
    print("Equal to 0")
elif a != -1:
    print("Not Equal to -1")
elif a>0:
    print("Bigger than 0 but less than 4")
else:
    print("Less than 0")

####################################################################
# Between a range
a= 7.6
if 7 >= a >= 5:
    print ("Between 5 and 7")

a= 6
if 7 >= a >= 5:
    print ("Between 5 and 7")

####################################################################
year = 1830 # When you check your solution, don't change this number

if 2000>= year >= 2100:
    print("Welcome to the 21st century!" )
else:
    print ("You are before or after the 21st century")