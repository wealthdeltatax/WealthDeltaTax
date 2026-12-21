# 287: What the replaced revenue is made of, and the pounds per year (derived headline numbers)

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 268c (done)
- **Read:** `results/council-scenario/report.md`, `run.py`, `tables.md` (the end-state rows: WDT receipts 0.95 times today's income tax in years 91 to 100 against revenue replaced 2.87); `model/model_v3/core/revenue.py` (M1a to M1d, `relief`, `retire`, the fund lines); `model-specs/metrics.md` (M1, M4a to M4c); `results/nine-taxes/report.md` step 1 (the nine are 31.46% of GDP in the pack)

## Goal
The author wants derived headlines: what the WDT raises in pounds a year by a given year, and what that means for the average person's taxes. 268c's tables show WDT receipts in years 91 to 100 at a median 0.95 times today's income tax (about 10% of GDP) but "revenue replaced" at 2.87 times, so about two thirds of what is replaced is not WDT receipts (the levy and the fund's income). No pound figure should be quoted until the lines are separated. This brief separates them and produces the pound series.

## Design
Analysis only: nothing under `model/`. If `results/final-run/2026-12-05-run6` and `-run7` `council.json` carry the lines, read them; otherwise rerun 268c's driver (`run.py`, council case, scenario none and A1 to A4, 1,000 paths, seed 20261118) with the lines added to its output, and say which.
1. **Lines.** For each situation (a, b): by decade and at years 10, 20, 30, 50, 75 and 100, P10, median, mean, P90, percent of GDP and pounds a year at today's GDP in real terms (the pack's GDP; say which year and number), for M1a (net WDT), M1b (levy), M1c (fund income net of retention), the relief R = M1a + M1b + M1c, M1d (retired taxes), the replaced share of the six and the nine, and the fund balance S as a share of GDP. Show that the lines add to the table's "revenue replaced".
2. **What "WDT raises" can honestly mean.** Three definitions side by side: M1a alone; M1a + M1b; and R. State which each paper claim would need, and what the fund's contribution rests on (its size and return in the paths; say if the fund is a large share of GDP and what drives it). Do not recommend one; give the numbers.
3. **The pound series.** For the nine: their pack receipts (31.46% of GDP, year 1; the six 8.11%, the three 23.35%) in pounds at today's GDP; the replaced amount at years 30, 50 and 100 in pounds; and the paths where all nine are retired by each year (share). Real GDP growth as the pack has it (state the rate).
4. **The average person.** Per adult: today's tax on the nine (the nine in pounds over adults); the non-payer saving per adult at years 30, 50, 100 (M4a, M4b, M4c: percent of the tax bill, of income, pounds a month) for the median worker and by income decile; the net WDT of the median payer and the mean payer; and in which share of paths the non-payers' nine taxes are all zero by each year. Say that payers above the threshold pay the WDT and that "taxes cut to zero" is true only of non-payers, and only once all nine are retired.
5. **Checks:** the lines reconcile with 268c's printed rows to the last printed digit; any difference is reported, not fixed.

## Touches
`results/replaced-revenue/` (new: `run.py` if a rerun is needed, `tables.py`, `report.md`, `tables.md`, csv), `project/agents/friction-log.md`. Not `model/`.

## Acceptance criteria
- Design 1 table for both situations, reconciling to 268c's rows.
- The three definitions of "WDT raises" with numbers, and a plain statement of what the fund contributes.
- The pound series and the average-person table, each with its run id, brief and commit.
- The report says which sentences of the form "the WDT raises £x bn a year by year N" and "the average person's taxes are cut to zero" the numbers support and which they do not.

## Out of scope
Changing any model line or definition; the credited levy (284c; this brief is rerun on it in 288c); a recommendation on which definition to use.

## Report back
Change report as in `AGENTS.md`.

## Implementation notes (code, 2026-12-05)
Change report
- Task: 287c, what the replaced revenue is made of, and the pounds per year.
- Files changed: `results/replaced-revenue/` (`run.py` driver, `tables.py`, `report.md`, `tables.md`, `lines.csv`, `person.csv`, `meta.json`); `.github/workflows/replaced-revenue.yml` and `-read.yml` (outside Touches); `project/agents/friction-log.md`, `project/brief-suggestions.md`; this file.
- What is different now: the lines behind 268c's "revenue replaced" are separated, in percent and pounds, with the average-person tables. Nothing under `model/` changed.
- New or changed interfaces: two study workflows; none in the model.
- Acceptance criteria: (1) lines table for both situations, reconciling to 268c: met (7,972 stored numbers, none differs); M1d equals R only after the running cost and unmet replacement, shown as a bridge. (2) three definitions with numbers and the fund's contribution: met; the split of the fund balance between levy and WDT was not isolated. (3) pound series and average-person table with run, brief, commit: PARTLY met: non-payer saving covers the six only (the model has no incidence for income tax, NICs, VAT) and is per household, not per adult; per-adult figures are aggregates only. (4) which sentences are supported: met.
- Deviations from the brief: 10,000 paths, not 1,000 (needed to reconcile to the printed rows); rerun because `council.json` lacks the lines; two workflow files outside Touches (acceptance asks for a run id).
- Risks / follow-ups: pounds rest on the pack's base GDP £2,211.48bn (dated 2020-22), unadjusted: for the author. Non-payer incidence of the three (brief suggestion). 288c reruns this on the credited levy.
- Instruction friction: one entry (Touches omits the study workflows).
- Overview sections likely needing an update: headline results (revenue replaced is not WDT receipts; M4 covers the six).
- Verification: study run 47547597082 (read by 47550110043; artifact 15945561083, zip sha256 bcf0ec763f9d5a61265e5eafa880c11a04cc2a6aa70273fa4435c2527abffd84; commit 512f3dc1), succeeded; identity and reconciliation checks in `tables.md` 7 and 8. Later commits add the read workflow and documents: no effect on the run. Local: `check_agent_docs.py` and `build_lane_plan.py --check`. `standard-checks` on the pull request: started, not read. Model tests not run (no model change).
- Commit / branch: `code/287-replaced-revenue`; pull request: see the branch.
- Verdict: NEEDS THE AUTHOR (criterion 3 partly met; files outside Touches; GDP base question).
