# Project write-ups and papers check

**Date:** 2026-12-13
**Goal:** check that the publication list is current, and fill in the thin
project pages that have publications behind them; bring the Control Unit page
up to date with its continuation (TC logger, LabKeeper, boards).

## Decisions
- Content-only change: project markdown and `data/projects.json`. No template,
  CSS or JS change, so the Fleet web-UI route (RULES §10) was not triggered.
- Facts come only from the paper abstracts in `data/publications.json`, the
  experience dates in `data/about.json`, and the READMEs of the instrument and
  analysis repositories. No personal narrative was invented; the owner may add
  his own story to these pages later.
- Private repositories (tclogger, labkeeper, labkeeper-boards, plasmatrace,
  pihti-log, lab-cli) are described in prose but not linked. Public ones
  (ControlUnit, fulcheranalyzer, echelle_spectra) are linked; both Zenodo DOIs
  were checked to resolve.
- Slugs were kept (URL stability); only visible titles changed
  (`Fulcher-α Emission Analyzer`, `Carbon Impurity Flow in LHD`,
  `Echelle Spectrometer Image Processing`).

## Papers check
- All 46 entries match the paperlib own-works shelf (`#_My`). Not on the site,
  correctly: a 2016 NF manuscript marked rejected, and a 2022 JQSRT
  corrigendum.
- **Correction (same day):** the owner's Google Scholar profile showed a
  published paper missing from both the site and `#_My`: Oshima et al.,
  Physics of Plasmas 33(10), 102503 (2026), doi:10.1063/5.0346396. Added to
  `data/publications.json` and `data/mypapers.bib` from Crossref metadata.
  Lesson: paperlib's own-works shelf is not a complete list of co-authored
  papers; check Scholar or Crossref before calling the list current.
- `data/mypapers.bib` (published as the BibTeX download) also lacked the 2025
  RSI paper; added. Bib and JSON now carry the same DOIs.
- Scholar also lists two 2023 meeting abstracts (JPS annual meeting, DCN27)
  that are not journal papers; left off Publications.
- arXiv 2103.04463: site carries the current v2 title; no journal version yet.
- **Crossref sweep (owner-approved search by name):** name-only queries are
  noisy and ranked, so the sweep combined (a) "Kuzmin" paired with each regular
  co-author, (b) topic-filtered queries, and (c) a full cursor-paged pass over
  all 2,350 "Kuzmin" records published since June 2023. Since mid-2023, every
  A. Kuzmin record with a plasma co-author is now on the site. Before that,
  three VANT papers (Problems of Atomic Science and Technology, Ser.
  Thermonuclear Fusion, 2009 x2 and 2010) were missing; added to JSON and bib,
  linked from the Tore Supra, oxygen-effect and oxygen-removal projects, with
  `VANT` added to the builder's venue abbreviations. Not added: a 2017 PFR
  erratum and the 2022 JQSRT corrigendum. Crossref does not index the arXiv
  preprint or the 2015 JNM particle-balance paper under the name, so the sweep
  is strong evidence, not proof, for pre-2023 years.
- Other newer item: the PSI-2026 BH-divertor paper, under review at Nuclear
  Materials and Energy (JNME-D-26-00222R1, round-2 revision due 2026-12-20).
  Not added: the site lists published work only.
- Conferences page runs through PSI-27 (May 2026). Domestic and workshop talks
  (JPS, Purakaku, MRS-J, AAPPS, 2026-05-25 workshop) are not listed; left as is.

## Changed
- Rewrote `projects/quest-permeation-experiments/`,
  `carbon-impurity-flow-lhd/`, `hydrogen-molecule-spectroscopy/`,
  `fulcher-alpha-analizer/`, `echelle-spectrometer-gui/` with period, lab,
  links and sectioned bodies.
- `plasma-device-control-unit/`: current capabilities (plasma-current PID live
  since April 2026, read-only web view, LAN supply recording) and a new
  "continuation" section on the ESP32 box family, LabKeeper and the boards.
- `data/projects.json`: QUEST now links 11 papers, carbon flow 5, Fulcher
  analyzer 2; refreshed summaries.
- Typos fixed in `wc-film-growth-model` and `cell-adhesion-study`.

