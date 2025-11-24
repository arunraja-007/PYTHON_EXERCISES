
def square (number):
    if isinstance (number,float) or isinstance(number,int):
        return (number * number)
    else:
        return None

print (square("5"))