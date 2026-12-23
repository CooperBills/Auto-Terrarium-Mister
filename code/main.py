from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
from random import random
from time import sleep, ticks_ms, time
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
    # time() counts seconds. ticks_ms() resets about every 12 days, so don't use it here.
    now = time()
    if now - last_spray < 900:
        # Skip spray if sprayed in last 15 minutes
        return
    last_spray = now
    pump.value(1)
    sleep(5)
    pump.value(0)

def draw_screen():
    oled.fill(0)
    if errors > 0:
        oled.text("sensor error", 0, 8)
        oled.text(f"count: {errors}", 0, 16)
    else:
        temp = sensor.temperature()*1.8+32
        hum = sensor.humidity()
        oled.text(f"temp: {temp}", 0, 8)
        oled.text(f"hum: {hum}", 0, 16)
        A = random()
        #oled.text(f"{A}", 0, 0)
        if A >= 0.5:
            oled.text("dog   and rolly", 0, 0)
        else:
            oled.text("   gy and polly ", 0, 0)
    oled.text(f"{ticks_ms()}", 0, 24)
    oled.text(f"v1.3", 86, 24)
    oled.show()

# Failed readings in a row. Goes back to 0 after a good reading.
errors = 0

# Give the sensor time to start up
sleep(2)

while True:
    try:
        sensor.measure()
        errors = 0
    except Exception:
        errors += 1

    # The DHT22 needs about 2 seconds between readings,
    # so update the screen 8 times (4 per second) while we wait
    for i in range(8):
        draw_screen()
        sleep(0.25)

    # Only spray after a good reading
    if errors == 0 and sensor.humidity() < 63:
        spray()
