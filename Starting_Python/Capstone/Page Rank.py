import sqlite3
import ssl
from urllib.parse import urljoin
from urllib.request import urlopen
from bs4 import BeautifulSoup

# Ignore SSL certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

conn = sqlite3.connect('spider.sqlite')
cur = conn.cursor()

cur.execute('''
CREATE TABLE IF NOT EXISTS Pages (
    id INTEGER PRIMARY KEY, url TEXT UNIQUE, html TEXT,
    error INTEGER, old_rank REAL, new_rank REAL)''')

cur.execute('''
CREATE TABLE IF NOT EXISTS Links (from_id INTEGER, to_id INTEGER)''')

cur.execute('''
CREATE TABLE IF NOT EXISTS Webs (url TEXT UNIQUE)''')

starturl = input('Enter web url or enter: ')
if (len(starturl) < 1): starturl = 'http://python-data.dr-chuck.net'

if (starturl.endswith('/')):
    starturl = starturl[:-1]

web = starturl
if web.endswith('/'): web = web[:-1]
cur.execute('INSERT OR IGNORE INTO Webs (url) VALUES ( ? )', (web,))
conn.commit()

# Check if there are any unretrieved pages
count = 0
cur.execute('SELECT id, url FROM Pages WHERE html is NULL and error is NULL ORDER BY RANDOM() LIMIT 1')
row = cur.fetchone()
if row is not None:
    print("Restarting existing crawl. Remove spider.sqlite to start over.")
else:
    cur.execute('INSERT OR IGNORE INTO Pages (url, html, new_rank) VALUES ( ?, NULL, 1.0 )', (starturl,))
    conn.commit()

many = int(input('How many pages: '))
while many > 0:
    cur.execute('SELECT id, url FROM Pages WHERE html is NULL and error is NULL ORDER BY RANDOM() LIMIT 1')
    try:
        row = cur.fetchone()
        fromid = row[0]
        url = row[1]
    except:
        print('No unretrieved HTML pages found')
        break

    print(f"Crawling: {url}")
    try:
        document = urlopen(url, context=ctx)
        html = document.read()
        if document.getcode() != 200:
            print("Error on page: ", document.getcode())
            cur.execute('UPDATE Pages SET error=? WHERE url=?', (document.getcode(), url))
        if 'text/html' not in document.info().get('Content-Type', ''):
            print("Non HTML page")
            cur.execute('DELETE FROM Pages WHERE url=?', (url,))
            conn.commit()
            continue
    except Exception as e:
        print("Unable to retrieve or parse page", e)
        cur.execute('UPDATE Pages SET error=-1 WHERE url=?', (url,))
        conn.commit()
        continue

    soup = BeautifulSoup(html, "html.parser")
    cur.execute('UPDATE Pages SET html=? WHERE url=?', (memoryview(html), url))
    conn.commit()

    tags = soup('a')
    count = 0
    for tag in tags:
        href = tag.get('href', None)
        if href is None:
            continue
        up = urljoin(url, href)
        if up.find('#') > 0:
            up = up[:up.find('#')]
        if up.endswith('.png') or up.endswith('.jpg') or up.endswith('.gif') or up.endswith('.css') or up.endswith('.js'):
            continue
        if not up.startswith(starturl):
            continue
        cur.execute('INSERT OR IGNORE INTO Pages (url, html, new_rank) VALUES (?, NULL, 1.0)', (up,))
        conn.commit()

        cur.execute('SELECT id FROM Pages WHERE url=? LIMIT 1', (up,))
        try:
            row = cur.fetchone()
            toid = row[0]
        except:
            continue
        cur.execute('INSERT OR IGNORE INTO Links (from_id, to_id) VALUES (?, ?)', (fromid, toid))
    many = many - 1
conn.commit()
