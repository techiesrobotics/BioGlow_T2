from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

from setup import*

SetSpeed(100)
StraightAcceleration(75)
TurnRate(30)

MoveForward(128)
right_small_motor.run_angle(50,-40)
SetSpeed(100)
StraightAcceleration(100)
wait(100)
MoveBackward(150)
