# 2026-12-13 — PIHTI project page and the Hall current box

Agent: Claude Opus 5.5, on `dev`. Follows
`2026-12-13-project-writeups-and-papers-check.md` (bug fixes d579ce8).

## Control Unit: the Hall current box (436d9fb)
- Owner asked for the Hall-sensor current board from the photo archive. The
  originals (Dec 2 and Dec 4, 2026) are phone photos in the home backup; they
  carry GPS in EXIF.
- Added three gallery photos: the Hall head on the ESP32 logger breakout, the
  Hall head close up (LEM HO 6-P + ADS1220), and the assembled box with its
  OLED reading. Each is `exif_transpose`d, downscaled to 1600 px and saved
  with no metadata (checked: zero EXIF keys in source and `dist/`). The OLED
  shows only the box's own hotspot name and default 192.168.4.1 address.
- The Boards bullet now says the head's first revision is built and reading.

## New project: PIHTI Experimental Setup
- Slug `pihti-setup`, inserted before the Control Unit in `projects.json`,
  linked to the 2023 FED probe paper. Links the public CAD repo
  (`github.com/queezz/PIHTI`), the Control Unit and Boron powder sputtering
  pages, and Conferences.
- Acronym from the owner's PIHTI notes: Plasma Irradiation and Hydrogen
  Transport Investigations.
- Story (2019 to 2026) built by a subagent from the owner's experiment
  journal, the plasma-source history kept with the oxygen paper, and the BN,
  Hayashi and oxygen manuscripts. Dates on the page are journal-checked.
- Owner corrections in chat: plasma-current PID went live in **April 2026**
  (October 2026 was polish); include the 2023 setup schematic even though the
  BN manuscript also uses it.
- Kept off the page on purpose: every number from the three unpublished
  manuscripts (flux reductions, oxygen gains, Raman broadening, composition),
  the January 2020 "first permeation" (one e-mail, no run record), student
  names that appear only in thesis records, and internal links/paths.
  The film is called "B-N-O", not "BN", per the owner.
- Gallery (8) plus hero, all metadata-free and registered in
  `image-sizes.json`: 2020 bench photo and schematic, the copper plasma box,
  the 2023 LIBS schematic, cathode-flange and membrane-cutaway renders (2024),
  the vacuum diagram (exported from its SVG with Inkscape), and the 2026
  bellows-probe design. Black-on-transparent schematics are flattened onto a
  white margin per asset (directions: no global white canvas); the hero
  render keeps its transparency and was trimmed to the model.

## Also
- `conferences.json`: ICFRM 2025 entry had "ICFRC 2025" and "Setember".
  The PIHTI page points readers there, so fixed.

## Checks
- `cvsite build` clean; whole-`dist/` local href/src/anchor check: no broken
  links; the PIHTI page's paper link resolves to the FED card.
- Browser, 1280x1000: hero, rails (Experimental device, 2019–present, Kyoto
  University, CAD link, FED 2023), outline; lightbox on the 2023 schematic
  above the header, Escape closes; Projects grid card renders with the hero.
- Browser, 375x812: no horizontal overflow, April 2026 sentence present, no
  console errors. The one empty-src `<img>` is the hidden lightbox image the
  gallery script creates on every project page (pre-existing, harmless).
- Control Unit gallery: 9 images, none broken.

## Next
- BN paper on arXiv (owner expects next week): add it to publications and
  link it from the PIHTI page; its setup figures can join the gallery then.
- Owner review of the PIHTI text; then merge `dev` to `master`, push, and
  refresh the `queezz.github.io` mirror.
