from neopixel import NeoPixel
from machine import Pin
from time import sleep


pin = Pin (13, Pin.OUT)
np = NeoPixel (pin, 24)
for x in range (12):
    np[x] = (255,0,0)
np.write()


