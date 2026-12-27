# 524: Can the chart and the 3D explorer read 508c's results

- **Status:** done; PR 342 merged and retired 2026-12-27
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** 508c's driver (`code/508-new-design`, `results/508c-new-design/run.py`)
- **Read:** `results/230c-dashboard/explorer.py`; `results/464c-3d-explorer/explorer.py`, `explorer_page.js`; `results/442c-run11/export/manifest.json`; `results/508c-new-design/run.py`; `results/488c-confirmation/run.py`, `rows.csv`, `manifest.json`; `project/charts/README.md`

## Goal
Say what stops each view loading 508c's results, and what 525c should change.

## Known on 2026-12-27 (guru, from the files)
- The 3D explorer reads the 442c export: it needs `arm`, `window_arm`, `pace_x`, `fund_return`, `levy` and `death_phases` as columns, one row a cell and seed. 488c's `rows.csv`, whose format 508c follows, has none of these names.
- The line chart (`230c-dashboard/explorer.html`) reads fixed lever and outcome columns from 385c and 397c; 488c's rows have none of its breach, tier or completion columns.
- 508c's driver adds `arm508`, `variant` and `reserve_s` to 488c's columns, so each cell's inputs can be worked out from the names. Its core runs started on 2026-12-27; the central and tail runs had not.

## Design
1. For each view: every column it needs, against what 508c will write (its driver if pushed, else 488c's): present, renamed, derivable, or missing.
2. Whether 385c's definitions of breach and the tiers still mean the same under the council design (tier 1 and 2 paths, 480c). If not, propose what to show.
3. Name anything missing that cannot be rebuilt from 508c's saved files (percentile series do not give per-path shares), and what a rerun of it would cost. Report this first, while the central and tail runs may still be unstarted. Do not stop or change 508c's runs; the author decides.
4. Propose the mapping: one export step feeding both views, the lever and outcome names, how the three arms and the one-lever cells are selected.
5. Check the views can stay one self-contained page each at 508c's size.

## Touches
`results/524c-explorer-inputs/`. No change to the views, the model or 508c's files.

## Stages and session budget
One stage: report, pull request.

## Acceptance criteria
The column table for both views; the missing items; a plan 525c can follow without new decisions, with any question for the author listed.

## Checks to run
`standard-checks` on the pull request.

## Out of scope
Fixing; 464c's walk-through and boundary surface (on hold); the papers' figures.

## Open questions
None.
