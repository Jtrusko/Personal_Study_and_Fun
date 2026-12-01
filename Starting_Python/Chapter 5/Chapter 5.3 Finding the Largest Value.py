#Finding the largest value
#making smart loops
numbers=[3, 41, 12, 9, 74, 15] #sets an array of numbers
big=(numbers[0]) #sets the big nunber to the first number in the array
for num in numbers: #begins the for loop to run through each array value
    if num>big: #if array value is larger than the biggest then..
        big=num #set biggest number as the number in the array
print('The largest number in the array is: ', big)