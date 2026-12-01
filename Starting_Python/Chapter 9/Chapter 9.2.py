#counting the most common name in list
ccc=dict()
ccc['csev']=1
ccc['cwen']=1
print(ccc)
ccc['cwen']= ccc['cwen']+1
print(ccc)

#dictonary tracebacks ERROR BELOW
#CODE: ccc=dict()
#CODE: print(ccc['csev'])
#traceback (most recent call last)
    #file '<stdin>, line 1, in <module>
# now we can use IF, then, else

#when we see a new name
counts=dict()
names=['csev', 'cwen', 'csev', 'zqian', 'cwen']
for name in names:
    if name not in counts:
        counts[name]=1
    else:
        counts[name]=counts[name]+1
print(counts)

#the get method
#    x=counts.get(name,0)

#simplified counting with get()
counts=dict()
names=['csev', 'cwen', 'csev', 'zqian', 'cwen']
for name in names:
    counts[name]=counts.get(name, 0) +1 #does the same at the loop above!! WOW
print(counts)