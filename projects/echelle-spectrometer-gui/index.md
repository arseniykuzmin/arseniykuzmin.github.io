---
subtitle: From raw 2D echelle frames to calibrated spectra, for the LHD divertor spectrometer.
hero_caption: >
  A real frame from the LHD spectrometer with its 28 curved orders, colored
  by wavelength, and the single spectrum the software makes of it. The
  intensity scale is logarithmic.
period: 2017–present
lab: National Institute for Fusion Science / Kyoto University
links:
  - label: GitHub
    url: https://github.com/queezz/echelle_spectra
  - label: Documentation
    url: https://queezz.github.io/echelle_spectra
  - label: Zenodo DOI
    url: https://doi.org/10.5281/zenodo.21371984
films:
  boron-reel:
    src: /projects/echelle-spectrometer-gui/boron-powder-reel.mp4
    poster: /projects/echelle-spectrometer-gui/boron-powder-reel.webp
    alt: >
      A camera frame of colored stripes unfolds into a spectrum, which then
      changes through the discharge as a boron line grows beside hydrogen.
    caption: >
      One discharge, slowed down. The intensity scale is logarithmic; the gray
      spectrum behind is the one just before the powder arrived.
gallery:
  - src: /img/echellegui.png
    caption: >
      The single-frame viewer with a raw LHD frame and the spectra extracted
      from it.
---
An echelle spectrometer packs a wide, high-resolution spectrum into a 2D
image of curved diffraction orders. Getting calibrated spectra out of it means
finding the orders, calibrating wavelength, and extracting every order
consistently, shot after shot. This toolchain does that for the echelle
spectrometer on the Large Helical Device. It started at NIFS as my own tool
for processing raw spectrometer images, and has grown into an open package.

<!--more-->

## What it does

- A single-frame viewer written in
  <a href='https://wiki.python.org/moin/PyQt' target='_blank' rel='noopener noreferrer'>PyQt</a>
  with <a href='https://www.pyqtgraph.org/' target='_blank' rel='noopener noreferrer'>pyqtgraph</a>
  for fast plotting.
- Order-pattern and wavelength calibration, including a live calibration
  bench used while the calibration lamps are being recorded.
- Calibration snapshots and a registry of which calibration covers which
  shots, so every processed spectrum records the calibration it came from.
- A campaign command that turns a whole drive of raw frames into calibrated
  spectral cubes, plus a small web page that summarizes a campaign.
- A portable, pinned kit that runs on a visiting laptop without
  administrator rights.

Its output feeds the downstream analysis, including the
[Fulcher-α Emission Analyzer](projects/fulcher-alpha-analizer/). Released
versions are archived on Zenodo with a DOI.

## One discharge, from frame to spectrum

The film below runs these steps on one discharge, while boron powder falls
into the plasma. The raw camera frame comes apart into
its curved stripes, which straighten and join into one spectrum from 400 to
800 nm. Then the calibrated spectrum plays through the discharge, slowed down,
and the boron line at 703 nm grows beside the hydrogen line. The colors stand
for wavelength.

[[boron-reel]]
