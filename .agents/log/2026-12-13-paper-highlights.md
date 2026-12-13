# 2026-12-13 - Papers-page Highlights view, ADC caption fix

## What was asked
The owner liked the paper list but wanted paper cards with graphical
abstracts for selected papers: the list kept as is, the cards a separate,
easy-to-switch view. PhD work (Begrambekov and Airapetov papers) included,
figures already on the site reused, and the pictures made for the site rather
than in journal format.

## What was built (6dfda02)
- Publications page: a List | Highlights switch. List stays the default;
  `?view=highlights` opens the cards. A link to a paper's anchor switches
  back to the list and highlights the paper.
- Ten cards from `data/paper-highlights.json` (DOI, image, alt, era tag,
  project slug, one-line finding written from the abstract): FED 2023,
  NME 2021, NME 2018, NME 2017, Vacuum 2016, JNM 2015, JNM 2013, JNM 2011
  (PhD), JNM 2009 (PhD), VANT 2009 Tore Supra (master's).
- Pictures in `img/papers/`, two layouts each: side by side (1600x1000,
  desktop) and stacked `-tall` (1000 wide, phones, chosen by
  `<source media>`). The builder makes WebP copies for the card and for the
  enlarged view. Plot cards are 256-colour PNGs, photo cards JPEG.
- The composing script and its source figures are in the ignored
  `local/paper-highlights/`. Figures came from the owner's PDFs in the paper
  archive's own-works shelf; FED 2023 figures are vector and were rendered
  from page regions.
- Control Unit page (471dd16): the September 2025 board photo is the ADC
  breakout behind the BNC panel (KiCad project `panel-bncs`, rev 1), not the
  PiHat breakout.

## Decisions
- The first phone test showed side-by-side figures too small to read, and
  enlarging did not help in portrait; hence the stacked phone layout.
- PoP 2024 left out of the first set (vector figures; needs its own crop).
- Unpublished papers (BN, oxygen, BH) stay off until public.

## Checks
- `cvsite build` and `ruff check .` clean.
- Local build at 375x812 and 1280x900, dark and light: 20 images load, the
  switch, the list link and the enlarged view work, no console errors.
- All 20 new images carry no EXIF or text chunks.

## Published (owner approved, 2026-12-13)
- Source: `master` fast-forwarded to `dev` and pushed (fbb27f5..6dfda02).
- Mirror: fresh build of 6dfda02 copied into `cvpage` (60 new, 21 changed
  files, none stale), committed as 4b98079 and pushed (f1f56bc..4b98079);
  its old `.agents` edits left unstaged.
- Checked on both live sites with curl: ten highlight cards and the switch on
  Publications, card and enlarged images served, the ADC caption, the new CSS.
  Not checked by eye on the live sites.

## Later: Projects page sorted by place and date (b6cf75a)
- Owner chose date order. Projects are grouped by place
  (`data/project-places.json`, `place` in `data/projects.json`), ongoing
  first by start year, then finished by end year; cards show the period and
  project-page rails follow the same order.
- Periods added. Owner-given: boron powder starts with the ITPA DivSOL
  meeting (Uji, 26-29 Feb 2024); cell adhesion was COVID-era, dated
  2021-2022 from the BioShake CAD (June-Dec 2021) and a June 2022 prototype
  note. Inferred: Tore Supra 2007-2009 (2007 contract folder, 2009 papers),
  oxygen removal 2009-2011, oxygen effect 2009-2012, deposition device and
  WC model 2011-2012, X-ray filter 2012-2013. The owner may still correct
  the inferred ones.
- Published (owner approved): source pushed 6dfda02..b6cf75a; mirror
  committed as 455c214 and pushed 4b98079..455c214 (21 changed files). Both live sites serve the five place sections, 16 cards, and the
  re-ordered rails (checked with curl).

## Next
- Owner review of the card findings and era tags.
- Possible cards: PoP 2024, BN once on arXiv.
- Data bug: the JPConf 2014 entry carries the 2011 glow-discharge abstract.
