#a regular expression: regex or gegexp
#provides a concise and flexible means to matching
#strings to a text such as chars, words, patters of chars

#Very powerful and cryptic // FUN :D
# ^ matches the beginning of a line
# $ matches the end of a line
# . matches any character
# \s matches any whitespace
# \S matches any NON whitespace
# * repeats a char zero or more times
# *? repeats a char zero or more time (non greedy)
# + repeats a char one of more times
# +? repeats a char one of more times (non-greedy)
# [aeiou] matches a single char in the listed set
# [^XYZ] matches a single char not in the listed set
# [a-z0-9] the set of chars can include a range
# ( indicates where a str extraction is to start
# ) indicates where a str extraction is to end

#MUST Import re
#you can use re.search() to see if a string matches a regular expression "Similar to find()"
#you can use re.findall() to extract portions of a string that match your regular expression
#           "Similar to find() and slicing var:[5:!0]"

#Lets begin
hand=open('mbox-short.txt')
for line in hand:
    line=line.rstrip()
    if line.find('From:') >=0:
        print(line)
print('\nBreak\n')
#Same as
import re
hand=open('mbox-short.txt')
for line in hand:
    line=line.rstrip()
    if re.search('From:', line): #returns like the above
        print(line)
print('\nBreak\n')
#using re.search() like startswith()
hand=open('mbox-short.txt')
for line in hand:
    line=line.rstrip()
    if line.startswith('From:'):
        print(line)
print('\nBreak\n')
#Same as
import re
hand=open('mbox-short.txt')
for line in hand:
    line=line.rstrip()
    if re.search('^From:', line): #uses the special char ^ to signify the front of the line
        print(line)
print('\nBreak\n')
#wild card char
#the dot "." char matches any char
#if you add the Asterisk "*" char, the char is any number of times
import re
hand=open('mbox-short.txt')
for line in hand:
    line=line.rstrip()
    if re.search('^X.*:', line):
#looks for any line STARTING With "^" X, followed by Any # of Charcters ".*" followed by a colon ":"
        print(line)
print('\nBreak\n')
#lets narrow it down
import re
hand=open('mbox-short.txt')
for line in hand:
    line=line.rstrip()
    if re.search('^X-\S+:', line):
#Starts with "^" X- followed by and non whitespace char "\S" greater than or equal to one time followed by a colon
        print(line)