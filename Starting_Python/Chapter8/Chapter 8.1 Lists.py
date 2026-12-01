#using data structures
#algorithims: a set of rules or steps used to solve a problem
#data structures: a particual way of organizing data in a computer

#LISTS
firends= {'Joseph', 'Glenn', 'Sally'} #use of the {} curly brackets
carry_on = {'socks', 'shoes', 'glasses'} #multiple entries into the list
misc = {1, 'red', 7, 'yellow', 13, 'blue'} #lists can have different variable tpyes

for i in [5,4,3,2,1]: # for an i in the list 5,4,3,2,1
    print(i) #print the iteration of i
print('Blastoff')

friends= {'Joseph', 'Glenn', 'Sally'} #list of strings
for friend in friends:
    print('Happy new year', friend) #goes through each iteration

#lists are mutable
#!!! Strings are IMMUTABLE we cannot change the contents of a string
#we must make a new string to make in change
fruit='Banana'
x=fruit.lower() #to get the string to all lower case create a new string
print(x)

lotto=[2,14,36,72,43] #sets a list of numbers
lotto[2]=28 #change the index 2: 36 to a 28
print(lotto) #print new list

#range function
print(range(4)) # [0,1,2,3] up to but not including 4
firends= {'Joseph', 'Glenn', 'Sally'}
print(list(range(len(friends)))) # prints [0, 1, 2}