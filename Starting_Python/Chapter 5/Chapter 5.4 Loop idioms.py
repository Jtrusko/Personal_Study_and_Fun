#couting in a loop
zork=0 #set zork to 0
print('Count at start:' , zork) #prints the string and the value of zork
for thing in [2,4112,3,74,15]: #for each array value in the array
    zork=zork+1 #increased the count for each array value 1,2,3 etc.
    print(zork, thing) #prints the count and the array value
print('Count at finish: ', zork)

#summing in a loop
zork=0
count=0
print('Starting number: ', zork) #prints the starting value
print('Numbers in the array:')
for thing in [2,41,12,3,74,15]: #sets array to thing values
    print(thing) #prints each value in the array
    zork = zork + thing  # adds each array value to the sum
print('The sum of the array is: ', zork)

#finding the average in a loop
count=0
sum=0
print('Starting value: ', count, sum)
for value in [2,41,12,3,74,15]:
    count=count+1 #adds a count for each iteration of the loop
    sum=sum+value #adds each array value to the sum
print('The average is: ', sum/count) #prints the average equation solution

#filtering in a loop
print('Start: ')
for value in [2,41,12,3,74,15]:
    if value >20: #sets an if condition for each value in the array
        print(value, "Is larger than 20") #prints out when condition is met
print('End')

#using a boolean
found=False
print('Start: ', found)
for value in [2,41,12,3,74,15]: #Looks at each value in the array
    if value == 3: #when a 3 is found, sets the found boolean to true
        found=True #Important! All values after the 3 is found will be True!
    print(found, value)
print('Done.', )

