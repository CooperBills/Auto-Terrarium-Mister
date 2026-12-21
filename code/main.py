from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
from random import random
from time import sleep, ticks_ms
import dht

WIDTH =128 
HEIGHT= 32

i2c=I2C(1,scl=Pin(27),sda=Pin(26),freq=200000)
oled = SSD1306_I2C(WIDTH,HEIGHT,i2c, addr=0x3C)

sensor = dht.DHT22(Pin(22))
pump = Pin(20, Pin.OUT)

last_spray = -1000000

def spray():
    global last_spray
    now = ticks_ms()
    if now - last_spray < 900000:
        # Skip spray if sprayed in last 15 minutes
        return
    last_spray = now
    pump.value(1)
    sleep(5)
    pump.value(0)

while True:
    oled.fill(0)
    sensor.measure() 
    temp = sensor.temperature()*1.8+32
    hum = sensor.humidity()
    oled.text(f"temp: {temp}", 0, 8)
    oled.text(f"hum: {hum}", 0, 16)
    oled.text(f"{ticks_ms()}", 0, 24)
    oled.text(f"v1.1", 86, 24)
    A = random()
    #oled.text(f"{A}", 0, 0)
    if A >= 0.5:
        oled.text("dog   and rolly", 0, 0)
    else:
        oled.text("   gy and polly ", 0, 0)
    oled.show()
    if hum < 63:
        spray()
