#using urllib in python
#since HTTP is so common, we have a library that does all teh socket
#word for us and makes web pages look like a file

import urllib.request, urllib.parse, urllib.error
fhand = urllib.request.urlopen('http://data.pr4e.org/romeo.txt')
#this above returns a file just like an open() does
for line in fhand:
    print(line.decode().strip()) #line is a byte arrey and not a string so we need to decode
    #we use strip to strip the r and l of the lines

import urllib.request, urllib.parse, urllib.error
fh = urllib.request.urlopen('http://data.pr4e.org/romeo.txt')
counts=dict() #creates a dictionary
for line in fh:
    words=line.decode().split() #sets each word in the line split by spaces
    for word in words: #goes through each word
        counts[word]=counts.get(word,0)+1 #add each word and its count to the dict
print(counts)

#Reading web pages
import urllib.request, urllib.parse, urllib.error
hand=urllib.request.urlopen('http://www.dr-chuck.com/page1.htm"')
for line in hand:
    print(line.decode().strip())