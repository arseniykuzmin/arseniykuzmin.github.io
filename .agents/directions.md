# Directions - CV site cleanup

Forward-looking map: current state, decisions, and next work. Completed
milestones are in [`CHANGELOG.md`](CHANGELOG.md); detailed session records are
in [`log/`](log/); background archaeology is in
[`CV_SITE_ARCHAEOLOGY_2026-07-02.md`](CV_SITE_ARCHAEOLOGY_2026-07-02.md).

## TL;DR
The CV site now has a custom Jinja2 static build packaged as `cvsite`.
Generated output is ignored and rebuilt into `dist/`. The old runtime-JS pages
have been retired locally, static root assets moved into `static/`, and active
agent notes now live in this repo.

Shipped and live on both `arseniykuzmin.github.io` and `queezz.github.io`:
the Jinja2 build, accessible top nav + mobile hamburger, project-detail rails
with a build-time "On this page" outline, softened dark mode,
Publications/Conferences card lists with live filters, a tighter About page,
the QUEST/PSI publications, a populated Control Unit project, polished
publication/conference listing alignment, a mobile project Details drawer, and
the navbar initialization flash fix, compact publication-card role/filter
pills, project-to-publication card links, a first WebP image pass, and
system-following theme initialization. Since 2026-12-13 also live: the PIHTI project,
the filled-in publication-backed project pages, four newly found papers and
the top bug-scan fixes.

