# 258: Dashboard: the studies of 246c to 255c, by growth, and a slot for the planned full runs

- **Status:** done; retired 2026-12-04 (merged by agent 6 earlier; nine study tabs by growth, full-run slot works with runs 2 to 5, 21 glossary entries)
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 230c, 232c, 242c (the dashboard), 246c to 255c (data), 235c, 244c
- **Read:** `results/dashboard/build.py`, `report.md` and `glossary.json`; every `report.md` and csv under `results/phase-two/`, `results/reinvest/`, `results/index-sensitivity/`, `results/council-rule/`, `results/gap/`, `results/double-count/`, `results/headline-cases/`, `results/headline-corrected/`, `results/council-two/`, `results/council-corrected/`, `results/l-diagnostics/`, `results/wealth-growth/`, `results/boundary/`; `research/notes/OA-20261202-01b-dashboard-v2-visualisation-review.md`

## Goal
The author wants the appropriate data from the recent studies on the dashboard, labelled by what they mean, and a place for the planned full runs (the set that follows the robustness and stall briefs; it will use `results/final-run/` records and the 10,000-path split runs) so they show up without a rebuild of the page design.

## Design
1. **Growth is the axis.** Every study is shown by realised growth of payer wealth over GDP (0, 0.4 to 0.5, 1.1, 1.5 to 1.6, 2.1%), not by the reinvestment share s; where a study used the 247c share (246c to 253c), show the realised growth beside it and a note that s of 50 and 85 stand for about 0.4 to 0.5% and 1.5 to 1.6% (254c).
2. **Views to add (a tab per group, small multiples, readable on a phone):** (a) the boundary by growth and reading (net financial and pension, all classes) with intervals, years to replace a tax; (b) success and fund failure against x by case; (c) the council 2 by 2 and the council cases with delivered replacement beside every success figure, the adverse scenarios; (d) phase two (246c): the six only, half pace, gate; replaced share of the nine over time; (e) the schedule index cases (248c) and receipts as % of GDP; (f) the L drain diagnostics (244c); (g) the double-counting map from s to growth (254c); (h) the class decomposition of the 237c to 247c gap (252c). Reuse the existing figures where they exist; do not copy a number by hand; read the csv.
3. **Full-run slot:** the page lists every `results/final-run/*/outputs.json` (run 4 and run 5 now), lets the reader pick one or two and shows them side by side (headline cells and the five points), flags a run that is not a baseline, and shows the validator result and sha256 from its record. A new run needs only a new folder, no code change.
4. **Glossary and caveats:** every new measure gets a glossary entry (P14a to P14d, delivered replacement phi6, reversals, G1 to G5, A1 to A4, the two readings); the page header says the household arm is approximate and that results that rest on 200 paths or one seed are marked so.
5. **Size and speed:** keep the page loading in under about 5 seconds on a phone; if the data pass about 12 MB, put the large series in separate JSON files loaded on demand (the artifact folder allows that) and say so. The size rule for the repo (250c) is not decided: do not commit rebuildable large files; commit the build script and small inputs.
6. Look at the finished page in a browser (headless screenshots at desktop and phone width, light and dark) before you hand it in.
No model code changes; no new runs (a missing number is listed as missing, with the brief that will supply it).

## Touches
`results/dashboard/` (build.py, glossary.json, report.md, the page and any data files). Nothing under `model/`.

## Acceptance criteria
- Each study listed above appears with its headline view, labelled by growth.
- The full-run slot works with run 4 and run 5 and picks up a new folder without code change (show with a dummy folder removed afterwards).
- Glossary entries for every new term; phone and desktop screenshots checked.
- Numbers on the page equal the csv (a check in the build that reads both).

## Out of scope
Running studies; the register or `outputs.yml`; papers; the repo size decision.

## Report back
Change report as in `AGENTS.md`.


## Implementation notes
Change report
- Task: brief 258c, the dashboard: the studies of 246c to 255c by realised growth, and a slot for the full runs.
- Files changed (all under `results/dashboard/`): `studies.py` (new: the data of the study tabs, read from the csv, with a check that every cell equals its csv, and the full-run listing), `studies.js` (new: the nine tabs, inlined into the page), `build.py` (inlines `studies.js`, builds and verifies `data.studies`, `--no-studies`), `index.html` (rebuilt; nav, header and render hooks, CSS, STUDIES markers), `glossary.json` (+21 entries), `check_headless.py` (new checks), `report.md` (258c section), `screenshots/258c-*` (21 files). Outside `Touches`: `project/lane-plan.html` (regenerated because the brief's Status is now `review`; one line) and the brief file itself (Status, this report).
- What is different now: nine new tabs (Boundary by growth, Success and failure, Council, Phase two, Index and receipts, Reserve drain, Growth map, Class gap, Full runs), every study placed by realised growth, never by "50% or 85% reinvested"; the Full runs tab lists every `results/final-run/*/outputs.json` (four now) and flags a run that is not a baseline, with validator result and sha256 from its record, the five points and the headline cells of one or two runs side by side.
- New or changed interfaces: `build.py` builds the studies by default (`--no-studies` leaves them out); `build()` takes `study=`; the rebuild command is in `report.md`. Nothing under `model/`.
- Acceptance criteria: MET. (1) each study appears with its headline view labelled by growth: 246c phase two, 247c, 248c, 249c, 252c, 253c, 254c, 255c, 244c, 237c, the headline runs; (2) the slot works with run 4 and run 5 (and runs 2 and 3) and picked up a dummy folder `9999-dummy-run` with no code change (listed, flagged "not listed in the README"; folder removed); (3) 21 glossary entries added; phone (390 px) and desktop (1,300 px) screenshots, light and dark, looked at; (4) the build reads every table back from its csv (19,240 cells equal) and the headless check compares every table number on screen with the csv and every Full runs number with the run's file: 0 failures.
- Deviations from the brief: the replaced share of the nine taxes year by year (view d) is not shown: 246c saved end values and years to 0.5 and 0.9 only, and no brief supplies the series (listed on the tab). A3 and A4 (256c) have glossary entries but no data yet. No pytest added: `tests/` is outside `Touches`.
- Risks / follow-ups: the 253c council figures are one seed of 200 paths (marked directional). The growth labels of the 253c runs are the 254c estimate, not measured in that run. The 247c-based rows (realised 1.08% and 2.14%) are shown by their measured growth and kept apart from the corrected 1.1% and 2.1% rows. When 256c and the planned full runs land, rebuild the page; a new run folder needs the README row for its baseline status, else it shows "not listed".
- Instruction friction: none.
- Verification: `python -I results/dashboard/build.py ...` (studies verified, glossary check passes); `python -I results/dashboard/check_headless.py` (all checks passed, 0 failures); the two document checks below. No test was run locally (AGENTS.md Tests rule 2); `standard-checks` runs on the pull request.
- Overview sections likely needing an update: the dashboard line (21 views; the studies and the full-run slot).
- Commit / branch: branch `brief/258-dashboard-growth`.
