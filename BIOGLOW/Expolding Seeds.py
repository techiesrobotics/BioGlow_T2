from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

from setup import*

SetSpeed(100)
StraightAcceleration(105)
TurnRate(150)

MoveForward(128)
right_small_motor.run_angle(50,-40)
SetSpeed(150)
StraightAcceleration(160)
wait(100)
MoveBackward(30)
TurnRight(45)
MoveForward(110)
TurnLeft(25)
left_small_motor.run_angle(300,-60)
TurnLeft(5)
MoveForward(53.5)
TurnLeft(4.3)
left_small_motor.run_until_stalled(-35)
wait(400)
MoveForward(-9.3)
TurnRight(0.9)
left_small_motor.run_angle(20,55.5)
wait(400)
left_small_motor.run_angle(50,-30)
TurnRight(6)
MoveBackward(135)
TurnRight(7)
MoveBackward(100)
