#Object lifestyle
#objects are created, used and discarded
#special blocks of code (methods) that get called
    #at the moment of creation (constructor)
    #at the moment of destruction (destructor)
#constructors are used  A LOT
#destructors are use Seldomlaues

#Constructor:
#primary purpse is to set up some instance cariable to have the proper
# initial values when the object is created

class PartyAnimal:
    def __init__(self):  # create a __iniit__ method, this is what python calls when created
        self.x = 0  # sets x=0 (attribute) when an=Party(animal) is called
        print('I am constructed')
    def party(self):
        self.x = self.x + 1
        print('So far', self.x)
    def __del__(self):
        print('I am destructed', self.x)
an=PartyAnimal()
an.party()
an.party()
an=42 #an was an object, when we set it to 42 it no longer becomes an object
    #THIS WILL cause the destructor to run automatically!
print('an contains',an)

#the constructor and destructor are optional
#the constructor is typically used to set up variables, the destructor is seldom used

#Constuctor:
#in object oriented programming, a constuctor in a class is a special block
# of statements called when an object is created

#Instances:
#we create lots of objects, the class is the template for the object
#we can store each distinct object in its own variable
#we call the having multiple instantce of the same class
#eac instance has its own copy of the instance variables

class PartyAnimal:
    def __init__(self, z): #self.name variable = z which will grab a variable from the call below
        self.x = 0
        self.name=z #self.name = z
        print('Constructed')
    def party(self):
        self.x = self.x + 1
        print(self.name,'party count', self.x)
s=PartyAnimal('Sally') #sets method party with variable name "Sally"
s.party() #call s.party with Sally
j=PartyAnimal('Jim') #sets method party with variable name 'Jim"
j.party() #call s.party with Jim
s.party() #call s.party with Sally
