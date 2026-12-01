import urllib.request, urllib.parse, urllib.error
from bs4 import BeautifulSoup

# User input
url = ('http://py4e-data.dr-chuck.net/known_by_Ege.html')  #Starting URL
count = int(input("Enter repeat variable: "))  #Number of times to follow the link
count = count-1 #this is to subtract the first iteration of the link
position = int(input('Find the link at position: '))

# Loop through the number of times we need to follow the link
for i in range(count):
    print("Retrieving:", url)
    #Open the URL and parse the HTML
    html = urllib.request.urlopen(url).read()
    soup = BeautifulSoup(html, 'html.parser')
    #Find all the anchor tags
    tags = soup('a')
    # Get the href at the desired position (adjusted for 0-based indexing)
    url = tags[position - 1].get('href')
# Final retrieval
print("Retrieving:", url)
# Extract the last name from the final link
html = urllib.request.urlopen(url).read()
soup = BeautifulSoup(html, 'html.parser')
tags = soup('a')
print('The Name is:', tags[position - 1].contents[0])