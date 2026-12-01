#tuples are like lists
x=('Glenn', 'Sally', 'Joseph') #uses parentheses
print(x[2]) #finds index 2 of tupple

y=(1,9,2)
print(y)
print(max(y)) #can find the max

#tuples are immutable // cannot be changed
#things you cannot do with tupples
#sort append reverse etc.
print(dir(x)) #what can we do with tupples?
#Tupples are subsets!!
# __add__ , __class__ , __getitem__ , __contains__ etc
#tupples are MORE EFFICIENT

#tupples and assignments
(x, y)=(4, 'Fred') #simlutaneous assignment statement
print(x,y) #prints out both tupples

#tupples and dictionaries
d=dict()
d['csev']=2
d['cwen']=4
for (k,v) in d.items():
    print(k,v)
tups=d.items()
print(tups) #dic_items([('csev, 2), ('cwen', 4)])

#tuples are comparable
# (0, 1, 2) < (5, 1, 2)
        #True
# (0, 1, 200000) < (0, 3, -4)
        #True
# ('Jones', 'Sally') < ('Jones, 'Sam"
        #True
        #This is because it only looks at the M > L in Sally vs Sam

#tupples are sortable
d={'a':10, 'c':22, 'b':1}
d.items()
print(sorted(d.items())) #this will sort the items

#using sorted
d={'b':1, 'c':22, 'a':10}
t=sorted(d.items()) #this will sort by KEY also know as k
print(t)
for k, v in sorted(d.items()):
    print(k,v) #prints out the sorted tuples

#How to sort by Values v
c={'a':10, 'b':1, 'c':22} #key:value tuples
tmp=list() #makes a temporary list
for k, v in c.items(): #k an v are making their way though the tuple
    tmp.append((v,k)) #makes a new list as (Value, Key)
print(tmp) #this will print the new list as Value, Key
tmp=sorted(tmp,reverse=True) #now we can sort the list and REVERSE the order
print(tmp) #Big to little sorted

#Now lets solve a problem
#use Romeo.txt
fh=open('romeo.txt') #handle ser to romeo
counts=dict() #create a dic
for line in fh: #for each line in handle
    words=line.split() #seperate out each word in each line
    for word in words: #for each word
        counts[word]=counts.get(word, 0)+1 #creates our histogram of each count of word // Dictionary {'string':count}
lst=list() #creates a temp list
for key, val in counts.items(): #for each key and value in the dict counts.items()
    newtup=(val, key) #create a new tuple as val, key
    lst.append(newtup) #add each new val, key
lst=sorted(lst, reverse=True) #sort the list and reverse the order so that its key, val
for val, key in lst[:10]: #looks for the top 10 in the list (0 thru 9)
    print(key, val) #print it out

#bonus:
fh=open('romeo.txt')
counts=dict()
for line in fh:
    words=line.split()
    for word in words:
        counts[word]=counts.get(word, 0)+1
# WE CAN DO THIS BELOW IN ONE LINE!!!!
lst=list()
for key, val in counts.items():
    newtup=(val, key)
    lst.append(newtup)
#Here it is!!!
#list comprehension
print(sorted([(v,k) for k,v, in c.items()]))
#[(v,k) for k,v in c.items()]
#ecpressing the list as an expression
#for all create me tuples that ar v,k for k, v that is in c.items
lst=sorted(lst, reverse=True)
for val, key in lst[:10]:
    print(key, val)

days = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
print(days[2])