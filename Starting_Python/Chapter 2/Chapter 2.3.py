#get the name of the file and open it
name=input('Enter file name: ')
handle=open(name)

#count word frequency
counts=dict()
for line in handle:
    words=line.split()
    for word in words:
        counts[word]=counts.get(word,0)

#Find the most common word
bigcount=None
bigword=None
for word,count in counts.items():
    if bigcount is None or count > bigcount:
        bigword = word
        bigcount = count