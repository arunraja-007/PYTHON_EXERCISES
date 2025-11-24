"""
class Car:
    def __init__(self,year,make,model):
        self.year=year
        self.make=make
        self.model=model
"""
class Dog:
    def __init__(self, name, age, furcolor):
            self.name = name
            self.age = age
            self.furcolor = furcolor

    def barkhello():
        print ("Hello World")

    def barkgoodbye(self):
        print ("Goodbye")

class Bulldog(Dog):
    def growl(self):
        print ("GRRRR")

dog1= Dog ("Titoo","12","Brown")
### dog1= Bulldog ("Titoo","12","Brown")
print (dog1.name)
dog1.barkgoodbye()
dog1.growl()

"""

# Method Exercise

class Car:
    def __init__(self,year, make, model):
        self.year  = year
        self.make  = make
        self.model = model

    def age(self):
        return 2016 - self.year

"""

"""
Inheritance
Create a class called Mustang, that inherits from Car and has an init function 
that only asks for year, and sets make = "Ford" and model = "Mustang"
"""
class Car:
    def __init__(self, year, make, model):
        self.year = year
        self.make = make
        self.model = model

    def age(self):
        return 2016 - self.year


class Mustang(Car):
    def __init__(self, year):
        self.year = year
        self.make = "Ford"
        self.model = "Mustang"

