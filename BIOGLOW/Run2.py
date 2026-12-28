from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
robot = DriveBase
from SETup import*

StraightAcceleration(300)
TurnAcceleration(200)
TurnRate(250)
SetSpeed(145)

MoveForward(228)
Stop.BRAKE
TurnRight(36.5)
SetSpeed(98)
MoveForward(10.5)
Stop.BRAKE
TurnLeft(3)
TurnRight(8.2)
asmall_motor.control.limits(acceleration=150)
asmall_motor.run_until_stalled(-35)
asmall_motor.run_until_stalled(50,50)

MoveBackward(15)
asmall_motor.control.limits(acceleration=1500)

asmall_motor.run_until_stalled(300,80)
MoveBackward(10)
TurnRight(11)
small_motor.control.limits(acceleration=2000)
small_motor.run_until_stalled(70)
MoveBackward(1)
TurnRight(3.5)
MoveForward(24.5)
Stop.BRAKE
TurnLeft(3)
small_motor.run_until_stalled(300,-60)

StraightAcceleration(170)
TurnAcceleration(170)
TurnRate(200)
SetSpeed(165)
TurnLeft(140)
MoveForward(147)
Stop.BRAKE
TurnRight(130)
SetSpeed(30)
small_motor.run_angle(150,-60)

MoveForward(51)
Stop.BRAKE
MoveBackward(17)
SetSpeed(300)
StraightAcceleration(300)
TurnLeft(126)
MoveForward(156.6)
TurnLeft(36.57)
MoveForward(285.6)
Stop.BRAKE
