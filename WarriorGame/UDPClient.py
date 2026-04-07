from socket import *

serverName = 'localhost'
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_DGRAM)

print("Welcome to Warrior Login")

# ---------- Login ----------
while True:
    name = input("Name: ")
    password = input("Password: ")

    message = f"Login|{name}|{password}"
    clientSocket.sendto(message.encode(), (serverName, serverPort))

    response, _ = clientSocket.recvfrom(2048)
    response = response.decode()

    print(response)

    parts = response.split('|')

    if parts[0] == "Welcome":
        break

# ---------- Avatar Upload (ONE SEND) ----------
avatar_path = input("Enter avatar path: ")

try:
    with open(avatar_path, "rb") as f:
        file_data = f.read()

    message = f"Avatar|{name}|".encode() + file_data
    clientSocket.sendto(message, (serverName, serverPort))

    response, _ = clientSocket.recvfrom(2048)
    print(response.decode())

except FileNotFoundError:
    print("File not found")

clientSocket.close()