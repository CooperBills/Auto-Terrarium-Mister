# Auto-Terrarium-Mister

A DIY automated mister for a roly-poly (pill bug) terrarium, designed and built by a parent and son.

A Raspberry Pi Pico reads a humidity sensor. When the humidity drops below a set point, it switches a relay that runs a small 5V pump, which sprays mist through a nozzle.

**[Read the build guide](docs/build-guide.md)** for the parts, wiring, code, and assembly steps.

![Wiring diagram](circuits/wiring.svg)

## Status

The first mister is finished and working. We're writing the guide while we build a second one for a family member's terrarium. The code is at version 1.4. Version 1.2 is tested and working, and 1.4 still needs a try on a real mister.

## Where things go

| Folder | Contents |
| --- | --- |
| [`docs/`](docs) | Build guide |
| [`code/`](code) | The code that runs the mister |
| [`circuits/`](circuits) | Wiring diagram |
| [`photos/`](photos) | Part photos, with build photos to come |
