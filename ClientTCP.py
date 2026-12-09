import socket

server_name = "127.0.0.1"
server_port = 12530

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((server_name, server_port))

filename = input("Enter file Name: ")
client_socket.send(filename.encode())

file_content = client_socket.recv(1024).decode()
print(file_content)

client_socket.close()