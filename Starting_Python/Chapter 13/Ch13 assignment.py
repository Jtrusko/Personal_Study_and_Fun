import urllib.request
import xml.etree.ElementTree as ET
#start with the apropriate URL
url = ('http://py4e-data.dr-chuck.net/comments_2201953.xml ')
print("Retrieving", url)
# Read data from the URL
response = urllib.request.urlopen(url)
data = response.read()
print("Retrieved", len(data), "characters")
# Parse the XML
tree = ET.fromstring(data)
# Find all <count> elements in the XML
counts = tree.findall('.//count')
# Calculate and print results
total = 0
for count in counts:
    total += int(count.text)
print("Count:", len(counts))
print("Sum:", total)