inp = input('Please enter the floor of an European building? ') #read the variable
usf=int(inp) +1 #add one to the variable
print('In the US, that floor is:',usf)  #print out the result
#Object Oriented
#A program is made up of many cooperating objects
#Instead of being a while progem, each object is a little island within the program
#and cooperating working with other ojbects
#A program is one or many objects working together
#What is an Object?
#An Object is a bit of self-comtained code and data
#key aspect of an object approach is to break the problem into smaller more understandable parts
#We have already been using Objects all along!!!

#Definitions:
#Class: a template (actual code that defines how a object is going to behave but is not the object itself)
    #think of this like a cookie cutter - It shapes the cookie (object) but the cookie cutter is the class
#Method or Message: A defined capability of a class
    #Send a method or message - get or send data - call code into class or call message into class
#Feild or attribute: A bit of data in a class
    #like pulling something out of the class - how long us the thing or is it active yet
#Obejct or instance: A particular instance of a class

#Instance (Object and instance is often interchanged)
#The instance is the thing that actually stores the data and is the actual object created in the runtime
#The set of values and attributes of a particular OBJECT is called its STATE
#the OBJECT consists of STATE and the behavior in the object's class
    #the Lassie object is an instance of the Dog Class

#Method
#Methods are verbs.
#Using a method usually addects only one particular object
        #all dogs can bark but we only want one dog to bark
    #Lassie being a Dog, has the ability to Bark. So Bark() is one of Lassie's methods
    #She may have multiple methods : sit(), rollover(), fetch(), save_timmy()

#some Python Objects
x='abc'
print(type(x)) #<class 'str'>
print(dir(x)) #returns the methods for a str
a=2.5
print(type(a)) #<class 'float'>.
print(dir(a)) #returns the methods for a dict
y=list()
print(type(y)) #<class 'list'>
print(dir(y)) #returns the methods for a dict
z=dict()
print(type(z)) #<class 'dict'>
print(dir(z)) #returns the methods for a dict
