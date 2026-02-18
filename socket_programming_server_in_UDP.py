from socket import*
serverPort =12000
#create a TCP welcoming socket
serverSocket =socket(AF_INET,SOCK_STREAM)
serverSocket.bind(('',serverPort))
#server begins listening for incoming requests
serverSocket.listen(1)
print('The server is ready to receive')
while True :
  #wait for a connection and create new socket for the client 
  connectionSocket, addr =serverSocket.accept()
  #recieve bytes from the client
  sentence =connectionSocket.recv(1024).decode()
  #process the data
  capitalizedSentence =sentence.upper()
  #send the processed data back
  connectionSocket.send(capitalizedSentence.encode())
  #close the specific connection
  connectionSocket.close()
  
