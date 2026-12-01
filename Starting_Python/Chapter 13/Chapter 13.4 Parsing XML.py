#lets write some code for XML
import xml.etree.ElementTree as ET #import the xml tree (you will need this every time)
from scipy.stats import studentized_range

#triple quoted string below
data= '''<person>   
    <name>Chuck</name>
    <phone> type="intl">
        +1 734 303 4456
    </phone>
    <email hide="yes"/>
</person>'''

tree=ET.fromstring(data)
print('Name:', tree.find('name').text) #find me the 'name' which will return Chuck
print('Attr:',tree.find('email').get('hide')) #Find me the arribute 'hide' in the 'email'

#part 2
import xml.etree.ElementTree as ET
input='''<stuff>
    <users>
        <user> x="2">
            <id>001</id>
            <name>Chuck</name>
        </user>
        <user x="7">
            <id>009</id>
            <name>Brent</name>
        </user>
    </users>
</stuff>'''

stuff=ET.fromstring(input)
lst=stuff.findall('users/user')
print('User Count:', len(lst))
for item in lst: #runs twice, once for each User
    print('Name:', item.find('name').text) #finds the 'name' tag and prints
    print('ID:', item.find('id').text) #finds the 'id' tag and prints
    print('Attribute:',item.get('x')) #finds the attribute of user as x= "?"