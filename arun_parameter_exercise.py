'''
def firstletter(s):
    print (s[0:1])
firstletter ("Varalaru")


def firstletter(x):
    print(x[0])
firstletter("Kokarako")

########################### PARAMETERS & SEQUENCE
def matlib(name, verb, noun):
    print (name + " was " + verb + " with " + noun)

matlib("Arya","Running","Cheese")
matlib(  noun= "Cheese1",name = "Arya",verb = "Running")

########################### DEFAULT PARAMETERS VALUES
def matlib(name = "Sean", verb = "Dancing", noun= "Arya"):
    print (name + " was " + verb + " with " + noun)

matlib()

def matlib(name = "Sean", verb = "Dancing", noun= "Arya"):
    print (name + " was " + verb + " with " + noun)

matlib(name= "Ananya")

matlib( "Kuriyako")

def matlib(name ,verb , noun,*thelastones):
    print (name + " was " + verb + " with " + noun)
    print (thelastones)

matlib("Arya","Running","Cheese",5,6,7,8,9,0,"Confusion")
'''

######### RETURN infor from function
def addtwo (num1,num2):
    total = num1+ num2
    print("precheck")
    return (total)
    print("postcheck") # does not print anything after return in the function even if it is intended

print (addtwo(5,11))
thenum = (addtwo(5,21))
print (thenum)

def printtype (s):
    if isinstance(s,int):
        type1 = 'Int'
    elif isinstance(s,str):
        type1 = 'String'
    elif isinstance(s,float):
        type1 = 'Float'
    else: type1 = "Boolean"
    return(type1)

print(printtype ('A5.5'))
