import sys
import numpy as np
from com import *

port = sys.argv[1] if len(sys.argv) > 1 else 'COM10'

if port == "sim":
    robot = RobotSimule()
else:
    robot = Robot(port)

def lire_mesures():
    return [int(x) for x in robot.receive().split(",")]

precedent = np.array(lire_mesures())

try:
    while True:
        actuel = np.array(lire_mesures)
        diff = actuel - precedent
        if np.all(diff == 0):
            robot.send("vert")
        if np.all(diff > 0):
            robot.send("rouge")
        precedent = actuel
finally:
    robot.close()
