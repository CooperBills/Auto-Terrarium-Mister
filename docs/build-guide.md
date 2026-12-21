# Build guide

Work in progress. Sections marked **TBD** get filled in as we build our second mister.

## How it works

1. A humidity sensor measures the air in the terrarium.
2. A Raspberry Pi Pico reads the sensor and compares it to a set humidity point.
3. While the humidity is below that point, the Pico periodically switches on a relay.
4. The relay turns on a small submersible pump, which pushes water up a pipe and out through a mist nozzle.

The Pico and the pump share a single 5V USB supply. The pump sits in the water, inside a large deli container with a hole cut in the lid for the cable and pipe.

Set point, spray length, and time between sprays: **TBD**

## Parts list

| Part | Exact model | Qty | Where we got it | Cost | Notes |
| --- | --- | --- | --- | --- | --- |
| Raspberry Pi Pico | Plain Pico, sold without headers | 1 | | | Runs the code |
| Pin headers | TBD | TBD | | | Connect the Pico to the proto board |
| Solderable proto board | TBD | 1 | | | Everything connects here |
| Humidity sensor | TBD | 1 | | | |
| Relay | TBD | 1 | | | Switches the pump |
| Pump | TBD | 1 | | | Small, submersible, 5V |
| Mist nozzle | TBD | TBD | | | |
| Pipe or tubing | TBD | TBD | | | Pump to nozzle |
| 5V USB supply | TBD | 1 | | | Shared by the Pico and pump |
| Water container | Large deli container with lid | 1 | | | Hole cut in the lid for the cable and pipe |

## Tools

TBD

## Wiring

The Pico mounts on a solderable proto board using pin headers. The sensor, relay, and power all connect through that board.

Pin connections and diagram: **TBD**

## Code

TBD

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

TBD
