---
subtitle: Lasers that read plasma-exposed surfaces before air can change them, grow films, and probe the plasma's own atoms and molecules.
hero_caption: >
  Green laser light on a sample in vacuum. The light it scatters, the light of
  the spark it makes, and the gas it frees each tell what the plasma left on
  the surface.
period: 2021–present
lab: Kyoto University
rows:
  gas:
    caption: >
      Lasers in the gas. Left, the TALIF layout: the Nd:YAG laser pumps a dye
      laser, whose red light is converted to 205 nm and sent through the plasma
      chamber. Right, the small glow-discharge cell built for CARS. Both from
      the students' master's theses.
    pictures:
      - {src: /projects/laser-diagnostics/talif-layout.png, label: "TALIF: a dye laser, converted to 205 nm, to excite hydrogen atoms"}
      - {src: /projects/laser-diagnostics/cars-glow-cell.jpg, label: "CARS: the glow-discharge cell, a six-way cross on a stage"}
  bn-films:
    caption: >
      Films grown by the laser. Left, the deposition chamber and the permeation
      rig; right, the Raman line of a B-N-O film beside that of the h-BN target.
      Both figures are from the published preprint.
    pictures:
      - {src: /projects/laser-diagnostics/pld-permeation-apparatus.png, label: "Pulsed-laser deposition, then plasma-driven permeation"}
      - {src: /projects/laser-diagnostics/bn-film-raman.png, label: "The film's h-BN line, 8 cm⁻¹ below the target's"}
  december:
    caption: >
      December 2026 — the bellows stage that brings samples to the lasers, and
      the Raman setup at work.
    pictures:
      - {src: /projects/pihti-setup/pihti-2026-bellows-stage-installed.jpg, label: "The bellows stage installed on the rig"}
      - {src: /projects/pihti-setup/pihti-2026-raman-setup.jpg, label: "The Raman setup at work, its green laser lighting the optics"}
---

A surface that has just faced a plasma starts to change the moment air reaches
it. Since 2022 my students and I have read such surfaces with lasers while
they are still in vacuum: the light of a laser spark (LIBS), the light a laser
scatters (Raman), and the gas a laser pulse sets free (laser-induced
desorption). The same lasers grow films for the plasma to act on, and with a
dye laser they have probed the plasma's own atoms and molecules since 2021.

<!--more-->

## The lasers

- **A pulsed green laser.** A frequency-doubled Nd:YAG laser, 532 nm, pulses
  of a few nanoseconds, ten a second. Focused on a surface it makes a small
  spark whose light names the elements there (LIBS). Aimed at a target it
  ablates it onto a substrate (pulsed-laser deposition). Softer, it heats a
  spot and frees the gas held there, which a mass spectrometer reads.
- **A dye laser.** Pumped by the green pulses, it gives tunable red light:
  converted to ultraviolet for TALIF, or paired with the green beam for CARS.
- **A continuous green laser.** A 532 nm laser for Raman spectra, read by an
  echelle spectrograph built in the lab. Raman tells how the atoms of a film
  are bound, not only which atoms are there.

## How it grew

**2021–2024: lasers in the gas.** The laser work began inside the plasma.
In 2021 a master's project built two-photon laser-induced fluorescence
(TALIF) on the early PIHTI rig, to count the hydrogen atoms that a probe
would see: the dye laser's red light, doubled and mixed down to 205 nm, was
to lift the atoms so that they glow in Balmer-α. The ultraviolet pulses came
out too weak to show the atoms, and the pair of lasers turned to molecules.
From 2022 a bachelor's and then a master's project built coherent
anti-Stokes Raman scattering (CARS): the green pump and a red dye-laser beam,
tuned to the vibration of H₂, make the molecules send out a blue beam of
their own. Checked against hydrogen at room temperature, it read the
populations of the lowest rotational levels of ground-state H₂ across a glow
discharge, with a resolution of 50 µm across the beam.

[[gas]]

**2022–2024: oxygen on membranes.** The next question was oxygen: does a
little of it in a hydrogen plasma stay on a metal membrane? LIBS read the
oxygen line on nickel right after the plasma, first in an open cell and from
January 2024 through a gate in the new plasma box, so that the membrane never
met air. Palladium membranes followed. Raman, still in air, found nickel
oxide only where the plasma had oxidized the metal.

![Plan view of the plasma source and permeation chamber, with the pulsed laser focused through a window onto the membrane and the spark light collected by a fiber for a Czerny–Turner spectrometer.](/projects/laser-diagnostics/libs-membrane-layout.png "LIBS on a membrane: the pulsed laser, focused by a scanned lens, reaches the membrane through the plasma box, and a fiber carries the spark's light to the spectrometer.")

**2025: a film that never meets air.** In July 2025 a small measurement
chamber gave the first Raman spectra of a freshly deposited boron film that
had never been in air. In November LIBS moved into the new measurement cross.
By December the whole sequence ran in one pump-down of about nine hours:
deposit a film, expose it to a hydrogen–oxygen plasma, take its Raman
spectrum, then its LIBS spectrum.

**2025–2026: films grown by the laser.** The pulsed laser ablated a hexagonal
boron nitride target onto nickel membranes. The films came out boron-rich
B-N-O with domains of h-BN, and in a hydrogen plasma they lowered the
plasma-driven permeation through the nickel 56–75 times
([arXiv:2612.23638](https://arxiv.org/abs/2612.23638)).

[[bn-films]]

**2026: gas set free by the laser.** Laser-induced desorption came into use in
the autumn: a pulse heats a spot of the sample, and a mass spectrometer reads
the hydrogen and other gases that leave it. In December the new bellows stage
began carrying samples to the measurement cross, where Raman looks at the
sample from the front and the desorption laser reaches it from the back.

![Drawing of the measurement cross from above: the transfer probe in the middle, Raman light collected from the front into the echelle spectrograph, the pulsed Nd:YAG laser entering from the back through a scanned lens, and the mass spectrometer on the top port.](/projects/laser-diagnostics/raman-lids-cross-layout.png "The measurement cross: Raman from the front, laser-induced desorption from the back, and the mass spectrometer on top. The transfer probe brings the sample in from the growth chamber.")

[[december]]

**Next.** Pulsed-laser deposition inside the cross, so that a film can be
grown, exposed to the plasma and measured without ever leaving vacuum.

## What came out of it

- **A preprint on B-N-O films on nickel**
  ([arXiv:2612.23638](https://arxiv.org/abs/2612.23638), December 2026): the
  laser-grown film lowers plasma-driven permeation 56–75 times.
- **A manuscript in preparation** on in-situ Raman of boron films under
  hydrogen–oxygen plasma.
- **Conference talks and posters:** two at JPS 2023 (CARS, and LIBS of
  oxygen on membranes), MRM2023, ICMSET 2024, JSPF 2024, JPS 2025, ICFRM-22
  (2025) and JPS 2026.
- **Bachelor's and master's theses** since 2022, each a piece of the method:
  TALIF and CARS in the gas, LIBS of oxygen on membranes, Raman in vacuum,
  pulsed-laser deposition, and laser-induced desorption.
- **The apparatus:** [PIHTI](/projects/pihti-setup/), where most of this runs.
