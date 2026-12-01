#looking inside of strings
fruit='Banana' #Sets a string to a variable
#uses variable to find the index of the string that the user inputs
letter=(fruit[int(input('Enter the pos you want: '))])
print(letter) #prints the letter
#Key: variable = string[index]

print(len(fruit)) #Prints the length of the string

#looping through strings
index=0
while index <len(fruit): #as long as index < the length the loop will run
    x=fruit[index] #sets the letter at the index to x
    print(index, x) #prints the index location and its respective letter
    index = index + 1 #increases the index by 1 each loop

#For loops are great!
for letter in 'Banana': #looks at each char in the string
    print(letter)

#slicing strings
s='Monty Python'
print(s[0:4]) #prints char 0 up to not including 4: Mont
print(s[6:7]) #prints char 6 up to not including 7: P
print(s[6:20]) #This will not cause and error by going past the length: Python