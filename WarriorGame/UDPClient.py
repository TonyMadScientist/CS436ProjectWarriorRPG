from socket import *
import json


serverName = 'localhost'
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_DGRAM)


#Container for login
warrior_data = None  # global variable


print("Welcome to Warrior Login")

# ---------- Login ----------
def login():
    while True: #Keep on looping until User inputs correct login
        name = input("Name: ")
        password = input("Password: ")

        message = f"Login|{name}|{password}"
        clientSocket.sendto(message.encode(), (serverName, serverPort))

        response, _ = clientSocket.recvfrom(2048)
        response = response.decode()

        print(response)

        parts = response.split('|')

        if parts[0] == "Welcome":
            
            data_json= parts[2] #<-- Save server warrior Data
            warrior_data = json.loads(data_json)
            break
    return name, warrior_data

print("Hello")

name, warrior_data = login()#
# ---------- Avatar Upload (ONE SEND) ----------
# avatar_path = input("Enter avatar path: ")

# try:
#     with open(avatar_path, "rb") as f:
#         file_data = f.read()

#     message = f"Avatar|{name}|".encode() + file_data
#     clientSocket.sendto(message, (serverName, serverPort))

#     response, _ = clientSocket.recvfrom(2048)
#     print(response.decode())

# except FileNotFoundError:
#     print("File not found")

# clientSocket.close()

# message = print(f"Data")


def assign_attributes():
    global warrior_data

    while True:
        total_points = 10
        print("Initialize attributes for your warrior.")
        print("Total of 10 points. Max 3 per attribute.\n")

        valid = True

        keys = ["sword", "shield", "slaying_potion", "healing_potion"]

        for attr_name in keys:
            print(f"You have {total_points} points left.\n")

            try:
                value = int(input(f"{attr_name} (0–3): "))
            except:
                print("Invalid input. Must be a number.")
                valid = False
                break

            if value < 0 or value > 3:
                print("Invalid input. Must be between 0 and 3.")
                valid = False
                break

            if value > total_points:
                print("Not enough points left.")
                valid = False
                break

            # ✅ update correct variable
            warrior_data[attr_name] = value
            total_points -= value

        if not valid or total_points != 10 - sum(warrior_data.get(k, 0) for k in keys):
            print("\nInvalid assignment. Total must equal 10.\n")
            continue

        if total_points != 0:
            print("\nInvalid assignment. You must use exactly 10 points.\n")
            continue

        print("Assignment successful!\n")

        for attr in keys:
            print(f"{attr}: {warrior_data[attr]}")

        break


assign_attributes()