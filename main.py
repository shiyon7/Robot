import serial
import time
import sys

class Robot:
    def __init__(self, port):
        self.ser = serial.Serial(port, 9600, timeout=1)
        time.sleep(2)

    def send(self, message):
        self.ser.write((message + "\n").encode())

    def receive(self):
        return self.ser.readline().decode().strip()
    
    def close(self):
        self.ser.close()

class RobotSimule:
    """Imite l'Arduino : même interface que Robot, sans matériel."""

    def __init__(self):
        self.reponse = ""

    def send(self, message):
        print(f"[SIMU] reçu : {message}")
        # Même logique que le code Arduino : il renvoie "Recu : ..."
        self.reponse = "Recu : " + message

    def receive(self):
        reponse, self.reponse = self.reponse, ""
        return reponse

    def close(self):
        print("[SIMU] fermé")

port = sys.argv[1] if len(sys.argv) > 1 else 'COM3'

if port == "sim":
    robot = RobotSimule()
else:
    robot = Robot(port)

try:
    robot.send("Hello, Arduino!")
    print(robot.receive())
finally:
    robot.close()
