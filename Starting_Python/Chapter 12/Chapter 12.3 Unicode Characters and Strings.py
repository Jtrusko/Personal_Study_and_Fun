#unicode unifies code together so that different languages can communicate
print(ord('H')) #72
#Hi < aaa
#uppercase are lower than lowercase
print(ord('|')) #124
print(ord('\n')) #10

#two kinds of strings in Python
#in Python 3 all codes are unicode
japanese=('こんにちは') #Kon'nichiwa: Hello in japanese
print(japanese)
print(type(japanese))

#python string to Bytes
#while True:
#    data=mysock.recv(512) #this is bytes code
#    if(len(data)<1):
#        break
#    mystring=data.decode() #this decode converts the data from ASCII or Unicode and brings back the data
#    print(mystring)