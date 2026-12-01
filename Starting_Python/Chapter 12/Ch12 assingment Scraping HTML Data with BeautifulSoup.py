import urllib.request, urllib.parse, urllib.error #For opening and reading URLs
from bs4 import BeautifulSoup #For parsing and navigating HTML
url = ('http://py4e-data.dr-chuck.net/comments_42.html')
html = urllib.request.urlopen(url).read() #read the HTML content
soup = BeautifulSoup(html, 'html.parser') #parse the HTLM
# retrieve all of the span tags
tags = soup('span')  #go through all the span tags [<span>90</span>, <span>88</span>, etc.]
count = 0
total = 0
for tag in tags:
    num = int(tag.contents[0])  #get the number from inside the span tag
    count += 1 #incriment the count
    total += num #add to the total

print('Count', count)
print('Sum', total)

import urllib.request, urllib.parse, urllib.error #For opening and reading URLs
from bs4 import BeautifulSoup #For parsing and navigating HTML
url = ('http://py4e-data.dr-chuck.net/comments_2201951.html')
html = urllib.request.urlopen(url).read() #read the HTML content
soup = BeautifulSoup(html, 'html.parser') #parse the HTLM
# retrieve all of the span tags
tags = soup('span')  #go through all the span tags [<span>90</span>, <span>88</span>, etc.]
count = 0
total = 0
for tag in tags:
    num = int(tag.contents[0])  #get the number from inside the span tag
    count += 1 #incriment the count
    total += num #add to the total

print('Count', count)
print('Sum', total)