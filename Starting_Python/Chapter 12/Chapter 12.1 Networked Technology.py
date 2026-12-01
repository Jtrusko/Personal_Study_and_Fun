#Writing programs through the internet
#Transport control protocol (TCP) - Provides a nice Pipe
#communication between 2 applications
#TCP Connections / Socket (name of the communication)
#TCP Ports (Like telephone number extensions)
#these ports associate themselves with different applications
#port 80 - the Web Port | HTTP Port

#Sockets in python
import socket
mysock=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
mysock.connect(('data.pr4e.org', 80)) #Connect to the 'HOST', Port
#this is like dialing the phone

