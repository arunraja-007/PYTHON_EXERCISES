#########################################
#########       Hangman        ##########
#########################################

import time

lives = 5
stringword = "Sugar"
word = list (stringword.lower())
winner = False
guess = ["_"]* len(word)
incorrectletters = []
correctletters = []

# PRINT OUT THE CURRENT SCORE BOARD"

def printscore():
    print ("\nRemaining Lives: " + str(lives))
    print ("Incorrect Letter: ",end="")
#  for letter in incorrectletters:
#       print (letter,end = ",")
#   print("")

    for x in range(len(incorrectletters)):
        if x == (len(incorrectletters)-1):
            print(incorrectletters[x], end ="")
        else :
            print(incorrectletters [x], end=",")
    print("")

    for x in range(len(guess)):
        if x == (len(guess)-1):
            print(guess[x], end ="")
        else :
            print(guess [x], end=",")
    print("")

# ASK THE USER FOR A LETTER INPUT
def askforletter():
    letterguess = input("Please guess a letter: ").lower()
    correct= False
    pre_guess = False

    for x in range(len(incorrectletters)) :
        if letterguess == incorrectletters[x]:
            pre_guess = True

    for x in range(len(correctletters)):
        if letterguess == correctletters[x]:
            pre_guess = True

    for x in range( len( word)) :
        if letterguess == word[x] and correct== False:
            guess[x] = letterguess
            correct = True

    for x in range( len( word)) :
        if letterguess == word[x]:
            guess[x] = letterguess
            correct = True

#    if correct:
    if correct == True and pre_guess == False:
        correctletters.append(letterguess)
        print ("You got one ! 🤓 ")
        time.sleep(1)
    else:
        if pre_guess == False :
            print("Oh no! That wasn't there 🤨 ")
            incorrectletters.append(letterguess)
            global lives
            lives -=1
            time.sleep(1)

    if pre_guess == True:
        print ("You have already guessed this letter, Please try a new one 🙄")
    else:
        print ("")

# CHECK IF THEY WON
def checkwinner():
    if "_" not in guess:
        global winner
        winner = True


while lives != 0 and winner == False:
    # Print out the current score board"
    printscore ()

    # Ask the user for a letter
    askforletter()

    # check if they won
    checkwinner()

if lives <= 0:
    #print("Thanks for trying... you have no lives remaining")
    print ("\nYou Lost 😞, The word was " + stringword)
else:
    print ("\nCongratulations!!! You Won 😁 with " + str(lives) + " lives left!!!\nThe word was " + '"'+stringword+'" ...🤓 ')


# You already guessed this one
# pick random word from the list