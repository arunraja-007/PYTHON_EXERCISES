try:
    age = int(input ("What is you age?: "))
    print ("Your age is - {} years !!!".format(age) )
    # print ("Your age is "+ age +" years!")
except Exception:
    print ("Please enter a valid number")


################### TRY & EXCEPT #######################################

studentname = input ("Student's Name: ")
try:
    score = int(input("Student's Score: "))
    pointspossible = int(input("Maximum Score Possible: "))
    percent = round(int(score)/(int(pointspossible)),2) * 100

    if 100 >= percent >= 90:
        grade = "A"
    elif 89 >= percent >= 80:
        grade = "B"
    elif 79 >= percent >= 70:
        grade = "C"
    elif 69 >= percent >= 60:
        grade = "D"
    elif 59 >= percent >= 0:
        grade = "E"
    else:
        grade = "ERROR"

    print("Percentage is {}".format(percent))
    print("{} - {} ".format(studentname, grade))

except Exception:
    print("Please provide a valid number")


