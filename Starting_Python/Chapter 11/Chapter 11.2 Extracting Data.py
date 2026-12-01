#matching and extracting data
# re.search() returns a true / false
# re.findall() returns a

#look for all the substrings that match
import re
x=('My 2 favorite numbers are 19 and 24')
y=re.findall('[0-9]+',x ) #looks for strings of 0-9 with a repeating one or more times
print(y)
z=re.findall('[AEIOU]+', x) #looks for one or more vowel
print(z)

#WARNING Greedy Matching
#The repeat chars (* and +) push outward in both directions
#(greedy) to match the largest possible string
#import re
u=('From: using the : character')
i=re.findall('^F.+:', u) #looks for strings of 0-9 with a repeating one or more times
#Starts with F, any char one or more times, last char :
print(i) #This pulls too much!! its GREEDY

#not-greedy matching
#import re
a=('From: using the : character')
b=re.findall('^F.+?:',a)
#Starts with F, any char one of more chars but not greedy, ends with :
print(b)

#fine tuning string extraction
#refine the match for re.findall() and seperatly determine
#which portion of the match is to be extracted by using parentheses
#email=('From stephen.marquard@uct.ac.za Sat Jan   5 09:14:16 2008')
#c=re.findall('\S+@\S+', email)
#looks for at least one non-whitespace char on both sides with an @ in the middle
#print(c)

#adjust how findall works using parentheses
#email1=('From stephen.marquard@uct.ac.za Sat Jan   5 09:14:16 2008')
#e=re.findall('^From (\S+@\S+)', email1)
#Starts extracting AFTER the Space, but uses (__) to find what exactly to look for
#Looks for From and THEN match looks for at least one non-whitespace char on both sides with an @ in the middle
# print(e)

data=('From stephen.marquard@uct.ac.za Sat Jan   5 09:14:16 2008')
atpos=data.find('@') #finds the pos of the @
print(atpos)
sppos=data.find(' ', atpos) #finds the pos of the space after the @ sign
print(sppos)
host=data[atpos+1:sppos] #finds the string of after the @ sign (atpos+1) to the next space (sppos)
print(host)

#the double split pattern

li=('From stephen.marquard@uct.ac.za Sat Jan   5 09:14:16 2008')
words=li.split() #split the words by ' ' spaces
email=words[1] # find the 2nd word (this is the whole emial address
pieces=email.split('@') #split it by the @ sign (you will have a name.last @ email handle
print(pieces[1]) #grab the 2nd half (email handle)

#import re
lin=('From stephen.marquard@uct.ac.za Sat Jan   5 09:14:16 2008')
p=re.findall('@([^ ]*)', lin)
#Find an @ sign then match Starting at a nonblank char and everything but a space
print(p)

#Even cooler regex version
u=re.findall('^From .*@([^ ]*)', lin)
#Starting at From, any number of chars then @ and all the non blank chars
print(u)

#spam confidence
#import re
hand=open('mbox-short.txt')
numlist=list() #create a list
for line in hand:
    line=line.rstrip()
    stuff=re.findall('X-DSPAM-Confidence: ([0-9.]+)', line)
    #looks for string, and a number 0-9 as manyn times (greedy)
    if len(stuff) != 1: continue #if the len is 1 then skip that one (like 0.1 would be a skip)
    num=float(stuff[0]) #convert the stuff to a float
    numlist.append(num) #add to the temp list
print('Maximum:', max(numlist))

#Escape char
#import re
g='We just recieved $10.00 for cookies.'
h=re.findall('\$[0-9.5]+',g)
#sometimes we want the special character so we use a \ to escape and find it
#exmaples \$ \# \^ etc
print(h)
