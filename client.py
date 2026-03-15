from socket import *
import threading

client_socket = socket(AF_INET, SOCK_STREAM)
name = input("Введіть ім'я:")
host = input("Введіть хост:")
port = int(input("Введітьт порт:"))
client_socket.connect((host, port))
client_socket.send(name.encode())

def send_message():
    message = input()
    client_socket.send(message.encode())

threading.Thread(target=send_message, daemon=True).start()

while True:
    try:
        message = client_socket.recv(1024).decode().strip()
        if message:
            print(message)
    except:
        break