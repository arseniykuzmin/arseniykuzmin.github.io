---
subtitle: One vacuum apparatus for plasma-driven hydrogen permeation, thin films and in-situ surface diagnostics.
hero_caption: >
  The 2024 CAD model, and what happens at its center. Hydrogen ions and atoms
  from the plasma enter a hot metal membrane, leave it on the vacuum side as
  molecules, and a mass spectrometer counts them.
period: 2019–present
lab: Kyoto University
links:
  - label: CAD on GitHub
    url: https://github.com/queezz/PIHTI
rows:
  in-service:
    caption: >
      December 2026 — the bellows stage in service, and the Raman setup measuring the boron films grown that week.
    pictures:
      - {src: /projects/pihti-setup/pihti-2026-bellows-stage-installed.jpg, label: "The bellows stage installed on the rig"}
      - {src: /projects/pihti-setup/pihti-2026-raman-setup.jpg, label: "The Raman setup at work, its green laser lighting the optics"}
films:
  bellows-stage:
    src: /projects/pihti-setup/bellows-stage.mp4
    poster: /projects/pihti-setup/bellows-stage.webp
    wide:
      src: /projects/pihti-setup/bellows-stage-wide.mp4
      poster: /projects/pihti-setup/bellows-stage-wide.webp
    alt: >
      A hand turns the handwheel of the bellows stage, and a lead screw slides
      the carriage, with its slotted support and flange, along two linear
      rails. On a wide screen the CAD model of the same stage moves beside it,
      seen from the same viewpoint.
    caption: >
      December 2026 — the bellows stage as built: the handwheel turns a lead
      screw that slides the probe carriage along its rails. On a wide screen
      the CAD model moves beside it, seen from the same angle.
gallery:
  - src: /projects/pihti-setup/pihti-assembly.png
    caption: >
      CAD model of the PIHTI assembly (2024) — the central vacuum cross, two
      caged modules, and the long probe arm.
  - src: /projects/pihti-setup/pihti-2020-bench.jpg
    caption: 2020 — the first PIHTI bench, as labeled in April 2020 — upstream plasma chamber, downstream membrane and QMS, VIS and VUV spectrometer ports, and the controls.
  - src: /projects/pihti-setup/pihti-2020-schematic.png
    caption: 2020 — the original layout — a hot-cathode plasma in the main chamber, a heated membrane between it and the QMS-pumped permeation chamber, a Langmuir probe, and two optical lines of sight.
  - src: /projects/pihti-setup/pihti-2020-plasma-box.jpg
    caption: Late 2020 — the copper plasma box with its cooling coil; the water-cooled chamber was in use by early 2021.
  - src: /projects/pihti-setup/pihti-2023-schematic.png
    caption: 2023 — the setup with laser diagnostics — temperature-controlled membrane and QMS above the plasma chamber, O₂ and H₂ flow control, and a 532 nm Nd:YAG laser with a Czerny–Turner spectrometer for LIBS.
  - src: /projects/pihti-setup/pihti-2024-cathode-flange.jpg
    caption: 2024 — CAD of the cathode flange, with the tungsten filament on its feedthroughs.
  - src: /projects/pihti-setup/pihti-2024-membrane-cutaway.jpg
    caption: 2024 — cutaway of the copper plasma box, with the membrane holder facing the plasma.
  - src: /projects/pihti-setup/pihti-2024-cross-photo.jpg
    caption: July 2024 — the PIHTI cross on the bench, a month after the new plasma source went in, with the red and green 3D-printed caged modules of the CAD model.
  - src: /projects/pihti-setup/pihti-vacuum-diagram.png
    caption: The vacuum system, from the lab's interactive vacuum diagram — gas panel (H₂, O₂, Ar, He, N₂), plasma chamber, turbomolecular and rotary pumps, and gauges.
  - src: /projects/pihti-setup/pihti-2026-lab.jpg
    caption: October 2026 — the PIHTI lab, with the vacuum line and its pumps in front, the team at work at the bench behind, and a 3D-printed PIHTI label on the parts table.
  - src: /projects/pihti-setup/pihti-2026-control-rack.jpg
    caption: October 2026 — the control rack, with the Control Unit's touchscreen on top, gauge controllers for the plasma chamber and the QMS line beside the probe-heater box, and the DC supplies below.
  - src: /projects/pihti-setup/pihti-2026-bellows-probe.jpg
    caption: 2026 — design of a new sliding bellows probe on a linear rail, shown extended.
  - src: /projects/pihti-setup/pihti-2026-bellows-stage-cad.jpg
    caption: December 2026 — CAD assembly of the bellows stage on its rail, with the transfer probe leading through the plasma vessel to an outboard diagnostic cross.
  - src: /projects/pihti-setup/pihti-2026-thesis-section.png
    caption: December 2026 — section of one master's-thesis configuration, in which the permeation probe passes a sliding O-ring seal and a gate valve, putting its membrane at the copper plasma box.
  - src: /projects/pihti-setup/pihti-2026-compact-layout.png
    caption: December 2026 — a proposed compact layout for a second thesis, in which a two-section bellows stage slides a transfer probe from the growth chamber, past the large gate valve, into a small ICF70 measurement cross.
---
PIHTI — Plasma Irradiation and Hydrogen Transport Investigations — is the
laboratory apparatus I have been building at Kyoto University since 2019. At
its heart, a thin metal membrane faces a hydrogen plasma, and a mass
spectrometer counts the hydrogen that comes out of the other side. Around that
core it has grown into a small surface laboratory: thin-film deposition, a
movable probe, and in-situ Raman and laser-induced breakdown spectroscopy,
all without breaking vacuum.

