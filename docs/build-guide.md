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
| Raspberry Pi Pico | Plain Pico, sold without headers | 1 | | | Runs the code |
| Pin headers | TBD | TBD | | | Connect the Pico to the proto board |
| Solderable proto board | TBD | 1 | | | Everything connects here |
| Temperature and humidity sensor | DHT22 | 1 | [Amazon](https://a.co/d/08IRAMes) | | |
| OLED screen | SSD1306, 128×32, I2C (address `0x3C`) | 1 | | | |
| Relay module | Teyleten Robot 1-channel 3V/3.3V relay, high-level trigger, optocoupler (relay marked SRD-03VDC-SL-C) | 1 | [Amazon](https://a.co/d/0ifeK4ri) (pack of 5) | | Switches the pump |
| Pump | TBD | 1 | [Amazon](https://a.co/d/0dBEIDuW) | | Small, submersible, 5V |
| Mist nozzle | TBD | TBD | [Amazon](https://a.co/d/0i0F3H1G) | | |
| Pipe or tubing | TBD | TBD | | | Pump to nozzle |
| 5V USB supply | TBD | 1 | | | Shared by the Pico and pump |
| Water container | Large deli container with lid | 1 | | | Hole cut in the lid for the cable and pipe |

## Tools

TBD

## Wiring

The Pico mounts on a solderable proto board using pin headers. The sensor, screen, relay, and power all connect through that board.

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

## Code

The program is [`code/main.py`](../code/main.py), version 1.1. It's written in MicroPython.

1. Install MicroPython on the Pico.
2. Add the `ssd1306` screen library to the Pico. The other libraries come with MicroPython.
3. Save the program to the Pico as `main.py`, so it starts by itself when the Pico gets power.

Program used to load the code, and MicroPython version: **TBD**

### Settings you can change

| To change | Edit |
| --- | --- |
| Humidity set point | `63` in `if hum < 63:` |
| Spray length, in seconds | `5` in `sleep(5)` |
| Minimum time between sprays, in milliseconds | `900000` in `spray()` |

## Assembly

### Water container

1. Cut a hole in the deli container's lid, big enough for the pump's cable and pipe.
2. Put the pump in the container and run the cable and pipe out through the lid.

Hole size and photos: **TBD**

### Electronics

TBD

### Nozzle and sensor placement

TBD

## Testing and settings

TBD

## Care and troubleshooting

### Known issues in version 1.1

- **Misting can stop after about 12 days.** The Pico's millisecond counter goes back to zero after about 12.4 days, which confuses the 15-minute check. It can then skip sprays for up to about 12 more days, or longer. Unplugging the mister and plugging it back in resets it.
- **A failed sensor reading stops the program.** Misting stops too, until the mister is unplugged and plugged back in.