Live since 2026-12-13 as well: the Papers-page Highlights view (ten paper
cards with composed figures) and the ADC breakout caption fix.
Also live: the Projects page grouped by place, newest first, with a period
on every project (set `place` in `data/projects.json` and `period:` in the
project's front matter for new projects). To add a card: add
the figures and a line to `CARDS` in `local/paper-highlights/make_cards.py`,
run it, then add an entry to `data/paper-highlights.json` (DOI, image, alt,
era, project, takeaway). Keep unpublished papers (BN, oxygen, BH) off until
they are public; BN can go in once it is on arXiv.

## Confirmed decisions
- **Source of truth:** `arseniykuzmin.github.io`.
- **Build system:** custom Jinja2 static generator, exposed through `cvsite`.
- **Deployment:** `arseniykuzmin.github.io` builds and deploys from `master`
  via GitHub Actions. `queezz.github.io` was manually refreshed from the
  generated `dist/` output in the sibling `cvpage` checkout.
- **URLs:** keep CV live at both `arseniykuzmin.github.io` and
  `queezz.github.io`.
- **Blog:** Chirpy is not part of the CV cleanup. It remains parked for a
  possible future blog.
- **Commits:** no `Co-Authored-By`; agent commits end with an `agent:` line
  naming the model (e.g. `agent: claude opus 4.8`).
- **Push rule:** do not push before local testing and explicit user approval.

## Current state
- Work branch: `dev`. `master` now holds the shipped build and deploys via the
  GitHub Pages Action on every push.
- Deployment reminder: pushing `dev` alone does not update the live site. For
  user-visible fixes, fast-forward `master` to `dev` and push `master`; then
  allow the Pages Action a short time to finish.
- The `cvsite` Jinja2 build is live on both public URLs.
- Active `.agents/` notes are in this repo.
- Historical/unpushed `.agents` notes still exist in sibling `cvpage`.
- `cv.code-workspace` has a pre-existing local edit; leave it out of commits
  unless the user explicitly asks.
- Preferred local commands:
  - `cvsite build`
  - `cvsite serve`
  - `cvsite serve --port 9000`
  - `cvsite serve --no-build`
- Build venv: `$env:USERPROFILE\.venvs\cvsite`.
- Verification venv setup: `python -m pip install -r requirements.txt` installs
  `cvsite` plus Ruff for `python -m ruff check .`.

## Technical notes
- `dist/` is generated output and must stay ignored.
- Generated HTML uses `<base href="/">`, so local preview must serve `dist/` as
  the web root.
- `build.py` is only a compatibility wrapper; the real implementation is under
  `src/cvsite/`.
- On Windows, an active preview server can hold handles under `dist/`; stop the
  server before manually rebuilding. `cvsite serve` builds before serving.
- The managed Codex shell has restricted network and filesystem permissions by
  design. If a required command fails with symptoms such as blocked PyPI access,
  `WinError 10013`, denied writes outside the workspace, or other sandbox-like
  permission errors, rerun the same command with the tool's escalation mechanism
  and a concise justification. Do not spend time inventing alternate local
  workarounds for commands that should simply be approved.
- In the managed agent shell, detached PowerShell jobs and `Start-Process`
  output redirection can exit early or fail because of environment/stdio quirks.
  For browser verification, prefer either running `cvsite serve --no-build` in a
  long-lived foreground session, or serving `dist/` from the browser automation
  runtime and stopping that temporary server after screenshots/checks.
- Root deployment metadata `.nojekyll` stays at repo root and is copied to
  `dist/`; media assets belong under `static/`, `img/`, or project folders.
- Project pages should not grow manuscript-style `References` sections unless
  the user explicitly asks for formal bibliography prose. Put publication
  relationships in `data/projects.json` via `relatedPublicationDois`; use
  `relatedPublicationLabels` / `relatedPublicationNotes` for human wording in
  project rails and the mobile Details drawer. Full citation metadata and DOI
  links belong on `publications.html` publication cards.
- Scientific PNGs should stand on their own. If a figure has floating labels,
  transparent regions, or dark text, prepare the image asset so it remains
  readable on the site background; do not add a global white canvas behind all
  project/gallery images.
- Gallery captions and other front-matter values are plain YAML scalars:
  a `: ` inside one breaks the build. Reword with a comma or dash, or quote
  the value.

## Next work

### 1. Optional automated mirror
The `queezz.github.io` mirror is live after a manual refresh from `dist/`.
If automatic mirroring is wanted later, extend the Action to publish `dist/` to
`queezz/queezz.github.io`. Because the repos are under different accounts, this
needs a cross-repo deploy token or deploy key stored as a repo secret.

### 2. Performance and visual regularity
- Broaden image optimization beyond the first generated WebP pass; consider
  AVIF and richer `srcset` where it is worth the extra build complexity.
- Dedupe images duplicated across `img/` and `projects/<slug>/`.
- Consolidate stylesheets and introduce shared CSS variables.
- Continue regularizing section spacing, figure spacing, card layout, and type
  scale.

### 3. Project content details
- Publication-backed pages were filled in on 2026-12-13 (see the log). Still
  thin: `wc-film-growth-model`, `cell-adhesion-study`; still without period or
  lab: the MEPhI-era projects.
- Candidate new card: BH emission in LHD during boron powder injection, once
  the NME paper is accepted.
- PIHTI page added 2026-12-13 (see `log/2026-12-13-pihti-page-and-current-box.md`).
  When the BN (B-N-O film) paper is on arXiv, add it to publications, link it
  from `pihti-setup`, and consider its setup figures for the gallery. Keep
  unpublished numbers off the page until each paper is public.

### 4. Bug-scan fixes
- Twelve ranked findings from the 2026-12-13 scan are listed in
  `log/2026-12-13-project-writeups-and-papers-check.md`. Fixed 2026-12-13:
  1, 2, 4, the lightbox stacking half of 6, and 8. Still open: 3 (bib flags
  and `bib2json.py` overwrite risk), 5, the keyboard half of 6, 7, 9-12.
  Several touch the web UI, so the Fleet UI route applies to them.



## Open user decisions
- Whether to retire, archive, or leave the historical `.agents` copy in
  `cvpage`.
- Whether to automate the `queezz.github.io` mirror with a cross-repo deploy
  token/secret, or keep refreshing it manually from the local `cvpage` checkout.
- Whether the future blog stays on `queezz.github.io` or moves elsewhere.
