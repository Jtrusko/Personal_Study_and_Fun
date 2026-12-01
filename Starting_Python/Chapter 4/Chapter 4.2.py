#functions
x=5
print('Hello')

def print_lyrics(): #defines function
    print("Im a lumberjack, and Im okay.")
    print('I sleep all night and work all day.')
print('yo')
x=x+2
print(x)

#did not print the lyrics
#need to call print_lyrics
print_lyrics()


def greet(lang): #defines greet with a Parameter lang
    if lang == 'en': #must use == which is a form of a question
        print('Hello')
    elif lang == 'es':
        print('Hola')
    else:
        print('Bonjour')
greet('en') #calls the parameter 'en' into the def greet and runs

def addtwo(a, b): #defines addtwo with TWO parameters
    added = a+b #equation
    return added #Returns the value to the def addtwo
x=addtwo(3, 5) #Uses the 2 parameters to call addtwo
print(x)