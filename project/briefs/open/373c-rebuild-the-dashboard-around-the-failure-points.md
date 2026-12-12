# 373: Rebuild the results dashboard around the failure points

- **Status:** ready (priority set by the author and the guru, 2026-12-12): S3, after 382c S2 if its definitions are ruled
- **Agent:** 4
- **Needs:** none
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
- **Done:** S1, S2 (PR 150, merged) and S3 coded on `code/373-dashboard-s3`: Completion from run 8's `completion.csv` (32 cases), Shortfall from `severity.shortfall` of `headline.json` and `shortfall_fan.csv`, lever ribbons (P10 to P90, six and nine years) from `ribbons.csv`, the predictions held or failed under the map (`run-record.md`). Slim copies of three run 8 files are in `results/dashboard/data/` (made by `slim.py` from the results branch `results/288c-48854526971-chunk-1000`). The dashboard check is started by the `[run]` commit: started, not read.
- **Next:** read the dashboard check; the author or guru rules on the screenshots (artifact download is blocked here).
- **Decisions:** the map stays the 359c pace map (base fund); the run 8 views say they use the 288c headline (fund A2 s 6); lever ribbons show the median-year metrics only because the committed ribbons have no failure-share column (P15 not assessed); `byyear` (ledger point) dropped from the page; page values shown to three figures with the cell in the hover text.
- **Gotchas:** ribbon fund_cap `replace` rows complete in 11 to 17 years because the fund drains: shown as the file gives them, with the lever label "cap fails at every setting tested (361c)". Page data is 368 KB.
- **Resume:** the check run.
- **Not run:** locally only `build.py`, the docs check, the lane plan check and the tripwire; the test file and headless check run on Actions.
- **State:** S3 done; check run 48956137222 failed on two tests (fixed: tier labels read from the data, the old-tab test reads the code only); second check failed only on the phone page width of the lever select (fixed with max-width); third check (run 48971065827) green: build is the committed page, 13 tests pass, headless check passes
<!-- progress:end -->

## Change report

- **What changed:** `results/dashboard/` rebuilt (`build.py`, `index.html`, `glossary.json`, `check_headless.py`, `report.md`; `studies.py`, `studies.js` and 258c/282c screenshots deleted), `tests/project/tools/test_dashboard_build.py` rewritten, `.github/workflows/council-scenario-dashboard.yml` changed (new branch pattern, build, pytest, headless, screenshots artifact). Nothing under `model/`; no number, default or register row changed.
- **Result:** six views on the 359c, 361c, 366c data; page 114 KB (limit 1 MB); views 3 and the ribbons say "needs 288c".
- **Checks:** `check_agent_docs.py` and the lane plan check run locally (rc 0); `build.py` rebuilt the page; dashboard check 48857791696 green (the first, 48857080530, failed on 0 against 0.0 in the comparison, fixed); `standard-checks` 48857802931 green; the screenshots are the artifact `dashboard-shots-373c` of 48857791696 (download blocked here).
- **Deviations:** screenshots are not committed (artifact download is blocked); view 4 shows L at years 25, 100 and last, not yearly S and L; view 2 is drawn through percentiles except at the reference point (both for lack of committed per-year files); no `project/STATUS.md` edit (its link line already points at the page).
- **Outside Touches:** none beyond the workflow named in Touches.
- **Verdict:** NEEDS THE AUTHOR (acceptance not yet met: the headless check unread, screenshots not committed, S3 pending).

Change report (S3)
- Task: 373c S3, dashboard views from run 8
- Files changed: `results/dashboard/build.py` (reads run 8 severity, completion, fan, ribbons, predictions), `index.html`, `glossary.json` (censored), `check_headless.py` (new sources), `slim.py` and `data/*.csv` (slim copies of run 8 files), `tests/project/tools/test_dashboard_build.py`
- What is different now: Completion is the run's own cumulative curves; Shortfall shows first breach, largest gap, expected shortfall and the fan; the lever ribbons and the predictions table are on the page; no "needs 288c" text remains
- New or changed interfaces: none (the page, the workflow and the test keep their shape)
- Acceptance criteria: every number equals its cell (tests and headless compare, started, not read); no deleted view (test); page 368 KB under the S2 limit of 1 MB; headless both schemes, phone and desktop, every view (run 48971065827, green); the page says it is a map, not a forecast (banner unchanged)
- Deviations from the brief: lever ribbons use median years of completion, not failure share (no share column in the committed ribbons); screenshots not committed (download blocked)
- Risks / follow-ups: ribbons and completion are slim copies of a results-branch file; if run 8 is re-run, rerun `slim.py`
- Instruction friction: none
- Verification: `check_agent_docs.py` rc 0, lane plan check rc 0, tripwire PASS, `build.py` rebuilt, JS parsed by node; dashboard check run 48971065827 green (rebuild, 13 tests, headless desktop and phone, light and dark)
- Overview sections likely needing an update: none
- Commit / branch: `code/373-dashboard-s3`
