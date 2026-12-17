---
period: 2012–2013
subtitle: MCNP simulation and patented filter design for radioisotope inspection of annular welded joints.
hero_caption: >
  All holes of the filter point at the source, so direct rays reach the
  detector and scattered rays are stopped. The filter turns during the
  exposure. The recorded image is drawn after the simulation shown below.
gallery:
  - src: /img/Xrayfilter.jpg
    caption: >
      Concept of the perforated radiographic filter disk. The hexagonal
      channels shape the radiation field reaching the detector.
  - src: /projects/x-ray-filter-inspection/mcnp-simulation-layout.png
    caption: >
      MCNP geometry used to test the inspection concept: source, fuel pipe,
      weld, flange, defect, filter, and detector.
  - src: /projects/x-ray-filter-inspection/mcnp-simulation-of-defect-detecton.png
    caption: >
      Radiographic image calculated with the MCNP model. The artificial defect
      appears as a small local change in intensity and is also visible in the
      profile.
---
How do you find a tiny defect in a welded joint without cutting the part open?
At the Research Institute of Technical Physics and Automation
(NIITFA) I worked on this question for ring-shaped welds, such as those in the
fuel assemblies of fission reactors. The result was a patented filter that
makes small defects easier to see.

The usual way is radioisotope radiography: place a gamma source inside the
structure and record the radiation that comes through on the outside.

The difficulty is the geometry. Source holder, pipe, flange, weld, detector and
the surrounding hardware all sit very close to each other. The useful signal
carries information about the weld, but the same compact metal parts also
scatter the radiation. This lowers the contrast and makes small defects harder
to see.

My part was the modeling. I built an MCNP model of the inspection setup: gamma
source, fuel pipe, annular weld, flange, detector, and a candidate filter
between the object and the detector. It had to answer a practical question: if
there is a small defect near the weld, does it leave a measurable signature in
the detector intensity?

The filter is a thin disk, opaque to the radiation, with a regular pattern of
hexagonal channels. During the exposure the disk rotates or oscillates, so the
detector does not record the pattern of holes, but an average over time. The aim
is simple: keep more of the useful directional information and suppress part of
the scattered background.

In the simulated image the defect appears as a local change in intensity, and
the line profile shows it clearly. In the model, the new filter made it possible
to detect defects smaller than 0.1 mm.

The work later became part of Russian patent [RU2530452C1](https://patents.google.com/patent/RU2530452C1/en?oq=RU2530452C1), "Method and apparatus for radioisotope flaw detection of annular weld joints".
