# 373: Rebuild the results dashboard around the failure points

- **Status:** ready (priority set by the author and the guru, 2026-12-12): S3, after 382c S2 if its definitions are ruled
- **Agent:** 4
- **Needs:** ~382c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 ("more isn't always better, happy to lose unimportant views and condense graphs around the failure points")
- **Depends on:** 359c (done), 361c (done), 366c (done), 288c (for S3 only)
- **Read:** `results/dashboard/build.py`, `results/dashboard/report.md`, `.github/workflows/council-scenario-dashboard.yml`, `tests/project/tools/test_dashboard_build.py`; `results/council-scenario/pace_map_tranche.csv` and `pace-map-tranche.md`; `results/council-scenario/fund_check_tranche.csv`; `results/headline/predictions.md`; `project/inbox/from-openai/OA-20261202-01b-*` (in research/notes), `OA-20261211-01-*`

## Goal
The dashboard still shows the household-arm screening (448 points, 200 paths, E0..E3), 26 study tabs and a 12 MB page. None of the council results of the last two weeks is on it. Replace it with about six views that show where and how the mechanism fails, as magnitudes, not a pass line. Fewer views is the aim; a view that does not show a failure point does not stay.

## Design
The page stays one self-contained static file built by `build.py` from committed csv (no model, no network, same input gives the same bytes). The workflow and the test keep their shape.

Views (a situation toggle (a)/(b) on all; the reference point x 10, N 1 marked):
1. **Map:** heatmap, political failure share by pace x (5, 10, 20, 30) and net levy N (1, 2, 3); hover shows six and nine median completion years, "never" shares, fund failure flag, borrowing (gov draw), peak claim.
2. **Completion:** cumulative share of paths completed (six and nine) by calendar year from launch, for a chosen cell. Failure is read as the part that never completes.
3. **Shortfall:** first breach, largest gap, expected shortfall (`shortfall_fan.csv`). S3.
4. **Fund and borrowing:** S and L as % of GDP, years 1 to 100 by default, 300 as a toggle labelled mechanical extrapolation; borrowing measured and never shown as revenue; the fund failure flag beside the borrowing figure (the flag trips at 1e-9). 
5. **Cap and levers:** the `fund_cap` rows from 360c and 361c (`replace`, `replace_safe`, `rebate`), each labelled with its finding ("cap fails at every setting tested" for the replace rows); S3 adds the lever ribbons (P10 to P90) around the reference point.
6. **Assumptions:** each ledger item with its measured size and direction (N10 payer loss, N22 tail ceiling and the others in `results/ledger-sizes/`), "not measured" where not, no direction beyond a measured difference. S3 adds the 288c numbers.

Delete: the 26 study tabs, the household-arm views (Boundary, Replacement time, Failure shares, Fill year, Effect of a setting, Refund cover, Tax mix, Points), Headline run and All outputs, `glossary.json` entries no longer used, and the studies code in `build.py`. Old reports stay in git history; each study's finding is already in `project/decisions.md`. Keep a glossary only for terms still on the page. Light and dark, phone width, keyboard focus, plain names with the code on hover, as before.

## Stages
- S1: delete the old views and studies; the page builds and the test and workflow pass on the reduced page
- S2: views 1, 2, 4, 5 and 6 on the 359c, 360c, 361c and 366c data (the rows that exist now); views 3 and the lever ribbons show "needs 288c"
- S3: after 288c: view 3 from `shortfall_fan.csv`, completion from `completion.csv` at the 32 cases, the lever ribbons, the predictions held or failed beside the map

## Touches
`results/dashboard/` (build.py, index.html, glossary.json, report.md, screenshots), `tests/project/tools/test_dashboard_build.py`, the dashboard workflow, `project/STATUS.md` (link line only).

## Acceptance criteria
- Every number on the page equals its csv cell (a test compares them); no number is typed into the page code.
- No view of the household arm or a study tab remains; a test searches the page text for the deleted view names.
- Page size under 1 MB at S2; the test file runs in seconds.
- Headless check: both colour schemes, phone and desktop, every view, no console error; screenshots in `results/dashboard/screenshots/`.
- The page says what the numbers are (a map of the space, not a forecast; effects not estimated).

## Checks to run
`python -I results/dashboard/build.py ... --check` as the workflow does, `pytest tests/project/tools/test_dashboard_build.py`, `python3 project/tools/check_agent_docs.py`.

## Out of scope
Any model change; an interactive explorer (374c); new runs.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 (the old views, studies, screenshots, studies code and the old glossary deleted) and S2: a new `build.py` (csv and json in, 6 views), page template, glossary (18 terms), test file, headless check, the workflow (builds, diffs, pytest, headless, screenshots artifact). Page 114 KB. The first check run failed only on number formatting (0 against 0.0 in the headless comparison); fixed; the second run 48857791696 is green (build and diff, test file, headless check at desktop and phone, light and dark, both situations) and `standard-checks` 48857802931 is green, both read.
- **Next:** S3 after 288c. The screenshots are the artifact of run 48857791696; someone with download access may commit them to `results/dashboard/screenshots/`.
- **Decisions:** view 6 reads the ledger (`assumptions-ledger.md`) and `sizes.json`, not `limitations.md` (PR 149 is not on main); views 2 and 4 use the percentiles and L at years 25, 100 and last because no committed file holds per-year completion or S and L for the tranche cells; the reference point's measured completion shares come from `sizes.json`.
- **Gotchas:** nothing was run in a browser locally (rule); only `build.py` ran, and `node` parsed the page script.
- **Resume:** the workflow run.
- **Not run:** nothing locally beyond `build.py`; the test file and headless check ran on Actions.
- **State:** hold
<!-- progress:end -->

## Change report

- **What changed:** `results/dashboard/` rebuilt (`build.py`, `index.html`, `glossary.json`, `check_headless.py`, `report.md`; `studies.py`, `studies.js` and 258c/282c screenshots deleted), `tests/project/tools/test_dashboard_build.py` rewritten, `.github/workflows/council-scenario-dashboard.yml` changed (new branch pattern, build, pytest, headless, screenshots artifact). Nothing under `model/`; no number, default or register row changed.
- **Result:** six views on the 359c, 361c, 366c data; page 114 KB (limit 1 MB); views 3 and the ribbons say "needs 288c".
- **Checks:** `check_agent_docs.py` and the lane plan check run locally (rc 0); `build.py` rebuilt the page; dashboard check 48857791696 green (the first, 48857080530, failed on 0 against 0.0 in the comparison, fixed); `standard-checks` 48857802931 green; the screenshots are the artifact `dashboard-shots-373c` of 48857791696 (download blocked here).
- **Deviations:** screenshots are not committed (artifact download is blocked); view 4 shows L at years 25, 100 and last, not yearly S and L; view 2 is drawn through percentiles except at the reference point (both for lack of committed per-year files); no `project/STATUS.md` edit (its link line already points at the page).
- **Outside Touches:** none beyond the workflow named in Touches.
- **Verdict:** NEEDS THE AUTHOR (acceptance not yet met: the headless check unread, screenshots not committed, S3 pending).
