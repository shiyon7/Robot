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

port = sys.argv[1] if len(sys.argv) > 1 else 'COM3'
robot = Robot(port)
try:
    robot.send("Hello, Arduino!")
    print(robot.receive())
finally:
    robot.close()
