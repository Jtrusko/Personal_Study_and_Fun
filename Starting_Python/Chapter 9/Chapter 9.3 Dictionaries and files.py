#counting pattern
counts=dict() #makes a dictionary
print('Enter a line of text: ')
line=input('') #grabs user input
words=line.split() #splits each word in to an words based on a space
print('Words:', words)
print('Counting...')
for word in words: #for loop to go throgh each word
    counts[word]=counts.get(word,0)+1 #counts each word in words
print('Counts', counts)

#definite loops in dictionaries
counts={'chuck':1, 'fred':42, 'jan':100}
for key in counts: #uses a for loop with key - reserved word
    print(key, counts[key])

#retrieving lists of keys and values
jjj={'chuck':1, 'fred':42, 'jan':100}
print(list(jjj)) #gives you the list of keys
print(list(jjj.keys())) #gives you the list of keys
print(list(jjj.values())) #gives you the list of values
print(list(jjj.items())) #gives you a list of Tuples

#BONUS 2 iteration variables
jjj={'chuck':1, 'fred':42, 'jan':100}
for aaa,bbb in jjj.items(): #for the key:value pairs in the dictionary
    print(aaa,bbb) #returns the pair as sperate variables

#FINAL
name=input('Enter the file name: ')
fh=open(name) #open the file handle
counts=dict() #set a dictionary named counted
for line in fh: #for each line in the file
    words=line.split() #split words by spaces
    for word in words: #for each word in the list words
        counts[word]=counts.get(word,0)+1 #get a count of each word
#this created a dictionary of words and their respective counts
#now we want to find the big words
bigcount=None #set the bigcount to none
bigword=None #set the bigword to none
for word,count in counts.items(): #for each word,count pair in counts.items() which is a tuple pair
    if bigcount is None or count>bigcount: #if the bigcount is none or count>bigcount then..
        bigword=word #set the biggest word
        bigcount=count #set the biggest count
print(bigword, bigcount) #finds that the most counted word is 'to' 16 times
