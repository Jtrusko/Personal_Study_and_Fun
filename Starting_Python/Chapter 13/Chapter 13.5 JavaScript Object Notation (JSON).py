import json
#json uses curly braces!
data = '''{
"name" : "Chuck",
"phone" : {
    "type" : "intl", 
    "number" : "+1 734 303 4456"
    },
    "email" : {
        "hide" : "yes"
        }
    }'''

info = json.loads(data) #this returns a Dictionary dict
print('Name:', info["name"]) #uses dict to find the tuple of name
print('Hide:', info["email"]["hide"]) #uses the dict to find the pair of email and then hide

import json
#Be Careful!!! Square brackets are LISTS but the inside and dictionaries
#so we have a list of 2 dictionaries!!
input ='''[
    {"id" : "001",
    "x" : "2",
    "name" : "Chuck"
} , 
{   "id" : "009",
    "x" : "7",
    "name" : "Chuck"
}
]'''
info = json.loads(input) #this is a list!!
print('User count:', len(info))
for item in info: #since this is a list we can iterate between both dictionaries
    print('Name:', item['name']) #inside the loop, we can get the [name]
    print('ID:', item['id']) #and the [id]
    print('Attribute:', item['x']) #and the [x]