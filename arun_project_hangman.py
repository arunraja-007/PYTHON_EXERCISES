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

def askforletter():
    letterguess = input("Please guess a letter: ").lower()
    correct= False
    for x in range( len( word)) :
        if letterguess == word[x]:
            guess[x] = letterguess
            correct = True

    if correct:
        print ("You got one ! 🤓 ")
        time.sleep(1)
    else:
        print("Oh no! That wasn't there 🤨 ")
        incorrectletters.append(letterguess)
        global lives
        lives -=1
        time.sleep(1)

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

    #print("Thanks for trying... you have no lives remaining")

if lives <= 0:
    print ("\nYou Lost 😞, The word was " + stringword)
else:
    print ("\nCongratulations!!! You Won 😁 with " + str(lives) + " lives left!!!\nThe word was " + '"'+stringword+'" ...🤓 ')


# You already guessed this one
# pick random word from the list