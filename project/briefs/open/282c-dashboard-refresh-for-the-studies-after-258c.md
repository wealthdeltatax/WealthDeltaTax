# 282: Dashboard refresh: the studies after 258c, and the council runs

- **Status:** ready
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 258c (done), 268c (done)
- **Read:** `results/dashboard/build.py`, `studies.py`, `check_headless.py`, `report.md` and `glossary.json`; `project/STATUS.md` (Recently done, 2026-12-04 and 2026-12-05) for what each study found; `project/inbox/from-openai/OA-20261204-01-dashboard-exploration.md` (a reading guide, not a spec); the `report.md`, `tables.md` and csv of each study folder listed in Design 1

## Goal
The author can open the dashboard and see the studies that came after 258c, labelled by what they mean, with the numbers on the page equal to the study's csv. 258c stopped at 256c-era studies and the 268c run slots; the studies of 256c to 278c are not shown.

## Design
1. **Inventory first.** List the study folders under `results/` newer than 258c (read STATUS and `git log -- results/`): at least the stall rules and robustness set (256c, 257c), welfare check and risk (259c, 271c), all nine taxes (260c), efficiency table (261c), settle in cash (262c), funding-ratio pace (263c), trim after replacement (265c), tolerant zone at 20m (267c), the council scenario tables (268c), re-entry valve (269c), corporate levy (270c), stall detector (272c), non-payer wealth paths (273c), declaration runs (274c), retirement order (266c, 276c), phase-two pace (277c), batch dependence (278c), and 281c's `results/welfare-extension/` once it exists. Say in the report which folders have a csv and which do not; add a tab only for a study with a table to show. A study with no table is a one-line row in a "recently retired, no table" list with its finding.
2. **Add tabs by the same rules as 258c:** csv copied as it stands (numbers as numbers, no rounding, no new statistic), `verify` rereads every csv and fails on any difference; grouped by growth (1.1% and 2.1%), labelled by what the study says in plain words and with its run id, brief and commit. Keep the existing 258c tabs. One caveat strip on each tab where the study says so (a 1,000-path interval of about 2.7 points; 268c's success is the share of paths with no unmet committed replacement; the 75% line is a screening line).
3. **Stale and superseded:** a study whose result a later study corrected (247c by 255c; 237c by 252c; 268c by 277c for phase two) says so on its tab, with a link to the later one. Do not delete a tab.
4. **Full-run slot:** show runs 6 and 7 (268c council, situations a and b) as council runs, not baselines, as their records say; run 5 stays marked provisional (0 of 5 targets met).
5. **Glossary:** add an entry for each new term used (council, stall hold, G1, D5_n10_m8, valve, levy, theta, WFR, success, fund failure).
6. Not splittable cheaply: one page, one build; a long list of tabs is added in blocks, each block checked by `verify` before the next.

## Touches
`results/dashboard/` (build.py, studies.py, studies.js, index.html, glossary.json, report.md, screenshots), `tests/` only if a dashboard test exists there, `project/agents/friction-log.md`. Not any study folder.

## Stages and session budget
- A: inventory table in `report.md` and the first block (256c to 263c). Checkpoint: pushed; check: `verify` passes, headless check clean.
- B: second block (265c to 278c) and the run slot. Checkpoint: pushed; check: `verify`, headless check, screenshots of three tabs.

## Acceptance criteria
- `verify` passes on every table; `check_headless.py` reports no console error; a screenshot of at least three new tabs is in `screenshots/`.
- Every new tab names its study's run id, brief and commit; every superseded study says so.
- The inventory lists every folder checked and what was done with it.

## Out of scope
New analysis, new statistics, a headline tab (the author's decision, not yet made), redesign of the page.

## Report back
Change report as in `AGENTS.md`.

## Implementation notes (progress block)
- **Done:** stage A. Tabs Stall rules, Welfare check, Nine taxes, Efficiency table, Settle in cash, Funding-ratio pace, Retired, no table (257c row); superseded strips on three existing tabs; 14 glossary entries; inventory in `results/dashboard/report.md`. Headless check green on Actions (run 47637277363).
- **Next:** stage B: 265c rate-trim, 267c tolerant-zone, 268c council-scenario tables, 269c reentry-valve, 270c corporate-levy, 271c welfare-risk, 272c stall-detector, 273c non-payers, 274c declarations, 266c/276c retirement-order, 277c phase-two-pace, 278c batch-dependence, 281c welfare-extension; runs 5 to 7 slot; 268c-by-277c superseded strip; glossary (D5_n10_m8, valve, levy, theta); 3 screenshots.
- **Decisions:** META and NOTABLE in `studies.py` hold each tab's study record (run, brief, commit, says, caveats); add a tab = TABLES entries + META entry + a `v...` function + name in `SNAMES` (index.html) and `STUDY_VFN` (studies.js) + `SN` in `check_headless.py`. `Zrules` serves any council-rule tab. Keep wide csvs to a column subset (page 11,361 KB, line 12 MB: stage B must stay under about 500 KB more).
- **Gotchas:** never slice studies.js by a string that also occurs in older code (a first-occurrence `index` removed a block once). Boundary cells can be text (">8"). Badge kinds are in `Zbadge`.
- **Resume:** `git checkout code/282-dashboard-refresh`; rebuild with the command in `.github/workflows/council-scenario-dashboard.yml`; `gh workflow run council-scenario-dashboard.yml --ref code/282-dashboard-refresh` (needs the file on main to dispatch, it ran from the branch here).
- **Not run:** the separate `verify` workflow; screenshots; run slot 5 to 7. I waited on the Actions run, which the rule says not to do.
- **State:** pushed 262e586, plus this wip commit.
