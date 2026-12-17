---
hero_caption: >
  A solenoid shakes the dish, a microscope films the cells, and software
  tracks how far each one moves. The microscope view is real, with the
  tracking marks redrawn.
period: 2021–2022
rows:
  shaker:
    caption: >
      The shaker in CAD, July 2021. I drew it, printed the plastic parts and
      assembled it for the microscope.
    pictures:
      - {src: /projects/cell-adhesion-study/shaker-first-layout.jpg, label: "First layout: a solenoid beside a plain dish"}
      - {src: /projects/cell-adhesion-study/shaker-final-design.jpg, label: "Final design: a printed holder on two shafts, with springs"}
  sky:
    caption: >
      Four of my pictures from those years: two galaxies from spring 2021, and
      Andromeda and the Orion Nebula from autumn 2022. Each one adds up many
      exposures of the same patch of sky.
    pictures:
      - {src: /projects/cell-adhesion-study/astro-m81.jpg, label: "Bode's Galaxy, M81 · February 2021"}
      - {src: /projects/cell-adhesion-study/astro-m101.jpg, label: "Pinwheel Galaxy, M101 · March 2021"}
      - {src: /projects/cell-adhesion-study/astro-andromeda.jpg, label: "Andromeda Galaxy, M31 · October 2022"}
      - {src: /projects/cell-adhesion-study/astro-orion.jpg, label: "Orion Nebula, M42 · November 2022"}
gallery:
  - src: /img/bioshake.png
    caption: >
      A: the shaker. The solenoid (4) pushes the dish holder (2) along two steel
      shafts, and springs push it back. B: the microscope view. The dashed
      circles mark where cells were before the shake, the arrows where they
      went.
---

I built a prototype that measures how strongly living cells adhere, many cells
at a time. A solenoid shakes the dish and a microscope films it. From how far
each cell moves, and from the parameters of the shaker, I estimate the force
that held it. The cells are found automatically with Cellpose.

## How it started

In 2020 and 2021 the pandemic made experiments harder: visits to the laboratory
were restricted. My own work on hydrogen in metals went on, but it drew little
interest, and I was still looking for my way in science. Then a senior colleague from a neighboring laboratory in our department, who studies
living cells, invited me into his projects. One of his questions was easy to
ask and hard to answer: how strongly does each cell hold on to the surface it
grows on?

Good methods exist for one cell at a time, and others give one average for a
whole dish. We wanted a number for every cell, for many cells at once, from
simple and cheap parts.

## The shaker

I started in June 2021 with a quick test: a solenoid tapping a tin of salt, to
see how loose grains answer one sharp push. A month later the design was ready.
A solenoid pushes a 3D-printed dish holder along two steel shafts, and springs
push it back. I drew the parts in CAD, printed them, and assembled the shaker
for the microscope. The first films of cells were taken on 21 July 2021.

[[shaker]]

## Finding every cell

A film of shaking cells is only useful if a computer can follow each cell. I
used Cellpose, a trained model that finds cells in a picture, together with
TrackMate, which links each cell from one frame to the next. I tuned them until
they found our cells and their tracks reliably. It was my first work with
machine learning.

A cell that holds on weakly slides far when the dish jumps; one that holds on
strongly hardly moves. From that distance and the known push of the shaker, I
estimate the force for each cell.

## What came of it

Together with my colleague I wrote a proposal around the prototype for a JSPS
Kakenhi grant. It described a low-cost, automated platform: disposable
microfluidic cassettes, a shaker to shift the cells, and machine learning that
turns each cell's track into a force. The proposal was not funded, but the
idea went on: collaborators in the United States built on the same prototype
and won a larger grant there.

For me it was a good lesson in building a complete instrument quickly, from
the drawing to the data, for a question from another field.

## Nights at the telescope

The pandemic gave me one more instrument. From August 2020 I photographed the
night sky, mostly from my balcony in a brightly lit city, and sometimes from
dark places in the countryside. I used an 8-inch Celestron telescope, cooled
astronomy cameras with filters, and a mount that follows the sky. Many small
parts I printed myself: focusing masks, adapters, a filter holder. A clear
night of exposures, stacked and processed in PixInsight, put a galaxy on my
screen the next day. It felt like an experiment with immediate results, at a
time when results in the lab came slowly.

[[sky]]

## What changed

The cell project ran alongside my own work, which never stopped. From 2021 to
2024 I kept improving [PIHTI](projects/pihti-setup/), my setup for hydrogen
permeation through metals under plasma. I studied how oxygen in the plasma
changes that permeation, built a movable membrane probe, and added surface
diagnostics. To measure oxygen and hydrogen pressures properly I needed
accurate capacitance gauges and mass flow controllers. I found them used and
affordable at <a href='https://askindex.co.jp/en/' target='_blank' rel='noopener noreferrer'>ASKindex</a>, a dealer in used
semiconductor equipment, and wired them into my
[control unit](projects/plasma-device-control-unit/). All of it was done on a
small budget.

Those were not easy years. Neither oxygen effects nor permeation probes were in
fashion, so wider interest and larger funding were hard to find. I kept pushing
the setup forward anyway, toward what I thought it should be able to do.

In February 2024 I went to a meeting of the ITPA group on the divertor and
scrape-off layer (DivSOL). Boron and wall conditioning were among its central
subjects, and my setup was ready for them: I began to make
[boron films under plasma](projects/boron-powder-plasma-sputtering/) and to
study them with lasers and optics, in hydrogen. What changed was not the work
itself but the sense that it is needed. That is where I find the same joy now,
and the telescope comes out only now and then.
