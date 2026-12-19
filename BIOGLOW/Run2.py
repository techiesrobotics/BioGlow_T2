from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
robot = DriveBase
from SETup import*

TurnAcceleration(200)
TurnRate(200)
SetSpeed(140)

MoveForward(228)
TurnRight(36.5)
SetSpeed(98)
MoveForward(10.5)
TurnRight(5.2)
asmall_motor.control.limits(acceleration=150)
asmall_motor.run_until_stalled(-50)
asmall_motor.run_angle(50,50)

MoveBackward(15)
asmall_motor.control.limits(acceleration=1500)

asmall_motor.run_angle(300,80)
MoveBackward(10)
TurnRight(11)
small_motor.control.limits(acceleration=2000)
small_motor.run_until_stalled(300)
MoveBackward(5)
TurnRight(3)
MoveForward(20)
TurnLeft(3)
small_motor.run_angle(300,-60)


TurnAcceleration(170)
TurnRate(170)
SetSpeed(140)
TurnLeft(140)
MoveForward(147)
TurnRight(130)
SetSpeed(30)
small_motor.run_angle(150,-60)

MoveForward(65)
MoveBackward(31)

SetSpeed(140)

TurnLeft(126)
MoveForward(156.6)
TurnLeft(36.57)
MoveForward(159.6)
TurnLeft(30)
MoveForward(115.4)
