# Build guide

How to build an automated mister for a roly-poly terrarium. We're adding photos and the last few details as we build our second one. See [Still to add](#still-to-add).

1. [How it works](#how-it-works)
2. [Parts list](#parts-list)
3. [Tools](#tools)
4. [Wiring](#wiring)
5. [Assembly](#assembly)
6. [Code](#code)
7. [Testing](#testing)
8. [Troubleshooting](#troubleshooting)
9. [Version history](#version-history)

## How it works

1. A humidity sensor measures the air in the terrarium.
2. A Raspberry Pi Pico reads the sensor and compares it to a set humidity point.
3. If the humidity is below that point, the Pico switches on a relay for a few seconds, then waits before it can spray again.
4. The relay turns on a small submersible pump, which pushes water up a tube and out through a mist nozzle.

The Pico and the pump share a single 5V USB supply. The pump sits in the water, inside a large deli container with a hole cut in the lid for the cable and tubing.

A small OLED screen shows the temperature (°F), the humidity, and a counter of the milliseconds since the Pico started. The top line flips at random between two parts of a message, "dog   and rolly" and "   gy and polly".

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
| 5V USB power supply and cable | Micro-USB cable to fit the Pico | 1 | | | Shared by the Pico and pump |
| Water container | Large deli container with lid | 1 | | | Hole cut in the lid for the cable and tubing |

Costs are for the whole pack, as of December 2026. One of every pack with a listed price comes to about $59, and most packs have enough for more than one mister. That leaves out the pin headers, USB power supply, and water container.

## Tools

- Soldering iron and solder
- Small screwdriver, for the relay's screw terminals
- Something to cut a hole in the plastic lid
- Computer with [Thonny](https://thonny.org), to load the code
- USB cable that carries data, not just power

## Wiring

The Pico mounts on a solderable proto board using one row of 20 pin headers, on the side with pins 21 to 40. Every pin we use is on that side. The board is too narrow for both rows, so the rest of the Pico hangs off the edge. The sensor, screen, relay, and power all connect through that board.

![Wiring diagram](../circuits/wiring.svg)

Tags with the same name (5V, 3V3, or GND) are all connected together.

| Pico pin | Physical pin | Connects to |
| --- | --- | --- |
| GP27 | 32 | Screen SCL (clock) |
| GP26 | 31 | Screen SDA (data) |
| GP22 | 29 | DHT22 data |
| GP21 | 27 | DHT22 power (`VCC`) |
| GP20 | 26 | Relay `IN` |
| 3V3 | 36 | Power for the screen and relay module |
| VBUS | 40 | Relay `COM`, which feeds 5V to the pump |
| GND | 38, or any other GND pin | Ground for the screen, DHT22, relay module, and pump |

The DHT22 gets its power from `GP21` instead of 3V3 so the Pico can turn it off and on. The sensor can lock up, and cutting its power is what clears it.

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

## Assembly

### Water container

1. Cut a hole in the deli container's lid, big enough for the pump's cable and tubing.
2. Put the pump in the container and run the cable and tubing out through the lid.

### Electronics

The holes on the proto board aren't connected to each other. Make each connection by bridging holes with solder, following the pin tables in [Wiring](#wiring).

### Nozzle and sensor placement

1. Push the pump's tubing onto the nozzle. No adapter is needed.
2. Turn the nozzle to its tightest setting, so it sprays a mist instead of a stream.

## Code

The program is [`code/main.py`](../code/main.py), version 1.5. It's written in MicroPython.

We load it with [Thonny](https://thonny.org), a free Python editor. Menu names can vary a little between versions.

### One-time setup

Do this once for each new Pico.

1. **Connect the Pico.** Hold down its `BOOTSEL` button while you plug it into the computer, then let go.
2. **Install MicroPython.** In Thonny, open **Tools > Options > Interpreter**, choose **MicroPython (Raspberry Pi Pico)**, and use the link there to install MicroPython.
3. **Install the missing module.** With the Pico still connected, open **Tools > Manage packages**, search for `ssd1306`, and install it. This is the screen's module, and it doesn't come with MicroPython. The program can't start without it.
4. **Check the modules.** Type this in Thonny's Shell and press Enter:

   ```python
   import ssd1306, dht
   ```

   If nothing prints, both are ready. If it says `no module named` and a name, install that one the same way. `dht`, the sensor's module, normally comes with MicroPython.

### Load the program

Do this the first time, and again whenever the code changes.

1. **Save it to the Pico.** Open `code/main.py`, choose **File > Save copy**, pick the Pico, and name it `main.py`. The name matters: it's what makes the program start by itself when the Pico gets power.
2. **Restart it.** Unplug the Pico and plug it back in. The screen should say "starting up..." for a moment, then show the readings.

### Settings you can change

The settings are at the top of `main.py`. Change the value after the `=`, save the file to the Pico, and restart it.

| Setting | Starts as | What it does |
| --- | --- | --- |
| `HUMIDITY_SET_POINT` | `63` | Sprays when the humidity is below this percent |
| `SPRAY_SECONDS` | `5` | How long each spray lasts |
| `MINUTES_BETWEEN_SPRAYS` | `15` | Shortest time between sprays |
| `MESSAGE_1` and `MESSAGE_2` | `"dog   and rolly"` and `"   gy and polly "` | The top line of the screen flips between these. Each fits up to 16 characters, counting spaces |

## Testing

Put the pump underwater before you plug anything in, because it can spray within a few seconds.

1. **Screen:** plug it in. The screen should show the temperature, the humidity, and the version number.
2. **Spray:** if the humidity is below 63%, the pump should run for 5 seconds. If the room is more humid than that, raise `HUMIDITY_SET_POINT` for the test, then put it back.
3. **Bad sensor:** unplug the mister, disconnect the DHT22's data wire, and plug it back in. It should show "sensor error" and not spray. Unplug it again before you reconnect the wire.

## Troubleshooting

### The screen stays blank

A missing module is a likely cause, because the program stops before it can turn the screen on. Connect the Pico to Thonny and run `main.py`. If the Shell says `no module named` and a name, install that module as described in [One-time setup](#one-time-setup). If there's no module error, check the screen's wiring.

### The screen says "sensor error"

The Pico couldn't read the DHT22. The mister doesn't spray while this is showing.

It tries again about every 2 seconds, and the count shows how many readings in a row have failed. An occasional error that clears by itself is normal.

After every 5 failed readings in a row, the Pico turns the sensor off and on, and the screen says "sensor restart". That should clear a locked-up sensor in under a minute.

- **The count keeps climbing past about 20:** restarting the sensor isn't helping. Check that its power wire goes to `GP21`, check its other wires, then try a spare sensor.
- **The count and the number in the bottom left are frozen for more than about 10 seconds:** the program has stopped. Unplug the mister and plug it back in.

## Version history

The version number shows in the bottom right corner of the screen.

- **1.5:** The Pico restarts the sensor by itself when it stops answering. Not yet tested on a real mister. **Needs a wiring change:** the DHT22's power wire moves from 3V3 (pin 36) to `GP21` (pin 27). Load 1.5 before moving the wire, because older versions don't turn `GP21` on.
- **1.4:** Moved the settings to the top of the program and added a "starting up..." screen.
- **1.3:** Added the error count, and the screen updates about 4 times a second again.
- **1.2:** Fixed two problems in 1.1. Tested and working.
- **1.1:** The version on the first mister. It can stop misting after about 12 days, because the counter it uses for timing resets. It also stops if a sensor reading fails. Unplugging it and plugging it back in fixes both until the next time, and loading 1.2 or later fixes them for good.

## Still to add

- Photos of the proto board layout, front and back
- Photos of the finished mister, and the size of the hole in the lid
- Where the nozzle, sensor, and electronics go in the terrarium, and what holds them in place
- Which USB power supply we use