## State
- `cvsite build` passes. Local href/src/anchor check over all of `dist/`: one
  broken link, pre-existing — About's Kyoto entry links
  `projects.html#hydrogen-gettering` ("Hydrogen Getter Films"), a project that
  does not exist.
- QUEST and Control Unit pages viewed in the in-app browser at desktop width.
- Committed on `dev`. Not merged to `master`, not pushed; the mirror is not
  refreshed.

## Found, not fixed
- The experience duration badges ("7y 7m") are computed at build time with
  `date.today()` (`experience_duration` in `src/cvsite/builder.py`), so they
  freeze at the last deploy. Fix options: recompute in the About runtime JS
  from a `data-start` attribute, or a scheduled rebuild.

## Bug scan (subagent, read-only, 2026-12-13)
No build warnings and no console errors on 19 pages at 1280 and 375 px. Ranked
findings, none fixed yet:
1. `projects/hydrogen-retention-tore-supra/index.md:22`: a `###` heading and a
   paragraph render as table rows (no blank line after the table). Live on
   both sites.
2. About: the "Hydrogen Getter Films" link points at a missing project.
3. Bib drift: fixed today for DOIs; Featured/Corresponding flags still differ
   for about 15 entries, and re-running `scripts/bib2json.py` would wipe
   JSON-only fields.
4. Printing About leaves Experience invisible (scroll-reveal opacity).
5. Hidden "Back to top" button and closed mobile menu still take Tab stops.
6. Gallery lightbox sits under the header (z-index 2000 vs 9999); thumbnails
   not keyboard-reachable.
7. Mobile Details drawer does not trap or return focus.
8. Experience durations freeze at build time.
9. Data glitches: raw `Br{\'e}mond`, "arXive", "Physics of Plasma", article
   numbers lost leading zeros, mixed author name formats, conference typos.
10. 14 images lack entries in `image-sizes.json`; 5 unreferenced images ship.
11. Unmatched related DOIs are skipped silently; `#anchor` links in project
    markdown would resolve against `<base href="/">`.
12. No description/OG tags on publications and project pages; no `<main>` on
    three pages; unused Google font import.
Mirror drift: only `a7f2c0d` (publication filter CSS) is not in the mirror.

## Top bug fixes (owner: "Fix top bugs first")
Fleet web-UI law read in full first (RULES §10, `WEBUI.md`,
`WEBUI-COOKBOOK.md`): the print, durations and lightbox fixes touch the UI.
- Tore Supra: blank line after the table; the `###` heading renders and joins
  the outline.
- About: removed the dead "Hydrogen Getter Films" link from `about.json`.
- Durations: the template writes `data-start`/`data-end`; the About runtime
  recounts open-ended entries at load, keeping the built value as fallback.
  Proven in the live DOM by re-running the counter with the clock set to
  July 2027 ("8y 7m"; closed entries unchanged).
- Print: the scroll-reveal fade is now `screen`-only. A headless Chrome
  print-to-PDF of About, rendered to an image, showed all six Experience
  entries. The same render showed a second, unreported defect: the fixed
  header repeated on page 2 over the first entry. Fixed with a print rule
  (header printed once, at the top of page 1; back-to-top hidden), re-printed
  and re-checked.
- Lightbox: z-index 10030, above the header (9999) and the Details drawer
  (10020); prev/next buttons labelled. At 740x360 the image top hits the
  image, not the header; Escape and backdrop click still close.

Perimeter Walk (scratch `cvsite serve` on 8790; no lab service exists for this
site): all local links on the changed pages return 200; outline anchors land
below the 64px header; project rails read 72px at 0/25/50/75/100% scroll at
1280x1000 and 1280x700; at 700px the left project list scrolls inside its
own rail (law-compliant) with the last project reachable; Back, Forward and
reload on a deep link restore the page. Not walked: Firefox/Safari, touch,
screen readers.

## Next
- paperlib's `#_My` shelf lacks the 2026 PoP paper (PDF not available here).
- Owner review of the new texts; merge `dev` to `master` and push when
  approved, then refresh the `queezz.github.io` mirror.
- Possible new project card: BH emission in LHD during boron powder injection
  (APiP 2025, PSI 2026, NME paper under review).
