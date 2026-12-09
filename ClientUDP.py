import socket

server_name = "127.0.0.1"
server_port = 12000
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

filename = input("Enter file name: ")
client_socket.sendto(filename.encode(), (server_name, server_port))

file_content, server_address = client_socket.recvfrom(2048)
print("From Server:", file_content.decode())

client_socket.close()