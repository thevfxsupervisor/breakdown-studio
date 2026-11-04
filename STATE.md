# STATE, breakdown-studio

**Read this first.** Last updated 2026-11-04 (groom branch `groom-2026-11-04`, not yet merged).

## Status: SHIPPED and public

Repo public, v1.0.0 Windows release published (2026-07-14), landing page live at
https://thevfxsupervisor.com/breakdown-studio/. Engineering is complete; the remaining work is
distribution and Geoff-gated decisions. Last functional commits on `main`: 2026-08-14 and 2026-09-17
(canonical tag on the landing page).

## Current

- Tests: 494 assertions across 9 suites, all passing. Run `python tests/run_all.py`; it needs
  Pillow and numpy installed (the worker requirements).
- The 98% OCR agreement and ~95% matcher figures were measured against a real production's verified
  data that is not shipped with this repo. They are qualified as such in README and on the page.
- No CI runs the tests; the only workflow is the Pages deploy.

## This groom (2026-11-04, branch `groom-2026-11-04`, awaiting Geoff's review and merge)

- CLAUDE.md: removed the real slate list and the numbering-scheme sentence; removed a personal path.
- tests/test_match.py: fixtures now use an invented slate.
- Test count corrected from 498 to 494 in README, CLAUDE.md and the landing page; added
  `tests/run_all.py`.
- Added the "not reproducible from this repo" qualifier to the accuracy claims.

## Open items (all Geoff's decision unless noted)

1. **Git history rewrite.** Earlier commits (and the `gh-pages` branch) still contain real production
   slates, takes, timecodes and notes in the old demo data block. Options: filter-repo plus force-push
   (breaks clones and the v1.0.0 tag SHA) or accept and record the residual risk. **DECIDED
   2026-11-04 (Geoff): leave history alone, residual risk accepted.** No show or client name appears
   anywhere, so the numbers cannot be tied to a show without outside knowledge. Do not rewrite.
2. **`gh-pages` branch** is stale and vestigial (Pages deploys from the Actions workflow on `main`,
   but the Pages source field still reads `gh-pages`). Deleting it needs Geoff's OK; it does not
   remove the history issue because `main` holds the same commits.
3. **Visual leak pass** over the binary assets: screenshots, both launch reels, the demo reel and the
   release zip. Not yet looked at.
4. **CI test job** (ubuntu and windows). Also settles whether macOS/Linux works; until then
   non-Windows platforms are unproven, including the packaged build.
5. Dependency pins are floors only; freeze a tested set.
6. GitHub repo description has a missing space; fixing it is a repo-settings change for Geoff.
7. Distribution is the real gap, not engineering.

## Do not re-derive

The long history of this project is in the `windows` seat's memory store under
`project_breakdown_studio`; treat it as an archive. This file is current state.
