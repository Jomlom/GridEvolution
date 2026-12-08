from Fire import *
from Fire.DoomFire import DoomFire
from Fire.SunsetFire import SunsetFire
from Fire.MagicFlames import MagicFlames
from Grid import Grid
from Water.RainWater import RainWater
from Water.ReflectiveCalmWater import ReflectiveCalmWater
from Water.ReflectiveRainWater import ReflectiveRainWater
from Water.Water import Water
from Window import Window
import pygame

from record import capture, savevideo
from Water.ReflectiveRainWater import ReflectiveRainWater

grid = ReflectiveRainWater(800, 800, 100, 100, "Images/StormSky.png")
images = capture(grid, frames=75, prerun=50)
savevideo(images, "storm.mp4", fps=15)


grid = DoomFire(800, 800, 80, 80)
images = capture(grid, frames=75, prerun=50)

savevideo(images, "fire.mp4", fps=15)