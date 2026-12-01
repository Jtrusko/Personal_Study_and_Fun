import re
hand=open('regex_sum_2201949.txt')
total_sum=0

for line in hand:
    line=line.rstrip() #strips ant whitespaces
    num_strs=re.findall('[0-9]+', line) #finds all numbers in the line 0-9 repeating (Greedy) separated by spaces
    for nums in num_strs: #in the newly created list go through each string
        try: #for each string in the list
            num=int(nums) #convert the string to an integer
            total_sum+=num #add the int to the total
        except: #if the string cannot convert to an int.
            print('There was an error converting',nums,'to and int.')
print(total_sum)

