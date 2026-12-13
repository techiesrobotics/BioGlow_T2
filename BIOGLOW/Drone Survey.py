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
MoveBackward(70)
TurnLeft(41.8)
left_small_motor.run_angle(300,-70)
MoveForward(120)
TurnLeft(2.8)
MoveForward(21.5)
TurnLeft(2)
left_small_motor.run_until_stalled(-50)
MoveForward(-11)
#TurnLeft(1.7)
left_small_motor.run_angle(20,58)
wait(300)
left_small_motor.run_angle(50,-30)
TurnRight(6)
MoveBackward(100)
TurnRight(40)
MoveBackward(180)
