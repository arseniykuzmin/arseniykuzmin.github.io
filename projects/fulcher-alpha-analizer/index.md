---
subtitle: Open Python package for rotational and vibrational temperatures of H₂ and D₂ from Fulcher-α spectra.
hero_caption: >
  Seven measured lines from the package's example become seven points, and a
  fit with a cold and a hot part gives the two temperatures of the hydrogen
  molecules.
period: 2022–present
links:
  - label: GitHub
    url: https://github.com/queezz/fulcheranalyzer
  - label: Zenodo DOI
    url: https://doi.org/10.5281/zenodo.21372075
gallery:
  - src: /img/fulcheranalizer.png
    caption: >
      A notebook session: the two-temperature fit and the coronal model.
---
A Python package for molecular hydrogen Fulcher-α emission. It builds
Boltzmann plots of Q-branch line intensities, fits one- and two-temperature
distributions, and uses a coronal model to work out the rotational and
vibrational temperatures of H₂ and D₂ in both the excited (d) and the ground
(X) electronic states.

<!--more-->

## What it does

- Boltzmann-plot fitting of rotational populations for hydrogen and
  deuterium, with one or two temperatures.
- A coronal model that maps the excited-state populations back to the ground
  state.
- A choice of published Einstein-coefficient tables, including the
  recommended semiempirical set with its reported uncertainties.
- A batch command that runs whole datasets of extracted line intensities and
  writes summary tables and quality-check plots, in parallel when needed.

## Reproducible by design

The test suite reruns the complete analysis behind the published LHD results
(the 2021 JQSRT paper on ro-vibrational populations of H₂ and D₂) and checks
the numbers it gets against the published ones. If a physics constant, a
formula, or a data file changes by accident, the tests fail. Released
versions are archived on Zenodo with a DOI, so a paper can cite the exact
code it used.
