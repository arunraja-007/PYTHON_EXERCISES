##############################################
####           WORD COUNTER             ######
##############################################

import operator
import sys

# READ IN FILE

''' print(sys.argv)             # ----- verified the output '''

#file = open("funny.txt","r")   # ----- Parameterized

file = open(sys.argv[1],"r")
text = file.read()
"""print (text)                 # ----- verified the output"""

# COUNT THE WORDS

words= {}
for word in text.split():
    '''print(word)              # -----  verified the words'''
    if word.lower() in words:
        words[word.lower()] += 1
    else:
        words[word.lower()] = 1
'''print(words)                 # ----- verified the words '''
sortedwords = sorted (words.items(),key= operator.itemgetter(1),reverse=True)
'''  Sorted function in operator ???? '''
'''print(sortedwords)           # ----- verified the words '''


# WRITE THE COUNTED WORDS INTO A NEW FILE

file = open("shaker-count.txt","w")
'''file.write("Hello")          # ----- verified the words '''

file.write("Total Words - {}\nUnique Words - {}\n\n".format (len(text.split()),len(sortedwords)))

for wordinfo in sortedwords:
    file.write("{} - {}\n".format(wordinfo[0],wordinfo[1]))

file.close()                    # good practice to close file

"""

"""