# Build guide

Work in progress. Sections marked **TBD** get filled in as we build our second mister.

## How it works

1. A humidity sensor measures the air in the terrarium.
2. A Raspberry Pi Pico reads the sensor and compares it to a set humidity point.
3. While the humidity is below that point, the Pico periodically switches on a relay.
4. The relay turns on a small submersible pump, which pushes water up a pipe and out through a mist nozzle.

The Pico and the pump share a single 5V USB supply. The pump sits in the water, inside a large deli container with a hole cut in the lid for the cable and pipe.

A small OLED screen shows the temperature (°F), the humidity, and a counter of the milliseconds since the Pico started. The top line flips randomly between two halves of a message, "dog   and rolly" and "   gy and polly".

| Setting | Value |
| --- | --- |
| Sprays when humidity is below | 63% |
| Spray length | 5 seconds |
| Minimum time between sprays | 15 minutes |

It can spray as soon as it's plugged in if the humidity is already below 63%.

## Parts list

| Part | Exact model | Qty | Where we got it | Cost | Notes |
| --- | --- | --- | --- | --- | --- |
| Raspberry Pi Pico | Plain Pico, sold without headers | 1 | [Raspberry Pi](https://www.raspberrypi.com/products/raspberry-pi-pico/) | $4.00 | Runs the code |
| Pin headers | 0.1" spacing, one row of 20 | 1 | | | Connect the Pico to the proto board |
| Solderable proto board | Adafruit universal proto board, 2 × 8 cm, 6 × 28 holes at 0.1" spacing (product 4783) | 1 | [Adafruit](https://www.adafruit.com/product/4783) (pack of 3) | $2.25 | Everything connects here. The holes aren't connected to each other |
| Temperature and humidity sensor | DHT22/AM2302 module, 3V–5.5V | 1 | [Amazon](https://www.amazon.com/dp/B0FK5K45KF) (pack of 3) | $7.99 | Sensor on a small board, 28.2 × 13.1 mm, with 2.6 mm mounting holes |
| OLED screen | XIITIA 0.91" blue OLED, SSD1306, 128×32, I2C (address `0x3C`), pins already soldered | 1 | [Amazon](https://www.amazon.com/dp/B0DG8JZ2TT) (pack of 6) | $15.99 | Runs on 3.3V. Comes with jumper cables |
| Relay module | Teyleten Robot 1-channel 3V/3.3V relay, high-level trigger, optocoupler (relay marked SRD-03VDC-SL-C) | 1 | [Amazon](https://www.amazon.com/dp/B07XGZSYJV) (pack of 5) | $12.99 | Switches the pump |
| Pump | QWORK mini submersible pump, DC 3–5V, 150–250 mA (model QS35789) | 1 | [Amazon](https://www.amazon.com/dp/B0F5PKFDRH) (pack of 4) | $7.97 | Comes with two 1 m lengths of clear vinyl tubing |
| Mist nozzle | Mini Skater adjustable copper nozzle, 1/4" barb | 1 | [Amazon](https://www.amazon.com/dp/B07RJQQMBC) (pack of 10) | $7.69 | Set to its tightest setting for a fine mist. Comes with a hole punch |
| Tubing | Clear vinyl, 1 m | 1 | Comes with the pump | | Pump to nozzle. Fits the nozzle without an adapter |
| 5V USB supply | TBD | 1 | | | Shared by the Pico and pump |
| Water container | Large deli container with lid | 1 | | | Hole cut in the lid for the cable and pipe |

Costs are for the whole pack, as of December 2026. Most packs have enough for more than one mister.

## Tools

TBD

## Wiring

The Pico mounts on a solderable proto board using one row of 20 pin headers, on the side with pins 21 to 40. Every pin we use is on that side. The board is too narrow for both rows, so the rest of the Pico hangs off the edge. The sensor, screen, relay, and power all connect through that board.

![Wiring diagram](../circuits/wiring.svg)

Tags with the same name (5V, 3V3, or GND) are all connected together.

| Pico pin | Physical pin | Connects to |
| --- | --- | --- |
| GP27 | 32 | Screen SCL (clock) |
| GP26 | 31 | Screen SDA (data) |
| GP22 | 29 | DHT22 data |
| GP20 | 26 | Relay `IN` |
| 3V3 | 36 | Power for the screen, DHT22, and relay module |
| VBUS | 40 | Relay `COM`, which feeds 5V to the pump |
| GND | 38, or any other GND pin | Ground for the screen, DHT22, relay module, and pump |

The USB cable plugs into the Pico. `VBUS` passes the USB cable's 5V along to the pump.

### Relay

![Relay module with its terminals labeled](../photos/relay-module.png)

| Relay terminal | Connects to |
| --- | --- |
| `VCC` | Pico 3V3 (pin 36), **not** 5V |
| `GND` | Ground |
| `IN` | Pico GP20 (pin 26) |
| `COM` | Pico VBUS (pin 40), 5V |
| `NO` | Pump positive wire |
| `NC` | Nothing |

This is a high-level trigger relay: when the code sets GP20 high, `NO` connects to `COM` and the pump runs. When GP20 is low, the pump is off. A low-level trigger relay would work backwards with this code.

The module has jumper caps that choose whether the relay and the signal share one power supply. The seller recommends sharing, and this build powers both from 3V3, so leave the caps on.

## Code

The program is [`code/main.py`](../code/main.py), version 1.2. It's written in MicroPython.

1. Install MicroPython on the Pico.
2. Add the `ssd1306` screen library to the Pico. The other libraries come with MicroPython.
3. Save the program to the Pico as `main.py`, so it starts by itself when the Pico gets power.

Program used to load the code, and MicroPython version: **TBD**

### Settings you can change

| To change | Edit |
| --- | --- |
| Humidity set point | `63` in `if hum < 63:` |
| Spray length, in seconds | `5` in `sleep(5)` |
| Minimum time between sprays, in seconds | `900` in `spray()` |

## Assembly

### Water container

1. Cut a hole in the deli container's lid, big enough for the pump's cable and pipe.
2. Put the pump in the container and run the cable and pipe out through the lid.

Hole size and photos: **TBD**

### Electronics

The holes on the proto board aren't connected to each other. Make each connection by bridging holes with solder, following the pin tables in [Wiring](#wiring).

Board layout and photos: **TBD**

### Nozzle and sensor placement

1. Push the pump's tubing onto the nozzle. No adapter is needed.
2. Turn the nozzle to its tightest setting, so it sprays a mist instead of a stream.

Where the nozzle and sensor go in the terrarium: **TBD**

## Testing and settings

TBD

## Care and troubleshooting

### The screen says "sensor error"

The Pico couldn't read the DHT22. An occasional error is normal, and it tries again every 2 seconds. If the message stays, check the DHT22's wiring. The mister doesn't spray while it can't read the sensor.

### Version history

The version number shows in the bottom right corner of the screen.

- **1.2:** Fixed two problems in 1.1. Not yet tested on a real mister.
- **1.1:** The version on the first mister. It can stop misting after about 12 days, because the counter it uses for timing resets. It also stops if a sensor reading fails. Unplugging it and plugging it back in fixes both until the next time, and loading 1.2 fixes them for good.
