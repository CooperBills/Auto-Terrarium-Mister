from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
from random import random
from time import sleep, ticks_ms, time
import dht

# ---- Settings you can change ----

# Spray when the humidity is below this (percent)
HUMIDITY_SET_POINT = 63

# How long each spray lasts
SPRAY_SECONDS = 5

# Shortest time between sprays
MINUTES_BETWEEN_SPRAYS = 15

# The top line of the screen flips between these (up to 16 characters each)
MESSAGE_1 = "dog   and rolly"
MESSAGE_2 = "   gy and polly "

# ---- End of settings ----

WIDTH =128 
HEIGHT= 32

i2c=I2C(1,scl=Pin(27),sda=Pin(26),freq=200000)
oled = SSD1306_I2C(WIDTH,HEIGHT,i2c, addr=0x3C)

# The sensor gets its power from GP21, so the Pico can turn it off and on
sensor_power = Pin(21, Pin.OUT, value=1)
sensor = dht.DHT22(Pin(22))
pump = Pin(20, Pin.OUT)

last_spray = -1000000

def spray():
    global last_spray
    # time() counts seconds. ticks_ms() resets about every 12 days, so don't use it here.
    now = time()
    if now - last_spray < MINUTES_BETWEEN_SPRAYS * 60:
        # Skip spray if it's too soon since the last one
        return
    last_spray = now
    pump.value(1)
    sleep(SPRAY_SECONDS)
    pump.value(0)

def restart_sensor():
    oled.fill(0)
    oled.text("sensor restart", 0, 8)
    oled.text(f"count: {errors}", 0, 16)
    oled.show()
    sensor_power.value(0)
    sleep(3)
    sensor_power.value(1)
    # Give the sensor time to start up
    sleep(2)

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
            oled.text(MESSAGE_1, 0, 0)
        else:
            oled.text(MESSAGE_2, 0, 0)
    oled.text(f"{ticks_ms()}", 0, 24)
    oled.text(f"v1.5", 86, 24)
    oled.show()

# Failed readings in a row. Goes back to 0 after a good reading.
errors = 0

# Give the sensor time to start up
sleep(1)

oled.fill(0)
oled.text("starting up...", 0, 8)
oled.show()

sleep(1)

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

    # The sensor can lock up until its power is turned off and on
    if errors > 0 and errors % 5 == 0:
        restart_sensor()

    # Only spray after a good reading
    if errors == 0 and sensor.humidity() < HUMIDITY_SET_POINT:
        spray()
