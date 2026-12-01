import sqlite3 #import the SQLite3 to get the library

conn = sqlite3.connect('emaildb.sqlite') #make a connection
cur = conn.cursor() #cursor is like the handle
#cur is the variable we are interested in

cur.execute('''
DROP TABLE IF EXISTS Counts''') #drop the table if it exists (drop the old one)

cur.execute('''
CREATE TABLE Counts (email TEXT, count INTEGER)''') #create a new table if none exists
#This is SQL Code = creates a table

fname=input('Enter the file name: ') #get the file name
if(len(fname)<1): fname='mbox-short.txt' #void out the file name entered and use mbox-short.txt
fh=open(fname) #create the file handle
for line in fh: #begin the loop through each line
    if not line.startswith('From: '): continue #look for each From Lines
    pieces= line.split() #split into words
    email=pieces[1] #find the email address (exists at pos 1)
    cur.execute('SELECT count FROM Counts WHERE email = ?', (email,))
    #This is SQL code, it is dangerous to use ? - but it is a to avoid SQL injection
    # ? is a placeholder, (email,) is a TUPLE with one thing in it
    # multiple ?? would be like (email, name,)
    # we are opening a record set and read it like a file
    row=cur.fetchone() # grab the first one and put it into row
    if row is None: #if the row isnt already there... (1st time seeing the email name)
        cur.execute('''INSERT INTO Counts (email, count)
                        VALUES (?,1)''', (email,))
        #above this will insert the email and then a 1 into the counts
        # that is where the (?,1) is (new email,) = (new email, 1)
    else: #if the row email already exists..
        cur.execute('UPDATE Counts SET count = count + 1 WHERE email =?',
                    (email,))
        #we are going to Update the counts by adding 1 there the email
        # already equals an existing email
#this above is the read it, parse it, check if its there, if it's not
# insert it, if it is, update it.
    conn.commit() #this is to commit to data to the database,
             # we want to make sure that the data is being written

# https://www.sqlite.org/lang_select.html
sqlstr='SELECT email, count FROM Counts ORDER BY count DESC LIMIT 10'
#In the database we are going to SELECT the email, count from the Counts
# table and then order it by count in descending order limiting to 10 rows
#  *this above is the SQL Query*
for row in cur.execute(sqlstr): #Execute the cur.execute(sqlstr)
    print(str(row[0]), row[1]) #print out the rows one at a time
                        #rows are a tuple (row[pos 0]), (row[pos 1])
# "emailbd.py" 34L, 942C written

