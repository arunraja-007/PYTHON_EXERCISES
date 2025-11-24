# LIST  is similar to array's in programming
# Append , Insert, Update, Delete , and Length

#####################################################
favgames = ["Mario","Tanker","Gaurdian of the Galaxy",4,5,6]

print (favgames)
print (type(favgames))
print (favgames[-1])
print (favgames[0:3])

# APPEND   #####################################################

favgames.append("Mummy")  # add list at the end
print (favgames)

# INSERT  #####################################################
favgames.insert(2,"Mortal Combat")
print (favgames)

# UPDATE
favgames[1]=("Mummy Returns")

print (favgames)


####  DELETE ################################################

del (favgames[2])
print (favgames)

del (favgames[-1])
print (favgames)

# OR DELETE USING
favgames.remove(4)
print (favgames)

# OR DELETE USING
del (favgames[len(favgames)-2])
print (favgames)

# LENGTH  #####################################################

print(len(favgames))

#####################################

shoes = ["Spizikes","Air Force 1","Curry 2","Melo 5"]
def addtofront(listname=shoes,value= "White Vans"):
    listname.insert(0,value)
    print(listname)

addtofront(shoes, "White Vans")