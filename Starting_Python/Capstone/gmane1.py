import sqlite3
import time
import ssl
import urllib.request
import re
from datetime import datetime

# Optional dateutil for more flexible date parsing
try:
    import dateutil.parser as parser
except ImportError:
    parser = None

# Set up SSL context to ignore certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

# Connect to SQLite and set up tables
conn = sqlite3.connect('content.sqlite')
cur = conn.cursor()

# Messages table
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

# DNSMapping table for domain normalization
cur.execute('''
    CREATE TABLE IF NOT EXISTS DNSMapping (
        old TEXT UNIQUE,
        new TEXT
    )
''')

# Base URL to fetch messages
baseurl = "http://mbox.dr-chuck.net/sakai.devel/"

# Resume from last fetched message
cur.execute('SELECT MAX(id) FROM Messages')
row = cur.fetchone()
start = row[0] if row and row[0] is not None else 0

# Email date parser
def parsemaildate(md):
    if parser:
        try:
            pdate = parser.parse(md)
            return pdate.isoformat()
        except:
            pass

    # Fallback for basic date parsing
    pieces = md.split()
    notz = " ".join(pieces[:4]).strip()
    dnotz = None
    for form in ['%d %b %Y %H:%M:%S', '%d %b %Y %H:%M',
                 '%d %b %y %H:%M:%S', '%d %b %y %H:%M']:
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
        if tz == '-0000':
            tz = '+0000'
        tzh, tzm = tz[:3], tz[3:]
        tz = f"{tzh}:{tzm}"
    except:
        tz = '+00:00'

    return iso + tz

# Message fetch loop
fail = 0
count = 0
many = 0

while True:
    if many < 1:
        conn.commit()
        sval = input("How many messages: ")
        if len(sval) < 1:
            break
        many = int(sval)

    start += 1
    cur.execute('SELECT id FROM Messages WHERE id=?', (start,))
    if cur.fetchone():
        continue

    many -= 1
    url = baseurl + str(start) + '/' + str(start + 1)

    try:
        document = urllib.request.urlopen(url, None, 30, context=ctx)
        text = document.read().decode()
        if document.getcode() != 200:
            print("Error code=", document.getcode(), url)
            break
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
        break
    except Exception as e:
        print("Unable to retrieve or parse page", url)
        print("Error:", e)
        fail += 1
        if fail > 5:
            break
        continue

    print(url, len(text))
    count += 1

    if not text.startswith("From "):
        print("Missing 'From ' at beginning")
        fail += 1
        if fail > 5:
            break
        continue

    pos = text.find("\n\n")
    if pos <= 0:
        print("Could not split headers and body")
        fail += 1
        if fail > 5:
            break
        continue

    hdr = text[:pos]
    body = text[pos+2:]

    # Extract email
    email = None
    x = re.findall(r'\nFrom: .* <(\S+@\S+)>\n', hdr)
    if not x:
        x = re.findall(r'\nFrom: (\S+@\S+)\n', hdr)
    if x:
        email = x[0].strip().lower()

    # Extract and normalize domain
    domain = email.split('@')[-1] if email else None
    cur.execute('SELECT new FROM DNSMapping WHERE old=?', (domain,))
    row = cur.fetchone()
    if row:
        domain = row[0]

    # Parse date
    sent_at = None
    y = re.findall(r'\nDate: .*, (.*)\n', hdr)
    if y:
        tdate = y[0][:26]
        sent_at = parsemaildate(tdate)

    # Extract subject
    subject = None
    z = re.findall(r'\nSubject: (.*)\n', hdr)
    if z:
        subject = z[0].strip().lower()

    # Store in database
    cur.execute('''INSERT OR IGNORE INTO Messages
        (id, email, sent_at, subject, headers, body)
        VALUES (?, ?, ?, ?, ?, ?)''',
        (start, email, sent_at, subject, hdr, body))

    if count % 50 == 0:
        conn.commit()
    if count % 100 == 0:
        time.sleep(1)

    fail = 0

conn.commit()
cur.close()
