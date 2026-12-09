import socket

server_port = 12000
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(("127.0.0.1", server_port))
print("This Server is ready to receive")

while True:
    data, client_address = server_socket.recvfrom(2048)
    filename = data.decode()
    try:
        with open(filename, "r") as file:
            file_content = file.read(2048)
        server_socket.sendto(file_content.encode(), client_address)
    except FileNotFoundError:
        server_socket.sendto(b"File not Found", client_address)