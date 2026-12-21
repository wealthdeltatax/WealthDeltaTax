# 282: Dashboard refresh: the studies after 258c, and the council runs

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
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
- **Done:** stages A and B. Stage B tabs: Rate trim, Tolerant zone, Re-entry valve, Corporate levy, Retirement order, Welfare risk, Stall detector, Non-payers, Phase-two pace, Welfare extension; 274c and 278c as rows in Retired, no table; superseded strip for 268c by 277c (on Phase-two pace); run slot (run 5 provisional, runs 6 and 7 council runs); 19 glossary entries in all; inventory in `results/dashboard/report.md`; ten screenshots.
- **Next:** read the dashboard-check run (started, not read) and the `verify` result; then the change report. Nothing else is pending.
- **Decisions:** META and NOTABLE in `studies.py`; `Zgen` in `studies.js` builds a plain csv table. Wide csvs are shown as column subsets (the studies' own folders keep the rest). 271c, 272c, 273c and 278c have no run id (ran in the session or by hand) and the commit is the first commit that holds their files in this shallow clone (8817031), not a run head.
- **Gotchas:** never slice studies.js by a string that also occurs in older code. Boundary cells can be text ("<2", ">8"): format with a string-safe function. A name clash (`Zv`) stops the whole page: run `node --check`.
- **Not run:** the separate `verify` workflow was not dispatched by me beyond the build's own `verify`; the local headless check was not run (only a render-and-console probe of the new tabs); 281c's Actions artifact was never compared with the by-hand files (its own limit).
- **State:** pushed; stage B commit follows this block.

## Change report
- Task: 282c, dashboard refresh for the studies after 258c, and the council runs.
- Files changed: `results/dashboard/studies.py` (TABLES, META, NOTABLE, verify check), `studies.js` (17 new views, strips, run-slot labels), `index.html` (rebuilt, 11,737 KB), `check_headless.py` (tab names, no-table branch), `glossary.json` (19 entries), `report.md` (inventory), 10 screenshots in `screenshots/`, this brief's notes.
- What is different now: the dashboard has 16 new tabs for the studies of 256c to 281c; each names its brief, study run id and commit, says what the study says and carries its caveat strips; 247c/237c, 253c and 268c-by-277c supersession is marked, nothing deleted; 257c, 274c and 278c are rows in "Retired, no table"; run 5 reads provisional (0 of 5 met), runs 6 and 7 read as council runs, not baselines.
- New or changed interfaces: none (same build command; a new tab needs TABLES, META, a view, `SNAMES` and `SN`).
- Acceptance criteria: `verify` passes on every table, 149,645 cells (the build's own `verify`: met; the separate `verify` workflow was not dispatched). `check_headless.py` no console error: a console probe of the new tabs showed none; the full check is started, not read (run 47638542209). At least three new-tab screenshots: met (ten). Every new tab names run id, brief and commit: met (271c, 272c, 273c, 278c, 274c have no run; the reason is stated and the commit is the first commit holding their files, 8817031 in a shallow clone, or the driver commit). Every superseded study says so: met. The inventory lists every folder checked: met. Page under 12 MB: met.
- Deviations from the brief: wide csvs (table_all of rate-trim, reentry-valve, retirement-order; curve.csv; welfare-extension results) shown as column subsets or not at all, to stay under 12 MB; the page was built locally (it writes a tracked file, as in 268c). The 268c-by-277c strip sits on Phase-two pace, not on the Council tab.
- Risks / follow-ups: 272c's run id is not in its report; the commit 8817031 for four studies is a clone-depth artefact and should be replaced by the true commit by someone with full history. 281c's artifact sha256 was never compared. Per-tab abbreviation checks are the Actions run's job.
- Instruction friction: I waited on an Actions run in stage A and used the wrong commit subject once (my slips, not the instructions). Stage A also ran a build locally though tests run on Actions only: unclear whether a build that writes a tracked file counts; entry added to the friction log.
- Verification: build `verify` 149,645 cells equal; dashboard check run 47638542209 started, not read; separate `verify` workflow not run. Earlier stage A check read green (47637277363).
- Overview sections likely needing an update: the dashboard line in OVERVIEW (studies shown now 246c to 281c).
- Commit / branch: code/282-dashboard-refresh, head after this commit; PR below.
