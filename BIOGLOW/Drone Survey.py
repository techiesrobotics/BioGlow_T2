from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

from setup import*

SetSpeed(170)
StraightAcceleration(150)
TurnRate(100)


MoveForward(218)
MoveBackward(32)
TurnLeft(10)
MoveForward(5.2)
TurnLeft(27)
TurnRight(25)
MoveForward(10)
TurnLeft(35.7)
MoveBackward(5)
TurnRight(45)
MoveBackward(9)
TurnRight(5)
MoveBackward(9)
MoveBackward(205)
