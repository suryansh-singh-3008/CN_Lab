import socket

server_name = "127.0.0.1"
server_port = 12530

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((server_name, server_port))
server_socket.listen(1)
print("The Server is ready to receive")

while True:
    connection_socket, client_address = server_socket.accept()
    filename = connection_socket.recv(1024).decode()
    try:
        with open(filename, "r") as file:
            file_content = file.read(1024)
        connection_socket.sendall(file_content.encode())
        print("File contents sent Successfully")
    except FileNotFoundError:
        connection_socket.sendall(b"File not Found")
    finally:
        connection_socket.close()
    break

server_socket.close()
print("Server connection closed")