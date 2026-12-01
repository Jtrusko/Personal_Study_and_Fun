#10.2 Write a program to read through the mbox-short.txt and figure out the
#distribution by hour of the day for each of the messages. You can pull the hour out
#from the 'From ' line by finding the time and then splitting the string a second
#time using a colon.
#From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008
#Once you have accumulated the counts for each hour, print out the counts, sorted by
#hour as shown below.

fh=open('mbox-short.txt')
counts=dict() #create a dic
for line in fh: #for each line in handle
    words=line.split() #seperate out each word in each line
    if line.startswith('From '):
        words = line.split()  # split words by spaces
        if len(words) > 1:
            time = words[5]
            time = time[0:2]
            counts[time] = counts.get(time, 0) + 1  # Count the occurrences of the email address
lst=list()
for k, v in counts.items():
    newtup=(k,v)
    lst.append(newtup)
lst=sorted(lst, reverse=False)
for v,k in lst:
    print(v, k)