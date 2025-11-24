# Dictionaries - Key value Pair
# Uses {}
# Has Key followed by value pair after : and the entries are separated by commas
# Keys has to be unique  -- but when duplicates exists it take the last updated value
# Keys can be of different type
# There is NO ORDER to dictionaries

dogs = {"Fido":8,"Sean":8, "Jane" : 8,"Fido":19, 8: "Hello"}

print (dogs)
print (dogs[8])
print (dogs["Fido"])

words = ["PoGo","Spange","Lie-Fi"]
definitions = ["Slang for Pokemon Go","To collect spare change, either from couches, passerbys on the street or any numerous other ways and means","When your phone or tablet indicates that you are connected to a wireless network, however you are still unable to load webpages or use any internet services with your device"]
cooldictionary = {words[0]:definitions[0], words[1]:definitions[1],words[2]:definitions[2]}

print (cooldictionary)

# Dictionaries - Add, Update, delete , loop

##### ADD  #####
dogs ["Hailey"]= 12
print (dogs)

##### UPDATE  #####

dogs ["Sean"]= 15
print (dogs)

##### DELETE  #####
del(dogs ["Fido"])
print (dogs)

del(dogs [8])
print (dogs)

##### LOOP  #####

print (dogs.keys())
print (type(dogs.keys()))
print (type(dogs.values()))
print (type(dogs.items()))

for name in dogs.keys():
    print (name)

for name in dogs.values():
    print (name)

for name in dogs.items():  # item print as tuple with both key and value
    print (name)

names= list (dogs.keys())
print (type(names ))

names = dogs.keys()
listnames = list(dogs.keys()) ### copy of the list is created

print (names )
print (listnames)

del (dogs["Jane"])

print (names )
print (listnames )