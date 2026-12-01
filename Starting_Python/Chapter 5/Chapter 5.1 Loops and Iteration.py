#Repeated steps in a loop
n=5
while n>0: #condition while N less than 5
    print(n) #prints the value of n
    n=n-1 #subtracts the value of n by 1 each time the loop runs
print('Blastoff!') #final print when the condition is no longer met

#Be careful of infinite loops!!!
#n=1
#while n>0
    #print(n)
    #n=n+1
#THIS WILL RUN FOREVER! Dangerous!!

# also be careful of non running loops
#n=1
#while n<1
    #print(n)
    #n=n-1
#print('Done')
#this one will skip to done as the condition was never met!

#breaking out of a loop
while True:
    line = input('> ') #sets the str line to something
    if line == 'done': #checks if str line is 'done
        break #if met then it will break out of the loop
    print(line) #if not met, then it will print the line string
print('You broke out of the loop by entering "done"')

#Continue statement
#ends the current iteration and jumps to the top of the loop
while True: #set the condition for the while loop
    line=input('> ') #asks for input
    if line[0] == '#': #if you enter a text starting with # then it will meet condition
        continue #pops you back up to the 1st if statement
    if line == 'done':
        break
    print(line)
print('This one typing something starting with a # starts you back at the top,'
      'but does not print what you typed'
      'typing something that does not start with a # will print it out,'
      'finally typing "done" will break you out.')
