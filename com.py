import serial
import time
import numpy as np

class Robot:
    def __init__(self, port):
        self.ser = serial.Serial(port, 9600, timeout=1)
        time.sleep(2)

    def send(self, message):
        self.ser.write((message + "\n").encode())

    def receive(self):
        message = self.ser.readline().decode().strip()
        print("DEBUG : message reçu =", repr(message))
        return message
    
    def close(self):
        self.ser.close()

class RobotSimule:
    """Imite l'Arduino : même interface que Robot, sans matériel."""

    def __init__(self):
        self.reponse = ""

    def send(self, message):
        if message == "mesures":
            valeurs = np.random.choice([10, 30], 1)   # 10 valeurs, chacune égale à 10 ou 30
            self.reponse = "mesures : " + ",".join(str(v) for v in valeurs)
        if message == "rouges":
            self.reponse = "la personne est partie"
        if message == "bleus":
            self.reponse = "la personne est devant"
        if message == "vert":
            self.reponse = "aucun changement"

    def receive(self):
        reponse, self.reponse = self.reponse, ""
        return reponse

    def close(self):
        print("[SIMU] fermé")
