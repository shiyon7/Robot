import sys
import numpy as np
from com import *

port = sys.argv[1] if len(sys.argv) > 1 else 'COM10'

if port == "sim":
    robot = RobotSimule()
else:
    robot = Robot(port)

try:
    robot.send("Hello, Arduino!")
    message = robot.receive()
    print("répons de c++ : ", message)
finally:
    robot.close()
