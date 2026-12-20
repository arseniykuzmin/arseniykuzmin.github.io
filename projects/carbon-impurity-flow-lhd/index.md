---
subtitle: Doppler-shift measurements of carbon ion flows in the stochastic edge of the Large Helical Device.
hero_caption: >
  Carbon ions stream away from the observer toward the divertor, so their
  light shifts to the red. The shift of a C²⁺ line, 0.04 nm, gives about 27
  km/s; line width and shift are drawn to scale. The plasma shape and the
  line of sight are computed for LHD.
period: 2017–2018
lab: National Institute for Fusion Science — Large Helical Device
films:
  magnetic-dance:
    licence: cc-by-4.0
    src: /projects/carbon-impurity-flow-lhd/magnetic-dance.mp4
    poster: /projects/carbon-impurity-flow-lhd/magnetic-dance.webp
    wide:
      src: /projects/carbon-impurity-flow-lhd/magnetic-dance-wide.mp4
      poster: /projects/carbon-impurity-flow-lhd/magnetic-dance-wide.webp
    alt: >
      A heliotron with copper helical coils turns while a cut moves round
      it. Below, the cross-section at the cut rotates: blue closed surfaces, a
      gold stochastic layer and red legs reaching the wall.
    caption: >
      The field of the coils alone, computed without plasma. Above, the
      machine turns with the cut; below is the cross-section at the cut.
gallery:
  - src: /img/carbonflow.png
    caption: >
      Parallel flow velocity of C⁺, C²⁺ and C³⁺ in the LHD divertor legs
      against electron density, in hydrogen and deuterium discharges and two
      magnetic-axis positions. Negative velocity is flow toward the divertor.
---
As a research fellow at the National Institute for Fusion Science I measured
how carbon impurity ions move in the edge of the Large Helical Device
(<a href='https://en.wikipedia.org/wiki/Large_Helical_Device' target='_blank' rel='noopener noreferrer'>LHD</a>):
the stochastic magnetic layer and the divertor legs, where impurities released
from the wall are either carried back to the divertor or leak toward the
core. The flows come from the Doppler shifts of carbon lines, recorded with a
high-resolution echelle spectrometer.

<!--more-->

## What the flows do

The measurements cover a wide range of plasmas: electron density
(1–14) × 10¹⁹ m⁻³, central electron temperature 1.5–3.5 keV, and 9–12 MW of
neutral-beam heating, in both hydrogen and deuterium.

- In every selected discharge the carbon ions flow toward the divertor, at
  10–30 km/s for C⁺ and C²⁺ and 5–20 km/s for C³⁺.
- There is a clear isotope effect: flows in deuterium plasmas are slower than
  in hydrogen by a factor of 1.4–2.
- The flow keeps its direction even at the lowest densities, where the
  impurity transport model expects the thermal force to reverse it toward
  upstream.
- In hydrogen the velocity grows in proportion to the density; in deuterium
  the dependence is weaker.
- The magnetic configuration matters: flows in a thick stochastic layer are
  about three times faster than in a thin one.

## Measurement against model

EMC3-EIRENE simulations reproduce the trends, faster flow in hydrogen than in
deuterium and faster flow in the thick stochastic layer, but only
qualitatively. Synthetic spectra from the simulation give Doppler shifts about
an order of magnitude smaller than the measured ones.

Where the spectrometer looks matters here. Its straight line of sight enters
the plasma edge through the left divertor leg and leaves through the right
one. In the simulation carbon runs away from the spectrometer in the left leg
and toward it in the right leg, so the two Doppler shifts nearly cancel. That
is only part of the answer: the left leg alone would give 6 km/s, against the
measured 27.

![Left: three cuts of the twisted LHD plasma, crossed by the spectrometer's straight line of sight at points 1, 2 and 3. Right: with the cuts turned upright, the same points lie on a curve from the left divertor leg to the right one.](/projects/carbon-impurity-flow-lhd/line-of-sight.jpg "The plasma turns by 5° for every degree around the machine. With all cuts turned upright, as in the 2018 paper, the straight line becomes a curve. Right: the lower end of the plasma, enlarged. In the simulation carbon runs away from the spectrometer at 1 and toward it at 3.")

The twist comes from the two helical coils, which wind ten times around the
machine. The film below moves a cut through one tenth of LHD. On the way the
cross-section turns half a turn and comes back to the shape it started with,
so the film loops without a seam. Inside lie the closed magnetic surfaces
(blue). Around them are the stochastic layer (gold), where field lines wander,
and the divertor legs (red), where they run out to the wall.

[[magnetic-dance]]

## Seeing the edge in 3D

In parallel, colleagues at NIFS built a multi-channel fiber-array
spectrometer that views the whole edge layer of LHD at once, from the divertor
plates to the last closed flux surface. A single-view tomography scheme,
which assumes the emission is smooth along magnetic field lines because
parallel transport is so much faster than cross-field transport, turns that
2D image into a 3D emission distribution for different carbon charge states.
I contributed to this work as a co-author.
