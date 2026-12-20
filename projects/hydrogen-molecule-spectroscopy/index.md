---
subtitle: Ro-vibrational populations of H₂ and D₂ in the LHD divertor from Fulcher-α emission.
hero_caption: >
  Cold molecules spin slowly and give few lines; hot ones spin fast and give
  many. Both glow at once in the LHD divertor: 750 K and 4170 K for H₂, from
  the 2022 corrigendum. The line patterns are calculated.
period: 2018–present
lab: Kyoto University, with the National Institute for Fusion Science — LHD
films:
  fulcher-reel:
    licence: cc-by-4.0
    src: /projects/hydrogen-molecule-spectroscopy/fulcher-reel.mp4
    poster: /projects/hydrogen-molecule-spectroscopy/fulcher-reel.webp
    wide:
      src: /projects/hydrogen-molecule-spectroscopy/fulcher-reel-wide.mp4
      poster: /projects/hydrogen-molecule-spectroscopy/fulcher-reel-wide.webp
    alt: >
      Hydrogen molecules, drawn as two protons in a cloud of electrons, spin
      and stretch. An electron hits one, which sends a red photon into a
      growing spectrum; the lines then become a Boltzmann plot with a cold and
      a hot temperature.
    caption: >
      Published LHD data: the spectrum of shot 152478, frame 10 (JQSRT 2021),
      and the corrected two-temperature fit (2022), for the d state. The
      molecules are drawn from simple models. The photon counts follow the
      published fit, and the measured spectrum behind them is the check.
gallery:
  - src: /img/fulcheralpha.png
    caption: >
      Fulcher-α spectra of H₂ and D₂ measured in LHD, with the Q-branch lines
      labeled.
---
Molecular hydrogen in the edge of a fusion plasma is far from thermal
equilibrium, and its emission carries the record of how it got there. With
colleagues at Kyoto University and NIFS I study the population distribution
of hydrogen molecules in the divertor and periphery of the Large Helical
Device
(<a href='https://en.wikipedia.org/wiki/Large_Helical_Device' target='_blank' rel='noopener noreferrer'>LHD</a>),
using high-resolution spectra of the Fulcher-α band (600–630 nm).

<!--more-->

## Two temperatures, not one

Wide-range, high-resolution emission spectroscopy records the Fulcher-α
Q-branches in a single 100–200 ms exposure. From those spectra we resolved
ro-vibrational populations of the upper (d³Πu) state up to v = 2, N = 11 for
H₂ and v = 3, N = 14 for D₂. In every vibrational level the rotational
populations follow a two-temperature Boltzmann distribution, and a coronal
model carries that distribution back to the electronic ground state, up to
high rotational quantum numbers.

The film below shows how the two temperatures get into one band of red light.
An electron striking a molecule lifts one of its electrons into the d state.
The molecule keeps its rotation, and as it drops to the a state it sends out a
red photon on the Q line that belongs to that rotation. Many such photons
build lines that match the measured spectrum, and the line strengths count the
molecules in each rotational level: a cold group that spins slowly and a hot
one that spins fast.

[[fulcher-reel]]

## How the populations follow the plasma

A thousand divertor spectra, analyzed with a coronal model and Bayesian
inference, show how the two-temperature picture moves with plasma
parameters. The lower rotational temperature responds most: it rises nearly
linearly with electron density. The higher temperatures and the share of the
hot component change only slightly, but in the same direction: with higher
density they all increase together.

## Testing the atomic data

Quantitative molecular spectroscopy is only as good as its rate data, and
the available datasets are sparse and not always consistent. Building a
collisional-radiative model for H₂ and comparing its vibronic populations
with measured ones across many levels turns the LHD data into an
experimental check on such a dataset.

The Boltzmann-plot and coronal-model analysis is available as an open
package: see the [Fulcher-α Emission Analyzer](projects/fulcher-alpha-analizer/).
