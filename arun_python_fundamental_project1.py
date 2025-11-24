pointspossible = 100
score = 74
studentname = "Nick"

'''
A - 100 -90%
B - 89 - 80%
C - 79 - 70%
D - 69 - 60%
F - 59 - 0%
'''

# Print the student name and what grade they got
studentname = "Nick"
score = 20

if 100 >= score >= 90 :
    print (studentname,"- got grade A")

elif 89 >= score >= 80 :
    print (studentname,"- got grade B")

elif 79 >= score >= 70 :
    print (studentname,"- got grade C")

elif 69 >= score >= 60 :
    print (studentname,"- got grade D")

else:
    print (studentname,"- got grade F")

#################################################################
score = 1450
pointspossible = 150
studentname = "Arun"
percent = round(score/pointspossible,2) * 100


if  100 >= percent >= 90 :
    grade = "A"
elif 89 >= percent >= 80 :
    grade = "B"
elif 79 >= percent >= 70:
    grade = "C"
elif 69 >= percent >= 60:
    grade = "D"
elif 59 >= percent >= 0:
    grade = "E"
else:
    grade = "ERROR"

print ("Percentage is {}".format(percent))
print("{} - {} ".format(studentname,grade))

#################################################
studentname = input ("Student's Name: ")
score = int(input("Student's Score: "))
pointspossible = int(input("Maximum Score Possible: "))
percent = round(int(score)/(int(pointspossible)),2) * 100


if  100 >= percent >= 90 :
    grade = "A"
elif 89 >= percent >= 80 :
    grade = "B"
elif 79 >= percent >= 70:
    grade = "C"
elif 69 >= percent >= 60:
    grade = "D"
elif 59 >= percent >= 0:
    grade = "E"
else:
    grade = "ERROR"

print ("Percentage is {}".format(percent))
print("{} - {} ".format(studentname,grade))


movie = input ("What is your favourite movie? : ")

print ("Your favourite movie is - {}".format(movie))

birthyear = int(input("What year were you born?: "))
print (studentname + " Your Year of Birth is - {}!!!".format(birthyear))