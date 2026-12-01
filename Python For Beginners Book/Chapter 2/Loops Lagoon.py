#For loops
fruits=['Apple','banana','cherry']
for fruit in fruits: #goes through each list string
    print(fruit) #prints out each string 'Apple', 'banana' etc.

message='Hello'
for char in message: #goes through each char in the string
    print(char) #prints out each char 'h' 'e' 'l' 'l' 'o'

#while loops
count=0
while count < 5:
    print('Count:', count)
    count+=1

#page 39
#user input validation
user_input=-1
while user_input<=0:
    user_input=int(input("Enter a number: "))
    if user_input<=0:
        print("That's not a positive number! Try again.")

#page 40