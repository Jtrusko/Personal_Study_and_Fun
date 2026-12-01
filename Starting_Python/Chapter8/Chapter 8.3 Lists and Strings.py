#best friends: strings and lists
abc='With three words'
stuff=abc.split()
print(len(stuff))
print(stuff[0])

#Extra spaces do not freak it out
line= 'A lot             of spaces'
etc=line.split()
line ='frist;second;third'
thing=line.split() #does not split due to there being no spaces
print(thing)
print(len(thing)) #prints out 1 becasue there was no split

thing=line.split(';') #looks for a ; to split on
print(thing) #now it has split the words
print(len(thing)) #now has 3 due to the lines splitting at the ';'

#lets parse some mail data from mbox-short.txt
fh=open('mbox-short.txt')
for line in fh:
    line=line.rstrip()
    if not line.startswith('From: '):
        continue
    words=line.split()
    print(words[2])
    for word in words:
        words=line.split()
        email=words[1]
        pieces=email.split('@')
        print(pieces[1])