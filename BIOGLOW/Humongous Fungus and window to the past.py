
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

MoveForward(252)
MoveBackward(45)
MoveForward(30)
SetSpeed(150)
MoveBackward(18)
TurnLeft(90)
MoveBackward(15)    
TurnLeft(100)
MoveForward(160)
