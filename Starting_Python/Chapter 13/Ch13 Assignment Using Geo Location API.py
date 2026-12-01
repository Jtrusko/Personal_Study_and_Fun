import urllib.request, urllib.parse, json

api_url = "http://py4e-data.dr-chuck.net/opengeo?" #URL of the API for the problem

address = input('Enter location: ')
print("Retrieving", address)

params = {'q': address} #Code the parameters into the URL formatting
url = api_url + urllib.parse.urlencode(params) #Encode the parameters into a full query string and append to base URL
print("Retrieving", url)

response = urllib.request.urlopen(url) #Open the URL and read
data = response.read().decode()  #Read then decode from bytes to string
print("Retrieved", len(data), "characters") #print the chars returned

info = json.loads(data) #Parse JSON data from the decoded string into a dict()

plus_code = info["features"][0]["properties"]["plus_code"]#navigate to the plus code
print("Plus code", plus_code)

