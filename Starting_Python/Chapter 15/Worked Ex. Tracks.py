#worked Example Module 3

import sqlite3
conn=sqlite3.connect('trackdb.sqlite')
cur=conn.cursor()

#make some fresh tables using executescript()
cur.executescript('''
DROP TABLE IF EXISTS Artist;
DROP TABLE IF EXISTS Album;
DROP TABLE IF EXISTS Track;

CREATE TABLE Artist (
id INTEGER PRIMARY KEY, 
name TEXT UNIQUE
);

CREATE TABLE Album (
id INTEGER PRIMARY KEY,
artist_id INTEGER,
title TEXT UNIQUE
);

CREATE TABLE TRACK (
id INTEGER PRIMARY KEY,
title TEXT UNIQUE,
album_id INTEGER,
len INTEGER, rating INTEGER, count INTEGER
);
''')

handle=open('tracks.csv')
# Another One Bites the Dust, Queen, Greatest Hits, 55, 100, 217103

for line in handle:
    line = line.strip();
    pieces = line.split(',') #Split by Commas (this is a CSV File -comma seperated)
    if len(pieces) < 6: continue #if there are less than 6 pieces (columns) then skip it

    name= pieces[0] #name at column A
    artist = pieces[1] #Artist at column B
    album = pieces[2] #album at column C
    count = pieces[3] #cout at column D
    rating = pieces[4] #rating at column E
    length = pieces[5] #length at column F

    print(name, artist, album, count, rating, length)

    cur.execute('''INSERT OR IGNORE INTO Artist(name)
                VALUES( ? )''', (artist, ))
    cur.execute('SELECT id FROM Artist where name = ?', (artist, ))
    artist_id=cur.fetchone()[0]

    cur.execute('''INSERT OR IGNORE INTO Album(title, artist_id)
                VALUES(?,?)''', (album, artist_id))
    cur.execute('SELECT id FROM Album where title = ?', (album,))
    album_id=cur.fetchone()[0]

    cur.execute(''' INSERT OR REPLACE INTO Track
    (title, album_id, len, rating, count)
    VALUES (?, ?, ?, ? ,?)''',
                (name, album_id, length, rating, count))
conn.commit()