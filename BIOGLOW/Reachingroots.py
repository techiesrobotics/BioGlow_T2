from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

from setup import*

SetSpeed(100)
TurnRate(100)
right_small_motor.control.limits(acceleration=10000)
MoveForward(259)
right_small_motor.run_angle(100,-40)
MoveForward(3.7)
TurnRight(3)
wait(1000)
right_small_motor.run_angle(7000,-140)
right_small_motor.run_angle(2000,140)
MoveForward(8)
wait(900)
right_small_motor.run_angle(7000,-140)
TurnRight(4)
MoveBackward(255)

