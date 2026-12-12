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

## Next
- paperlib's `#_My` shelf lacks the 2026 PoP paper (PDF not available here).
- Owner review of the new texts; merge `dev` to `master` and push when
  approved, then refresh the `queezz.github.io` mirror.
- Possible new project card: BH emission in LHD during boron powder injection
  (APiP 2025, PSI 2026, NME paper under review).
