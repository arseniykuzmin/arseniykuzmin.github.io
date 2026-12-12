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

## Later the same day: modern PIHTI photos and thesis layouts
- Owner picked three photos in the photo archive: the PIHTI cross on the
  bench (July 2024), the lab (October 2026) and the control rack (October
  2026). All three re-encoded from the originals with no metadata; the rack
  photo was a motion photo, and the re-encode drops its embedded video
  (checked: no `ftyp`, no `GPS` bytes in the outputs).
- The lab photo shows two people at the bench. I cropped them out by default;
  the owner said to leave them in ("Leave us in"), so it is uncropped and the
  caption names no one.
- Owner asked for PIHTI layouts from the two 2026 master's-thesis repos.
  Added three, apparatus only: the probe-at-the-plasma-box section (one
  thesis), the bellows-stage CAD assembly view with the Inventor ribbon
  cropped off, and the proposed compact layout with the ICF70 cross (the
  other). Left out the station vacuum diagram, which repeats the existing
  one. Students are not named on the page.
- One sentence added to the story: in December 2026 the rig was laid out for
  two master's theses.
- Gallery is now 14 images in date order. Gotcha: gallery captions are plain
  YAML scalars, so a `: ` inside one breaks the build ("mapping values are not
  allowed here"); reworded four captions with commas.
- Checks: build clean, 14 gallery images present and sized, no console
  errors, wide layouts open whole in the photo viewer.

## Later still: "What came out of it" expanded
- Owner: the output is more than listed; students presented at JSPF
  (プラズマ・核融合学会) and JPS (日本物理学会), and so did he. Count bachelor's
  and master's theses; no names.
- Sources (local only, no web search): the per-meeting folders under
  `10-Research/50-Conferences` (abstracts, application forms, proceedings,
  slides), the owner's vault conference and people notes, a NIFS report
  draft, and the student map kept with the oxygen paper. The theses
  themselves carry no talk lists.
- Confirmed domestic presentations on PIHTI work (9; 3 by the owner):
  probe calibration (JPS 2020, JSPF 2020 poster, JPS 2021); oxygen and
  permeation through PdCu (JPS 2022) and Ni (JPS 2023, two talks); boron
  films with in-situ laser tools (JSPF 2024 poster, JPS 2025, the 2025 plasma
  and fusion young researchers' summer school).
- Then confirmed and added: the JPS 2024 student talk (plasma spectroscopy
  in H-O plasma) and two JPS 2026 student talks (Ni permeation; boron-film
  platform). The owner confirmed all three were given. Topics come from the
  final abstracts in the owner's local Gmail archive (fleet `gmail-archive`,
  started with `lab start` and stopped afterwards; attachments read into
  scratch and deleted). No mail content is recorded here. Total: 12 domestic
  presentations, 3 by the owner and 9 by students.
- Theses counted from the student map and the theses: 10 bachelor's
  (FY2019-FY2025) and 5 master's (FY2020-FY2025) on PIHTI, 2 master's due
  February 2027. One FY2020 bachelor's thesis used the PIHTI hot-cathode
  discharge and counts; the same student's master's used other discharge
  devices and does not. A QUEST-only master's and an unrelated Raman master's
  are excluded.

## Published (owner approved, 2026-12-13)
- Source: `master` fast-forwarded to `dev` and pushed (a7f2c0d..fbb27f5);
  the Pages deploy served the new PIHTI page within a minute.
- Mirror: fresh build of fbb27f5 copied into `cvpage` (20 new, 26 changed
  files, none stale), committed as f1f56bc and pushed (e3f63dc..f1f56bc);
  its old `.agents` edits were left unstaged.
- Checked on both live sites: PIHTI page and lab photo, Hall current-box
  photos, the PoP DOI, the ICFRM fix. Before pushing, the outgoing commits
  were scanned: no private text, no image metadata.

## Next
- BN paper on arXiv (owner expects next week): add it to publications and
  link it from the PIHTI page; its setup figures can join the gallery then.
