import sqlite3
import time
import ssl
import urllib.request
import re
from datetime import datetime

# Not all systems have dateutil
try:
    import dateutil.parser as parser
except:
    parser = None

def parsemaildate(md):
    if parser:
        try:
            pdate = parser.parse(md)
            return pdate.isoformat()
        except:
            pass

    pieces = md.split()
    notz = " ".join(pieces[:4]).strip()
    dnotz = None
    for form in [
        '%d %b %Y %H:%M:%S',
        '%d %b %Y %H:%M',
        '%d %b %y %H:%M:%S',
        '%d %b %y %H:%M'
    ]:
        try:
            dnotz = datetime.strptime(notz, form)
            break
        except:
            continue
    if dnotz is None:
        return None
    iso = dnotz.isoformat()
    try:
        tz = pieces[4]
        if tz == '-0000': tz = '+0000'
        ival = int(tz)
        tzh, tzm = tz[:3], tz[3:]
        tz = tzh + ":" + tzm
    except:
        tz = "+00:00"
    return iso + tz

# Ignore SSL certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

conn = sqlite3.connect('content.sqlite')
cur = conn.cursor()

# Ensure necessary tables
cur.execute('''
CREATE TABLE IF NOT EXISTS Messages (
    id INTEGER UNIQUE, 
    email TEXT, 
    sent_at TEXT,
    subject TEXT, 
    headers TEXT, 
    body TEXT
)
''')

cur.execute('''
CREATE TABLE IF NOT EXISTS DNSMapping (
    old TEXT, 
    new TEXT
)
''')

# Pick up where we left off
cur.execute('SELECT max(id) FROM Messages')
row = cur.fetchone()
start = row[0] if row and row[0] is not None else 0

baseurl = "http://mbox.dr-chuck.net/sakai.devel/"
count = 0
fail = 0

while True:
    sval = input("How many messages: ")
    if not sval:
        break
    try:
        many = int(sval)
    except:
        print("Please enter a number.")
        continue

    while many > 0:
        start += 1
        many -= 1

        cur.execute('SELECT id FROM Messages WHERE id=?', (start,))
        if cur.fetchone():
            continue

        url = baseurl + str(start) + '/' + str(start + 1)
        print(f"Retrieving: {url}")
        try:
            document = urllib.request.urlopen(url, None, 30, context=ctx)
            text = document.read().decode()
        except Exception as e:
            print("Error retrieving:", e)
            fail += 1
            if fail > 5:
                break
            continue

        if not text.startswith("From "):
            print("Skipped - doesn't start with 'From '")
            fail += 1
            if fail > 5:
                break
            continue

        pos = text.find('\n\n')
        if pos < 1:
            print("Could not find header/body split")
            fail += 1
            if fail > 5:
                break
            continue

        hdr = text[:pos]
        body = text[pos+2:]

        email = None
        x = re.findall(r'\nFrom: .*<(\S+@\S+)>', hdr)
        if not x:
            x = re.findall(r'\nFrom: (\S+@\S+)', hdr)
        if x:
            email = x[0].strip().lower().replace("<", "")

        sent_at = None
        y = re.findall(r'\nDate: .*, (.*)', hdr)
        if y:
            tdate = y[0][:26]
            sent_at = parsemaildate(tdate)

        subject = None
        z = re.findall(r'\nSubject: (.*)', hdr)
        if z:
            subject = z[0].strip().lower()

        if not email or not sent_at:
            print("Missing key data, skipping...")
            fail += 1
            if fail > 5:
                break
            continue

        cur.execute('''
            INSERT OR IGNORE INTO Messages 
            (id, email, sent_at, subject, headers, body) 
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (start, email, sent_at, subject, hdr, body))

        print(f"   ID: {start} | Email: {email} | Date: {sent_at}")
        count += 1
        fail = 0

        if count % 50 == 0:
            conn.commit()
        if count % 100 == 0:
            time.sleep(1)

    conn.commit()

print("Done.")
cur.close()
