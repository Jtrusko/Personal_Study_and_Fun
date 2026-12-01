#Reading the *whole* file
fhand=open('mbox-short.txt') #sets fhand to open a file
inp=fhand.read() #reads the file
print(len(inp)) #prints out the charaters in the file
print(inp[0:20]) #prints the beginning of the file

#searching through a file
fhand=open('mbox-short.txt')
for line in fhand: #uses a for loop to go through each line
    if line.startswith('From:'): #looks for any line starting with "From:"
        print(line) #we see a lot of blank lines...
        #important this is because the \n string is at the end of the line
        #this causes a new line to print as well
print('BREAK\n')

fhand=open('mbox-short.txt')
for line in fhand:
    line=line.rstrip() #This code will fix the new line problem!!
    if line.startswith('From:'):
        print(line)
print('BREAK\n')

#skipping with continue
fhand=open('mbox-short.txt')
for line in fhand:
    line = line.rstrip()
    if not line.startswith('From:'): #another way skip the line we do not want
        continue #skips the lines you do not want
    print(line)
print('BREAK\n')

#using IN to select lines
fhand=open('mbox-short.txt')
for line in fhand:
    line=line.rstrip()
    if not '@uct.ac.za' in line: #looks for line with this string in it
        continue
    print(line)
print('BREAK\n')

#prompt for file name
fname=input('Enter the file name: ') #grab user input for the file
fh=open(fname)
count=0
for line in fh: #for loop for each line in the file
    if line.startswith('Subject:'): #looks for a string in each line
        count=count+1 #if string is found adds 1 to count
print('There are', count, 'subject lines in the file.') #prints out total count

#BAD FILE NAMES
fname=input('Enter the file name: ')
try: #Try to put input file name and open it
    fh=open(fname)
except: #except for if there was a bad file name entered
    print('There was an error with the file name')
    quit()
count=0
for line in fh:
    if line.__contains__(('a')): #looks for each line that contains a letter "a"
        count=count+1
print('There are',count,' lines that contain an "a"')