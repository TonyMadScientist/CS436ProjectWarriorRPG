from socket import *
import os
import json

# ------------------ Warrior კლას ------------------
class WarriorAttributes:
    def __init__(self, name, password, lives=2, avatar=None,
                 sword=-1, shield=-1, slayingPotion=-1, healingPotion=-1):
        self.name = name
        self.password = password
        self.lives = lives
        self.avatar = avatar
        self.sword = sword
        self.shield = shield
        self.slaying_potion = slayingPotion
        self.healing_potion = healingPotion

    def initialize_warriors():
        warriors = {}
        for name in ["A", "B", "C", "D"]:
            warriors[name] = WarriorAttributes(name, name)
        return warriors

    def display_warrior(self):
        def format_value(v):
            return "unassigned" if v == -1 else v

        return (
            f"Warrior: {self.name}\n"
            f"Lives: {self.lives}\n"
            f"Avatar: {self.avatar}\n"
            f"Sword: {format_value(self.sword)}\n"
            f"Shield: {format_value(self.shield)}\n"
            f"Slaying Potion: {format_value(self.slaying_potion)}\n"
            f"Healing Potion: {format_value(self.healing_potion)}"
        )
    
    def getWarrior(name):
        return warriors.get(name)
    
    def to_dict(self): #Cant pass objects through socket, so must convert into dictionary/string, for functionality
        return {
        "name": self.name,
        "lives": self.lives,
        "avatar": self.avatar,
        "sword": self.sword,
        "shield": self.shield,
        "slaying_potion": self.slaying_potion,
        "healing_potion": self.healing_potion,
    }
    
        

# ------------------ Server Setup ------------------
serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))

print("Server is running...")
warriors = WarriorAttributes.initialize_warriors()



if not os.path.exists("avatars"):
    os.makedirs("avatars")

# ------------------ Main Loop ------------------
while True:
    try:
        data, clientAddress = serverSocket.recvfrom(65535)  # BIG buffer
    except ConnectionResetError:
        print("Client disconnected abruptly")
        continue

    # ---------- Avatar Handling (binary) ----------
    if data.startswith(b"Avatar|"):
        try:
            parts = data.split(b'|', 2)
            name = parts[1].decode()
            file_data = parts[2]
        except:
            print("Bad avatar packet")
            continue

        file_path = f"avatars/{name}.jpg"

        with open(file_path, "wb") as f:  # overwrite (single send)
            f.write(file_data)

        # Save avatar path in warrior
        if name in warriors:
            warriors[name].avatar = file_path

        serverSocket.sendto(b"Avatar received", clientAddress)
        continue

    # ---------- Text Handling ----------
    try:
        message = data.decode()
    except UnicodeDecodeError:
        print("Invalid data received")
        continue

    parts = message.split('|')
    command = parts[0]

    if len(parts) < 3:
        modifiedMessage = "Invalid message format."

    else:
        if command == "Login":
            name = parts[1]
            password = parts[2]

            if name not in warriors or warriors[name].password != password:
                modifiedMessage = "Invalid|credentials"
            else:
                warriorData = warriors[name]
                data = warriorData.to_dict()

                if warriorData.lives == 0:
                    modifiedMessage = f"Invalid|No lives left"
                else:
                    modifiedMessage = f"Welcome|{name}\n"
                    modifiedMessage += f"{warriorData.display_warrior()} | {json.dumps(data)}"
        else:
            modifiedMessage = "Unknown command."

    serverSocket.sendto(modifiedMessage.encode(), clientAddress)




    