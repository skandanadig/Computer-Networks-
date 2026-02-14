from socket import *
#configuration
serverName= '127.0.0.1' #Or the specific IP/Hostname
serverPort =50000 
#create a TCP Socket (AF_INET =IPv$,SOCK_STREAM =TCP )
clientSocket =socket(AF_INET,SOCK_STREAM)
try:
#establish connection to the server
  clientSocket.connect((serverName,serverPort))
#Get User input
  sentence= input("Input LowerCase sentence:")
#send the encoded byest to the server
  clientSocket.send(sentence.encode())
#recieve the response
  modifiedSentence=clientSocket.recv(1024)
#here buffer size is 1024 bytes
  print('From Server:' , modifiedSentence.decode())
except ConnectionRefusedError :
  print("Error")
finally: 
  clientSocket.close() 
