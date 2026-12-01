#concatentating lists
a=[1,2,3]
b=[4,5,6]
c=a+b #adds the 2 lists
print(c)

#sliding lists
c=c[2:4] #changes c to be at index 2:4, (3,4)
print(c)

#building a list from scratch
stuff=list() #creates an empty list
stuff.append('Book') #adds the string book into the next index
stuff.append('Cookie') #adds the string book into the next index
print(stuff) #prints out the new list with book and cookie strings

#is something in a list?
some=[1,9,21,10,16]
9 in some
    #true
15 in some
    #false

#Lists are in order
friends=['Joseph', 'Glenn', 'Sally']
friends.sort()  #sorts the list of friends !!This acutally changes it
print(friends)
print(friends[1]) #the new pos 1 after the list is sortes

#built in functions
nums=[3,41,12,9,74,15]
print(len(nums))  #6 numbers
print(max(nums))  #74 is the max num
print(min(nums))  #3 is the min num
print(sum(nums))  #Sums the list
print(sum(nums)/len(nums))  #gives you the sum/len of the list giving AVG

#1)
numlist=list() #sets a list up (empty)
while True: #while this is true
    inp=input('Enter a number / done to exit: ') #input for a number or done
    if inp =='done': break #if done is entered, it breaks out of the loop
    value=float(inp) #convert user input to a string
    numlist.append(value) #adds each number as a float to the list
average=sum(numlist)/len(numlist) #average calculator using lists
print('The Average is:', average)

