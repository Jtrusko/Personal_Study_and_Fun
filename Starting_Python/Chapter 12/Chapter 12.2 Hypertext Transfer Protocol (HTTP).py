#make a connection
#import socket
#mysock=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#mysock.connect(('data.pr4e.org', 80)) #Connect to the 'HOST', Port

#HTTP Protocol
#dominant application layer protocol
#Invented for the web to get HTMLs

#protocol: Set of rules

#http://www.mr-neil.com/page1.htm
#http://   =   Protocol
#www.mr-neil.com   =   Host
#page1.htm   =   document


#rfc2616
#Request from client to server

#http request in Python
import socket #imports the socket
mysock=socket.socket(socket.AF_INET, socket.SOCK_STREAM) #creates the doorway
mysock.connect(('data.pr4e.org', 80)) #Connect to the 'HOST', Port // creates the socket
cmd='GET http://data.pr4e.org/romeo.txt HTTP/1.0\r\n\r\n'.encode() #this is the first method of send
mysock.send(cmd) #sends the data to the served

while True:
    data=mysock.recv(512) #now we can recieve the data
    if(len(data)<1):
        break
    print(data.decode()) #this decodes the data
mysock.close() #at the end we close out to not take up too much data