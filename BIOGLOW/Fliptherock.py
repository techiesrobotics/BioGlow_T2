
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

from setup import*

MoveForward(125)
wait(1000)
SetSpeed(300)
TurnRight(4)
StraightAcceleration(300)
MoveForward(19)
MoveBackward(130)
