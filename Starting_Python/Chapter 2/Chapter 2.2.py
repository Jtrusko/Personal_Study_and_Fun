# Operators
# PEMDAS LR

eee='Hello'+'there'
type(eee)
#class Str
#cannot concatenate strings and int/float
# eee= eee + 1
#error Type Error

xx=1
print(type(xx)) #Class int
yy=3.5
print(type(yy)) #Class float
zz=xx+yy
print(type(zz)) #Class Float
print(zz)
#float variable now overrides the int and changes zz to a float

print(10/2)
#5.0  Overrides the ints and prints floats
print(9/2)
#4.5  Overrides the ints and prints floats
print(99.0/100.00)
#0.99  Does not round!! wooo

sval= '123'
print(type(sval)) #Class str
#lets convert the string to an int
ival=int(sval) #passes int to sval

#If the string has no digits it will give a traceback

#user input
name=input('Who are you: ') #assigns user input to name
print('Welcome', name) #prints string + input string