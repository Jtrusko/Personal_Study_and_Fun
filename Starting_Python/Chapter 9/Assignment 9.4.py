#9.4 Write a program to read through the mbox-short.txt and figure out who has
#sent the greatest number of mail messages. The program looks for 'From ' lines
#and takes the second word of those lines as the person who sent the mail. The
#program creates a Python dictionary that maps the sender's mail address to a
#count of the number of times they appear in the file. After the dictionary is
#produced, the program reads through the dictionary using a maximum loop to find
#the most prolific committer.
fname=input("Enter the file name: ")
try:
    fh=open(fname)
except:
    print('There was an error in the file name.')
counts=dict() #set a dictionary named counts
for line in fh: #for each line in the file
    line = line.rstrip()  # strips any whitespace in the file
    if line.startswith('From '):
        words = line.split()  # split words by spaces
        if len(words) > 1:
            email = words[1]  # The email address is the second word (index 1)
            counts[email] = counts.get(email, 0) + 1  # Count the occurrences of the email address
bigcount=None #set the bigcount to none
bigword=None #set the bigword to none
for word,count in counts.items(): #for each word,count pair in counts.items() which is a tuple pair
    if bigcount is None or count>bigcount: #if the bigcount is none or count>bigcount then..
        bigword=word #set the biggest word
        bigcount=count #set the biggest count
print(bigword, bigcount) #finds that the most counted email in the mbox-short.txt file




