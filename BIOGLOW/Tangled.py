from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

from setup import*

SetSpeed(120)
TurnRate(175)
TurnAcceleration(170)
MoveForward(205)
TurnRight(90)
MoveForward(105)
TurnLeft(90)
SetSpeed(90)
MoveForward(40)

right_small_motor.run_angle(90,-50)

right_small_motor.run_angle(90,50)

SetSpeed(300)
StraightAcceleration(300)
MoveBackward(46)
right_small_motor.run_angle(90,-70)
TurnLeft(90)
MoveBackward(112.5)
SetSpeed(300)
MoveForward(160)
TurnLeft(70)
MoveForward(155)
