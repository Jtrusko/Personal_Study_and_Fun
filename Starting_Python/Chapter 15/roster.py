#This script reads JSON data containing student-course-role info
# and creates a normalized SQLite database using three tables:
#   User, Course, and Member (many-to-many relationship with roles).

import json         #Tmport JSON library to read data
import sqlite3      #Import SQLite3 to work with local database

# Connect to the SQLite database (it creates the file if it doesn’t exist)
conn = sqlite3.connect('rosterdb.sqlite')
cur = conn.cursor()

# Set up fresh tables using executescript()
cur.executescript('''
DROP TABLE IF EXISTS User;
DROP TABLE IF EXISTS Member;
DROP TABLE IF EXISTS Course;

CREATE TABLE User (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name TEXT UNIQUE
);

CREATE TABLE Course (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    title TEXT UNIQUE
);

CREATE TABLE Member (
    user_id INTEGER,
    course_id INTEGER,
    role INTEGER,
    PRIMARY KEY (user_id, course_id)
)
''')

# Ask for the file name, default to 'roster_data.json'
fname = input('Enter file name: ')
if len(fname) < 1:
    fname = 'roster_data.json' #default filename if no other name is entered

# Open the JSON file and load it into a Python object
str_data = open(fname).read() #read all the contents of the json file
json_data = json.loads(str_data) #convert json string into python list

#json_data is a list of lists: [ [name, course, role], ... ]
for entry in json_data: #loop through each record in json arrauy
    name = entry[0]     #Student name
    title = entry[1]    #Course title
    role = entry[2]     #Role in the course (0=student, 1=teacher)

    print((name, title, role)) #print the processed data (good for finding errors)

    #Insert the user name into the User table (ignore if duplicate)
    cur.execute('INSERT OR IGNORE INTO User (name) VALUES (?)', (name,))
    #Retrieve the user ID (guaranteed to exist after insertion)
    cur.execute('SELECT id FROM User WHERE name = ?', (name,))
    user_id = cur.fetchone()[0]  # fetchone() returns a tuple like (id,)

    #Insert the course title into the Course table (ignore if duplicate)
    cur.execute('INSERT OR IGNORE INTO Course (title) VALUES (?)', (title,))
    #Retrieve the course ID
    cur.execute('SELECT id FROM Course WHERE title = ?', (title,))
    course_id = cur.fetchone()[0]

    #Insert or replace the member record with user_id, course_id, and role
    #This allows us to update role if the user-course pair already exists
    cur.execute('''
            INSERT OR REPLACE INTO Member (user_id, course_id, role)
            VALUES (?, ?, ?)''', (user_id, course_id, role))

#Commit all pending transactions to the database
conn.commit()