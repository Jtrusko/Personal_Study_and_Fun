#what is web scraping
#program that pretended to be a browser and retrieves web pages, looks at them
#extracts information, and then looks at more web pages
#Search engines scrape web pages - we call this spidering the web or web crawling
#Why Scrape
#pull data / find export data


#beautifulsoup installation
#Download from http://www.py4e.com/code3/bs4.zip
import urllib.request, urllib.parse, urllib.error
from bs4 import BeautifulSoup
url=input('Enter - ')
html=urllib.request.urlopen(url).read()
soup=BeautifulSoup(html, 'html.parser')
#retreive all of the anchor tags
tags=soup('a') #go through all the anchor tags [anchortag, anchortag, etc.]
for tag in tags:
    print(tag.get('href', None)) #gets the href: page 2 will print out :)

