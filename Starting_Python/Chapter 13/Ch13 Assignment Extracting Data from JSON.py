import urllib.request, json
#Enter the proper URL depending on the URL data
print("Sample: http://py4e-data.dr-chuck.net/comments_42.json\nActual: http://py4e-data.dr-chuck.net/comments_2201954.json")
url = input("Enter location: ")
print("Retrieving", url)

#Open and read the JSON data from the URL
response = urllib.request.urlopen(url)
data = response.read().decode()  #read then Decode bytes to string
print("Retrieved", len(data), "characters")

info = json.loads(data) #Parse the JSON string into a dict
comments = info["comments"] #looks for "comments" in the data

count = 0 #starting count
total = 0 #starting total
for item in comments: #loop through each comment and increase count
    count += 1
    total += int(item["count"])
print("Count:", count)
print("Sum:", total)