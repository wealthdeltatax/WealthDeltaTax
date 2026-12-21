# 461c: Run 12: the conformed-sources run

- **Status:** hold; agent 5 after 460r and 451c (author, 2026-12-20); Manual mode
- **Agent:** 5
- **Needs:** 451c, 460r
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** 442c (run 11: the design and driver this repeats); 454r to 460r (the source rulings); 417c and 418c (audit findings, if they are done)
- **Read:** `results/442c-run11/` (run 11's report and export); the 460r report (which inputs changed); `research/source-check/ledger.csv`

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
