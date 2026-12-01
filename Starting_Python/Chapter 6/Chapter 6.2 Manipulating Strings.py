#using in as a logical operator
fruit ='banana'
'n' in fruit
#true
'm' in fruit
#false
'nan' in fruit
#true
if 'a' in fruit: #looks for a string in fruit
    print('There is an "a" in fruit.') #Since this is true the print function runs

#String comparison
#Upper Case letters < Lower Case letters

#String Library
greet = 'Hello Bob'
zap = greet.lower() #run a function lower that is part of the function
#Makes a copy of the function and return it all in lower case
print(zap)
print('Hi There'.lower()) #other function to how to print everything in lower case

stuff=('Hello World')
print(type(stuff)) #retuns the variable type: class str
print(dir(stuff)) #this returns all the methods in the class str
#These all all the things you can do to the class str
#str.find(sub[, start[, end]])    and many more!

#str.find
fruit='banana'
pos=fruit.find('na') #uses the str.find and looks for the string 'na'
print(pos) #returns the Start of the char position so char @ 2

#str.replace
greet='Hello Bob'
nstr=greet.replace('Bob', 'Nicole') #finds str or char and replaces
print(nstr) #prints out new str greet after the replace
nstr=greet.replace('o', 'x')
print(nstr)

#stripping whitespace
greet1 = '   Hello Bob      '
greet1.lstrip() #strips white space from the L
greet1.rstrip() #strips white space from the R
greet1.strip() #stips white space from the L and R
print(greet)

#starts with function
line = 'Please have a nice day.'
line.startswith('Please') #True
line.startswith('p') #False // Lower case p not a upper case P

#exercise
data='From stephen.marquard@uct.ac.za Sat Jan   5 09:14:16 2008'
atpos=data.find('@') #find the @ sign
print(atpos) #prints the index of the @ sign
sppos=data.find(' ', atpos) #Starts at the @ sign (2nd parameter) and looks for the next space
print(sppos)
host=data[atpos+1:sppos] #finds the char after the @ sign to the
print(host)
space=data.find(' ')
print(space)