# 461c: Run 12: the conformed-sources run

- **Status:** done; retired without a run 2026-12-22 (author): much changed in what and how we measure; run 11 gave the confidence in the model; source validation proceeds apart (457r, 477r, external help). Its measures moved to 480c (typed columns, chart requirements) and 488c (R5 to R11, the pair rule), its declaration haircut arm to 478c
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** (479c, the council design, is read by the stacked-arm run that follows; run 12 does not wait for it);  442c (run 11: the design and driver this repeats); 454r to 460r (the source rulings); 417c and 418c (audit findings, if they are done); 473c (the burden pair and denominators it reuses); 476r (the H3f split: the register run 12 pins); 478c S3 and 475c read this run
- **Read:** `results/442c-run11/` (run 11's report and export); the 460r report (which inputs changed); `research/source-check/ledger.csv`

## Author note, 2026-12-21
The author may retire run 12: much has changed, especially how and what is measured, run 11 gave the confidence in the model, and the source validation may take time or external help and must not hold the work back. If run 12 is retired, its measures (R5 to R11, the pair rule, the typed columns R12a, the declaration haircut arm R12b, the chart requirements) move into the council-design runs (480c, 488c); 478c S3, 438c and 475c are then re-pointed. Not decided: the brief stays as written until the author says.

## Goal
Repeat run 11 with every input the author's rulings changed (vintages, definitions, corrected figures, a source swapped) applied, and print run 11 against run 12 with an attribution per input. This is the run whose inputs are conformed to confirmed sources; run 11 is the run that did not wait for them. The statement (437w) and the freeze (438c) are refreshed from it.

## Steps
1. S1: the change list from the 460r report: each input that moved, old and new value, the headline it can move (read only; stop for the guru).
2. S2: apply; off equals run 11.
3. S3: run on the run 11 grid; predictions first.
4. S4: report run 11 against run 12 with attribution; the table of inputs still not confirmed.

## Out of scope
New model features; new studies.

## Added after 454r (guru, 2026-12-20)
The change list from 454r alone is one code-read input: `I-T1d` (19.4 to about 19.7), a reported cell (OH1b2) that is constant per schedule; no dynamics move (see 460r, "Added after 454r"). So run 12 is a full run only if something else moves a code-read input: 460r's report (the 22 apply-without-author rows and the 71 agent-held rows, by the intersection rule in 460r), or a finding of 417c or 418c. S1 decides: if the 460r report lists nothing besides `I-T1d`, 461c does not run the grid; it regenerates OH1b2 for the run 11 export and prints the old and new value, and the statement and the freeze are refreshed from run 11 with that one cell changed.

## Chart requirements for run 12 (463c, guru 2026-12-21)
- Every cell id carries explicit `R` (fund return) and `nph` (death-calendar phases), base cells included (run 11's base cells carry neither).
- The series carries `six_complete_cum` and `nine_complete_cum` (share of paths complete by year, stored as `breach_cumulative` is).
- `block_share` on every arm and pace the charts need, not only U, C, CHK_pay at paces 10, 30, 100, if the cost is small (the 442c cost was about two thirds extra per cell; decide against the budget).

## 30 death-calendar phases (author, 2026-12-21)
The author adopted 30 phases: run 12's base cells run at `N_PHASE = 30` (deaths in every year, no calendar lock). Set it in the run configuration of this brief; the code default (10) changes only at the 438c freeze, by a labelled switch, not silently. Keep beside the base, at the reference cells only (arm C, 4.74, paces 10, 30, 100, both situations): the same cells at 10 and 15 phases, as labelled sensitivity, so the move from run 11's base is shown cell by cell. Cost about 7.5 GB a run (two workers on a 15 GB runner); read the first stage's time before dispatching the rest. Report the 3.5 breach and the n2 synchronised window arm at 30 phases against run 11's 15-phase figures (the question of the 2-year lock).

## Standing rule: the pair (author, 2026-12-21)
R1 and every burden table in the run 12 report carry the wealth-tax and the income-tax equivalent, income = change in net worth (see `decisions.md` 2026-12-21). 473c builds the extraction; reuse it.

## R6: the funding mix (OA-20261221-01, guru 2026-12-21)
Report, per window (1 to 10, 11 to 30, 31 to 50, 51 to 100, 101 to 200, 201 to 300) and at years 10, 30, 50, 100, 200, 300, for every cell: the funding sources as shares of retired-tax demand D and of total funding available (the take M1a, the levy M1b, the fund's net income M1c, any other modelled inflow), the fund's net income as a share of total inflows, and the gross return against the net (the retained part, the costs or deductions the model takes, what reaches the waterfall; say where the model does not distinguish one of these). Compute the ratio on each path first, then the ratio of sums over the window and the P10, P50, P90 of the path-level shares; never divide two medians. Keep failed and successful paths apart (breach and non-breach), handle a zero or negative denominator explicitly (missing, never clipped), reconcile each cell to the identity M1a + M1b + M1c - M1d = M1 with its residual, and do not count transfers between S and L as revenue. A share of D above 100% is not an error: say what the surplus does. Extraction only; the 398c figures (M1c over D, 97% in years 91 to 100 in a and 39% in b) are the comparison. Write it as a table in the cells export (`funding_mix.csv.gz`), not the series.

## R7 to R11: further metrics (author, 2026-12-21; the guru's list of 13:30)
Common rules: every figure computed per path first, then pooled (P10, P50, P90 and the ratio of sums); situations a and b never pooled; breach and non-breach paths kept apart; a zero or negative denominator is missing, never clipped; the wealth-tax and income-tax pair where a burden is shown (income = change in net worth). Extraction and reporting only; nothing under `model/` changes. The agent reports the dry cost of each group before the real dispatch and drops a group only on the guru's word.
- **R7, stability (mostly derivable from the series):** (a) receipts volatility: year-on-year change in receipts as a share of GDP, P10 to P90, and its co-movement with the market return; (b) fund drawdown: the largest fall from the running peak (share of the peak and of GDP) and the number of years with negative fund income; (c) breach depth and duration: the area under the unmet-replacement gap (% of GDP, summed over years) and the longest run of consecutive breach years, beside the existing any-year breach.
- **R8, payability (per-path extraction):** (a) liquidity strain: the share of years and of paths in which the payment cap binds (`unpaid_B`), and the share of payers whose payment exceeds their liquid wealth or their cash income; (b) breadth: the number (share) of households paying by year, and the share paying nothing in year 1.
- **R9, equity and effect (per-path extraction):** (a) the effective rate by wealth percentile against the legislated schedule; (b) wealth concentration: top 1% and top 10% share of wealth at years 10, 30, 50, 100, 200, 300, against the untaxed baseline (110c's untaxed cell, same seeds); (c) beneficiary size: the refund per beneficiary as a share of income (change in net worth, and the existing income index beside it, labelled).
- **R10, dependence on assumptions:** (a) realised over legislated receipts (the base erosion in one number; `kept_pct` is a start, say what it is); (b) the council action count: the number of rate changes per path and their mean size; (c) a sensitivity ranking of the headline outcomes by lever over the reference cells (variance share per lever), to feed `project/parked-levers.md`. (c) is analysis on the cells already run, not a new extraction.
- **R11, standing checks:** an identity residual (M1a + M1b + M1c - M1d = M1, the stock-flow of S and L) on every cell, a zero-denominator flag on every ratio, and a one-line unit label (share of annual receipts, of total funding, of D, of GDP) on every column.
These R7 to R11 and R6 are also the unreactive baselines that run 13 (475c) differences its responses against; the agent keeps the file layout stable (one tidy table per group, keyed by cell id).

## Dependencies rechecked against the new work (guru, 2026-12-21 14:10)
- **451c (hold, the author's):** run 11's driver imports `results/run10/run.py`, a path 451c renames, so run 12 must not start while the rename is pending or in flight. Either 451c goes first (mechanical, one PR) or run 12 goes first and 451c follows; never both open. Recommendation: release 451c to the first free agent now. Not a Need (author, 2026-12-21: 451c is run in the author's own time). **Coordination, not a dependency:** the author does not open 451c and 461c together; tell the guru which goes first.
- **473c:** the pair and denominators extraction (R1) is reused by R7 to R11; merge it first. Needs added.
- **476r:** the H3f split changes `inputs.json`; run 12 pins the register as merged at its start, so 476r merges first. Needs added. 457r (the author's files) and 477r (T5d) do not block: run 12 is conformed to the register at its start and says which rows stay open.
- **463c (merged):** the charts need no change; run 12's export fills `R`, `nph`, `six_complete_cum` and `nine_complete_cum`. **464c:** see R12a below.
- **Not a Need:** 417c (hold), 478c (S1 can run now; its S3 reads this run), 475c (reads this run).

## R12: more for run 12 (author, 2026-12-21)
- **R12a, typed columns:** `export.py` carries every key of the cell id as a typed column in the cells table and the manifest (`W`, `z`, `req`, `coupled`, `rows`, `p2_f`, `p2_year`, the lever G varies, `R`, `nph`, the council lag), so a point is one row for every arm (464c finding 1). The manifest types each outcome column (kind and unit).
- **R12b, the declaration haircut arm (for the tolerant zone, 478c):** the receipts haircut factor of 428c ruling 8 (0, 5, 10, 15, 20% of the WDT's receipts), fed through the same revenue path 428c used, on arm C at 4.74, 30 phases, both situations, all 10 paces, 3 seeds (240 cell-seeds), with 3.5 and 5.5 beside if the plan allows (720). It reports the nine's completion, the breach (any year and by year 100) and the fund against the 0% haircut, per cell, so the viable area can be drawn with the distortion inside it. The tolerant zone itself (the alpha curves) is 478c S2, not a cell arm.
- **R12c, plan first:** before any dispatch run `--plan` and report the cell-seeds, the runner-hours and the memory of the 30-phase base, the 10 and 15 phase sensitivity, R6 to R11 and R12b, against run 11's 45 runner-hours; the guru and the author decide what to trim. Expect well over run 11's cost.
