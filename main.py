import sys
import numpy as np
from com import *

port = sys.argv[1] if len(sys.argv) > 1 else 'COM3'

if port == "sim":
    robot = RobotSimule()
else:
    robot = Robot(port)

def lire_mesures():
    return [int(x) for x in robot.receive().split(",")]

precedent = np.array(lire_mesures())-10

try:
    while True:
        actuel = np.array(lire_mesures())
        diff = actuel - precedent
        message=""
        if np.all(diff > 1):
            message = "rouge"
        else :
            message = "vert"
        robot.send(message)
        print(message)
finally:
    robot.close()
