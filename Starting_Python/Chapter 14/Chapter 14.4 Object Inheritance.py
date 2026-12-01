#inheritance
#when we make a new class - we can reuse an existing class and inherit
# all the capabilities of an existing class and then add our own
#  little bit to make our new class
#Another Form of store and reuse
#Write once - reuse many timea
#The new clas (child) has all the capabilities of the old class (parent)
# and then some more

#subclasses
#More specialized versions of a class, which INHERIT attributes and
# behavioirs from their parent classes, and can introduce their own

class PartyAnimal:
    def __init__(self, nam):
        self.x = 0  # party counter
        self.name = nam  # set the name attribute
        print(self.name, 'Constructed')

    def party(self):
        self.x = self.x + 1  # increment counter
        print(self.name, 'Party count', self.x)

# FootballFan extends PartyAnimal
class FootballFan(PartyAnimal):
    def __init__(self, nam):
        super().__init__(nam)  # call PartyAnimal's constructor
        self.points = 0  # additional attribute for FootballFan

    def touchdown(self):
        self.points = self.points + 7  # add 7 points
        self.party()  # correctly call inherited party method
        print(self.name, "points", self.points)

#Create instance of PartyAnimal
s = PartyAnimal('Sally')
s.party()

#Create instance of FootballFan
j = FootballFan('Jim')
j.party() #adds 1 to x
j.touchdown() #calls both parent and child class
                #adds 1 to x to equal 2
                #set points to 7

#Definitions:
#class: Template
#Attributes: Variable within a class
#Method: A function within a class
#Object: A particular intances of a class
#Constructor: Code that runs when an object is created
#Inheritance: The ability to extend a class to make a new class.