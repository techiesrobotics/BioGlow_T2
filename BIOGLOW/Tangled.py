from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
from setup import*

SetSpeed(120)
TurnRate(175)
MoveForward(205)
TurnRight(90)
MoveForward(105)
TurnLeft(90)
SetSpeed(90)
MoveForward(40)

large_motor.run_angle(90,-50)

large_motor.run_angle(90,50)
SetSpeed(150)
MoveBackward(55)
TurnRight(90)
MoveBackward(102.5)
TurnLeft(90)
SetSpeed(100)
MoveBackward(200)
