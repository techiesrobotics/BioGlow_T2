from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

from setup import*

SetSpeed(140)
StraightAcceleration(200)
TurnRate(200)
print(drive_base.settings())
right_small_motor.control.limits(acceleration=10000)
MoveForward(259)
TurnRight(0.15)
right_small_motor.run_angle(100,-40)
MoveForward(3.7)
TurnRight(2.3)
wait(500)
right_small_motor.control.limits(acceleration=20000)
right_small_motor.run_angle(7000,-140)
right_small_motor.run_angle(2000,140)
MoveForward(8.3)
wait(900)
right_small_motor.run_angle(7000,-140)
TurnRight(4)
MoveBackward(255)

