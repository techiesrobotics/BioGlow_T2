from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

from SETup import*

StraightAcceleration(120)
TurnAcceleration(150)
TurnRate(200)
SetSpeed(125)

MoveForward(228)
TurnRight(36.5)
SetSpeed(98)
MoveForward(10.5)
TurnLeft(3)
TurnRight(6.7)
asmall_motor.control.limits(acceleration=200)
asmall_motor.run_until_stalled(-45)
asmall_motor.run_angle(50,50)
MoveForward(3)
MoveBackward(20)
MoveForward(2)
asmall_motor.run_angle(200,80)
MoveBackward(10)
TurnRight(10)
small_motor.control.limits(acceleration=1000)
small_motor.run_angle(300,120)
MoveBackward(5)
TurnRight(3)
MoveForward(20)
TurnLeft(3)
small_motor.run_angle(300,-120)

StraightAcceleration(170)
TurnAcceleration(170)
TurnRate(200)
SetSpeed(165)
TurnLeft(130)
MoveBackward(-129)
TurnRight(120)
SetSpeed(30)
MoveForward(86)
MoveBackward(12)
SetSpeed(125)
TurnLeft(126)
MoveForward(156.6)
TurnLeft(36.57)
MoveForward(159.6)
TurnLeft(30)
MoveForward(115.4)
