import sys
import numpy as np
from com import *

port = sys.argv[1] if len(sys.argv) > 1 else 'COM3'

if port == "sim":
    robot = RobotSimule()
else:
    robot = Robot(port)

try:
    mesures = []
    for i in range(2):
        robot.send("mesures")
        mesures.append([int(x) for x in robot.receive().split(" : ")[1].split(",")])
    mesures = np.array(mesures)
    if np.any(np.diff(mesures, axis=0) < 0):
        robot.send("bleus")
        print(robot.receive())
    elif np.any(np.diff(mesures, axis=0) > 0):
        robot.send("rouges")
        print(robot.receive())
    elif np.any(np.diff(mesures, axis=0) == 0):
        robot.send("vert")
        print(robot.receive())
finally:
    robot.close()
