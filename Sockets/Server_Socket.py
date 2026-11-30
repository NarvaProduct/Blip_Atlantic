import socket

# Creating the server socket
serversocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# This creates IP and Port Variable as one argument 
addressport = ("127.0.0.1", 9900)

# Creating the Bind method
serversocket.bind(addressport)

# Creating the Sockets Listen method
serversocket.listen()

# Creating the Accept method
connection, address = serversocket.accept()

# This is a test print to confirm the socket is working as expected
print (address)