## FILES CREATING, READING and WRITING
###########################################

## CREATING READING WRITING we use OPEN

file = open ("fun.txt","w") # "w" is access mode for writing will update if the file exits

#file = open ("funny.txt","w")

file.write("Hello my name is Arun. \nThis is my new file to Test writing data into file using python!")

file = open ("fun.txt","r") # read
print (file.read())

"""
Files - Reading and Writing
I created a file for you called motto.txt. Read the file into exercise.py and print what was read in.
"""
file = open ("motto.txt","r") # read
print (file.read())

