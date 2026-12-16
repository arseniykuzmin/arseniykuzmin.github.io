---
hero_caption: >
  The Control Unit reads pressures, temperatures and the plasma current, and
  drives the gas flow and the plasma. The box is the CAD model, the curves on
  its screen are drawn, and the plasma is a 2024 photo.
period: 2019–present
links:
  - label: GitHub
    url: https://github.com/queezz/ControlUnit
  - label: Documentation
    url: https://queezz.github.io/ControlUnit/
gallery:
  - src: /projects/plasma-device-control-unit/controlunit-render.jpg
    caption: >
      CAD layout of the aluminum-framed unit — a Raspberry Pi with a stacked
      HAT, DAC boards, and a front panel of feedthroughs, thermocouple ports,
      and mains inlet.
  - src: /projects/plasma-device-control-unit/controlunit-spaghetti.jpg
    caption: 2019 — a bare Raspberry Pi and HAT in a food container, wired straight into the plasma bench.
  - src: /projects/plasma-device-control-unit/controlunit-prototype.jpg
    caption: 2020 — the breadboard prototype beside its CAD render and the first aluminum-extrusion enclosure.
  - src: /projects/plasma-device-control-unit/controlunit-pcb.jpg
    caption: September 2025 — the aklab ADC breakout (rev 1) behind the BNC panel. One ribbon cable brings the analog inputs to a single board with the connectors, ferrite-and-capacitor filters and TVS protection, replacing a forest of wires to panel-mounted connectors.
  - src: /projects/plasma-device-control-unit/controlunit-panel-2026.jpg
    caption: 2026 — cleaning up the plug interfaces — the scratched, hand-labeled panel (bottom) gives way to keyed connectors, labeled BNCs, and an RJ45 for LAN (top).
  - src: /projects/plasma-device-control-unit/controlunit-heater.jpg
    caption: A sibling 3D-printed module — the probe-heater box — small, self-contained, and slide-in, the way the design is heading.
  - src: /projects/plasma-device-control-unit/controlunit-tclogger.jpg
    caption: The new direction in the flesh — a networked ESP32 thermocouple logger, 3D-printed, with an OLED readout and phone access over Wi-Fi.
  - src: /projects/plasma-device-control-unit/controlunit-hall-head-breakout.jpg
    caption: December 2026 — the current box's Hall head (top) above the ESP32 logger breakout, both custom aklab boards, on a 3D-printed base.
  - src: /projects/plasma-device-control-unit/controlunit-hall-head.jpg
    caption: The Hall head, first revision — a LEM HO 6-P transducer with the measured wire through its aperture, read by a 24-bit ADS1220 ADC.
  - src: /projects/plasma-device-control-unit/controlunit-current-box.jpg
    caption: The assembled current box showing its reading on the OLED. Like every box, it logs to its own SD card and serves its own Wi-Fi page.
---

An open-source control and data-acquisition unit for my plasma irradiation and
hydrogen transport experiments (PIHTI). It runs on a Raspberry Pi with a
Python/PyQt interface — logging vacuum and plasma parameters, driving the gas
flows, and closing the loop on plasma current — while staying cheap, hackable,
and fully documented.

<!--more-->

## What it does

- Orchestrates a plasma run end to end — logging chamber pressures and
  plasma/probe currents through onboard ADC boards over long, steady-state
  operations.
- Drives the process-gas mass-flow controllers (H₂ and O₂) and, since April
  2026, closes a PID loop on the plasma current through a galvanically
  isolated DAC.
- Emits sync signals and a front-panel LED to time-align external instruments
  such as the QMS.
- Records the plasma power supply's voltage and current over LAN, when wanted.
- Answers a browser as well: a read-only web view lets anyone on the lab
  network see the rig's state without touching it.
- Built on a Raspberry Pi with custom PiHat and ADC breakout PCBs, Hall current
  sensors, a proper power supply, and deliberate grounding and EMI proofing.
- Python software — open-source and documented. Off the rig, the same program
  starts on Windows or macOS with dummy hardware, for development and teaching.

## From spaghetti to an instrument

The unit grew up over six years. It began as a bare Raspberry Pi and a HAT
living in a plastic food box, wired straight into the experiment. That prototype
earned a proper home — an aluminum-extrusion enclosure drawn in CAD, then built,
with the boards, breadboard, and feedthroughs laid out behind a real front
panel. The current generation adds a proper MeanWell PSU, custom breakout PCBs,
and genuine attention to grounding and signal routing: the difference between
"works on the bench" and an instrument you can trust.

## The continuation: small networked boxes

The plan was to trade the single box for **small, self-contained modules** —
3D-printed cases, each an ESP32 that talks over the network. Let the network
carry the distance, and keep the fast, noisy SPI/I²C buses local to each
module, so a sensor's analog front end never has to cross the lab.

That plan is now hardware on the bench:

- **TC logger (2025–).** The first box: an ESP32 with a MAX31855
  thermocouple amplifier, a real-time clock, an SD card and a small OLED. It
  logs to its own SD card, serves its own web page over Wi-Fi, and can be read
  from a phone.
- **One firmware, a family of boxes.** The same codebase now builds a
  thermocouple logger, a weather box (temperature and humidity), and a current
  box that reads a Hall-effect transducer through a 24-bit ADC. A fix to the
  Wi-Fi, the logging, or the web page reaches every box at once.
- **LabKeeper (2026).** A small Python web server that finds the boxes on the
  network, shows them live in a browser, and records named runs to one CSV per
  box. The boxes never depend on it: each keeps measuring and writing its own
  SD card, which stays the original record.
- **Boards.** Custom KiCad boards, generated from Python sources: a head for
  the current box (first revision built and reading in December 2026), a front panel with
  the display, buttons and status LEDs on one cable, and a second-generation
  logger motherboard that puts the clock and SD card on the board itself.

It's a deliberate bet against the National Instruments / LabVIEW way:
something more flexible, far cheaper, and — honestly — more charming. The
Raspberry Pi unit still runs the plasma; the boxes grow around it, one
instrument at a time.
