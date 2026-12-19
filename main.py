import serial
import time

PORT = "COM3"
ser = serial.Serial(PORT, 9600, timeout=1)
time.sleep(2)

ser.write(b'Hello, Arduino!\n')

ligne = ser.readline().decode().rstrip()
print(ligne)

ser.close()