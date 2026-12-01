# 221: The household headline run carries market risk

- **Status:** author; scope question below (market returns only, or GDP growth too); not started
- **Agent:** none
- **Needs:** none
- **Asks:** should the household headline run add market returns only, or GDP growth paths too (guru: market returns only, GDP growth later as a labelled comparator)
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-01
- **Depends on:** 214c (finding), 121c (the `paths` option)
- **Read:** `results/household-refunds/report.md`; `model-specs/household-arm-paths.md`; `model/model_v3/runner/arm.py` (the `paths` option, `mu`); `model/model_v3/run.py`; `project/decisions.md` entry "214c finding and ruling"; `project/brief-suggestions.md` entry on identity I1

## Goal
Author, 2026-12-01: the steady growth assumption is useful for modelling but not realistic, and S must be stress tested. The headline household run (`run.py --arm household`) therefore carries market risk, so the fund pays refunds and S is drawn. Today it runs fixed class gains: no refund at any grid point, S never drawn (214c).

## Design
**Blocker to clear first (found by 209c, 2026-11-30; guru, 2026-12-01).** With `paths` on, one grid walk stops on identity I1 (tau_0 0.04, tau_m 0.9, k_ln 2, ratio 0.25, 200 paths, tornado stream, median saving, mid regime; switches off; 50 paths pass). The headline cannot move to `paths` while a grid point raises: reproduce it, find the cause and report before changing the default. Never loosen the identity.
Turn the arm's `paths` option on in the headline run (per-path market returns, loading 1, property and physical fixed; `household-arm-paths.md`). The fixed-gains run stays available as a labelled comparator ("no refunds"). The headline outputs change, so this is not byte-identical: name every output, table and figure that moves, re-pin the tripwire and fixtures, and report the old and new headline numbers side by side.
- **Open for the author:** market returns only (what `paths` carries now), or also the GDP growth process (`gdp_paths`, `household-arm-paths.md` rule on real GDP growth per head)? The author's words, "steady growth", may mean either. Until answered, the brief stays `author`.
- Cost: per-path evaluation runs more work than fixed gains. Report run time against the quick and rough budgets and the ledger; do not raise a budget without the guru.
- Run size: the rough size's 20 paths is enough for the headline numbers only if the report shows the spread; say so.

## Touches
To be fixed by the guru once the scope is answered (expected `model/model_v3/run.py`, `runner/arm.py`, the manifest, tests, the tripwire pins, `results/household-headline/`).

## Acceptance criteria
To be written with the scope. At least: headline household run reports refunds and S draws; the comparator run reproduces today's numbers byte for byte; every moved output named.

## Checks to run
The tests of the files changed and the pre-merge CI run (`AGENTS.md` Tests); the two comparisons above.

## Out of scope
The waterfall wiring (216c); any change to the fund rule.

## Open questions
The scope question above.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** draft
<!-- progress:end -->
