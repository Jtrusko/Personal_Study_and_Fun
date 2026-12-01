#class is a reserved word that defines a template for making objects
class PartyAnimal: #name the class and type a colon
    #when the object is constructed, a specially named method
    # is called to allocate and initilze attributes
    # def are methods inside or scoped to classes
    def __init__(self): #create a __iniit__ method, this is what python calls when created
        self.x=0 #sets x=0 (attribute) when an=Party(animal) is called
    #each PartyAnimal object has a bit of code
    def party(self):
        self.x=self.x+1
        print('So far', self.x)
#construct a PartyAnimal Object and store in an
an=PartyAnimal() #an = object
#Tell the object to run the party() code within it
an.party() #call the object and method
an.party()
an.party()
an.__init__() #resets x=0
an.party() #call the object and method "So far 1"
#PartyAnimal.party(an)


#a nerdy way to inf capabilities
y=list()
print(type(y))
print(dir(y)) #tells us the capabilities in list


class PartyAnimal:
    def __init__(self):  # create a __iniit__ method, this is what python calls when created
        self.x = 0  # sets x=0 (attribute) when an=Party(animal) is called
    def party(self):
        self.x = self.x + 1
        print('So far', self.x)
an=PartyAnimal()
print('Type:', type(an)) #class list
print('Dir:', dir(an)) #__class__, __doc__, __delattr___
print('Type:', type(an.x)) #int
print('Type:', type(an.party)) #Method!!