<!--more-->

## What it is

- **Two vacuum volumes, with the membrane between them.** Upstream, a
  plasma vessel holds a copper plasma box; downstream, a separately pumped
  permeation volume with a quadrupole mass spectrometer (QMS) measures the
  hydrogen that gets through.
- **A DC hot-cathode plasma.** A tungsten filament in a cathode box feeds a
  discharge drawn into the plasma box by an anode. Hydrogen and oxygen come in
  through mass-flow controllers, so the oxygen content of the plasma is a
  control parameter; argon and helium serve for sputtering and diagnostics.
- **Membranes** of nickel, PdCu and palladium, clamped between knife-edge
  flanges and held at a few hundred degrees Celsius by a lamp heater, either
  in a fixed chamber or on a movable probe.
- **Diagnostics.** The QMS, calibrated in place; a Langmuir probe; optical
  emission spectroscopy of Balmer and Fulcher-α lines; and in-situ Raman and
  LIBS in a measurement cross that a transfer probe reaches without venting.
- **Thin films.** Boron films sputtered from boron powder (see
  [Boron Powder Plasma Sputtering](projects/boron-powder-plasma-sputtering/)),
  and B-N-O films made by pulsed laser deposition in a separate test chamber.
- **Control and records.** The
  [Plasma Device Control Unit](projects/plasma-device-control-unit/) logs the
  rig and drives the gas flows and the plasma current; a lab journal on the
  local network and an interactive vacuum diagram keep the record of what was
  done and what state the system is in.

## How it grew

**2019–2020: a first bench.** The earliest mass-spectrometer leak checks and
control-unit recordings date from December 2019. By mid-2020 the setup ran a
pure hydrogen plasma, and in August 2020 it measured plasma-driven hydrogen
permeation through a membrane at 300 °C, then with deuterium. Optical emission
spectroscopy and a Langmuir probe followed that autumn, and a water-cooled
copper plasma chamber was in use by early 2021.

**2021–2023: oxygen, and a movable probe.** In May 2021 the first hydrogen
plasma with added oxygen started a long campaign on how oxygen changes
hydrogen permeation, first through PdCu and then through nickel. A movable
membrane probe, designed and built between late 2022 and mid-2023, joined the
fixed membrane chamber, and the combined permeation and Langmuir probe
published in 2023 was calibrated here.

**2024: new sources, and boron.** A new octagonal plasma box with a gate for
laser diagnostics ran from January 2024, and in June a new, cleaner plasma
source was installed, after 3D-printed mock-ups to check the fit. In the autumn the
plasma supply came under computer control, and in November a boron powder
target turned PIHTI into a deposition tool as well.

**2025–2026: diagnostics in vacuum, and coatings.** In-situ Raman spectra of
a freshly deposited boron film followed in July 2025, and the first LIBS in the
new measurement cross in November. By December 2025 the whole sequence ran without breaking vacuum:
deposit a film, expose it to a hydrogen–oxygen plasma, then measure it with
Raman and LIBS (the lab's laser work has [a page of its own](/projects/laser-diagnostics/)). In January 2026 PIHTI compared hydrogen permeation through bare
nickel and nickel coated with pulsed-laser-deposited B-N-O films. Feedback
control of the plasma current went live in April 2026; a membrane screen on
the probe, a shared lab journal, and the design of a new bellows probe
followed later in the year. In December 2026 the rig was laid out for two
master's theses: one keeps the permeation probe at the plasma box, the other
brings in the bellows stage with a transfer probe.
The stage itself was built and installed on the rig that month, and its
movable probe now carries a nickel sample into the plasma vessel.

[[bellows-stage]]

[[in-service]]

## What came out of it

- **A probe method.** A combined atomic and ionic hydrogen flux probe,
  calibrated in PIHTI and published in *Fusion Engineering and Design*
  (2023).
- **A preprint on B-N-O films on nickel**
  ([arXiv:2612.23638](https://arxiv.org/abs/2612.23638), or
  [read it online](https://arxiv.org/html/2612.23638), December 2026). The
  film does not reduce hydrogen permeation from the gas, but 390 s after
  ignition it lowers the plasma-driven part 56–75 times.
- **Two manuscripts in preparation:** the oxygen effect on permeation through
  nickel and PdCu, and in-situ Raman of boron films under hydrogen–oxygen
  plasma.
- **International conferences:** ITC-30 2021, MRM 2023, ICMSET 2024 and
  ICFRM 2025; see [Conferences](conferences.html).
- **Domestic meetings:** twelve presentations, three by me and nine by
  students, mostly at meetings of the Physical Society of Japan (JPS) and
  the Japan Society of Plasma Science and Nuclear Fusion Research (JSPF):
    - calibrating permeation probes for atomic hydrogen (JPS 2020, JSPF 2020,
      JPS 2021);
    - how oxygen in the plasma changes hydrogen permeation through PdCu
      (JPS 2022) and nickel (two talks at JPS 2023, and JPS 2026 on surfaces
      free of metal contamination);
    - how oxygen changes the rotational temperature of hydrogen molecules in
      the plasma (JPS 2024);
    - boron films measured in situ with laser tools (JSPF 2024, JPS 2025, and
      the 2025 plasma and fusion young researchers' summer school), and an
      integrated platform for depositing, exposing and measuring them in
      vacuum (JPS 2026).
- **Theses:** ten bachelor's and five master's theses came out of work on
  PIHTI between 2020 and 2026, and two more master's theses are due in
  early 2027. The students ran much of this work with me.
