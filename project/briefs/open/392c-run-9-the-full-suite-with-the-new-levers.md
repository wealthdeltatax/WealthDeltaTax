# 392: Run 9: the full suite with the council, the threshold paths and the three failure axes

- **Status:** underway; grid, 397c cell list and predictions all approved/committed: wire the arms, smoke them, dispatch part 0
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 288c (run 8, done); 364c, 370c, 380c, 381c, 342c (done); 385c; 386c; 388c; 389c; 391c
- **Read:** `results/final-run/2026-12-11-run8/run-record.md`, `runner-losses.md`; `results/headline/run.py`; `results/headline/predictions.md`; `project/agents/agent-code.md` (a full-size part); `results/threshold-grid/report.md` (when it exists); `results/proactive-council/report.md`

## Goal
The full run over the information space the new levers open: run 8's pace and tranche grid on the rebased pack (389c), now with the threshold start and lowering-pace axis (385c), the proactive council at lags 0, 1 and 3 beside the unreactive baseline (364c), the threshold as a second, reversible control (386c) and the fund-size cap (391c, if done), reported on the three failure axes (370c, 388c), with the 342c effects bracket as a labelled sensitivity.

## Design
The guru writes the predictions (`predictions.md`, run 9 section) before S2 and the author reads them; run 8's P11 mistook the measure, so each prediction names its measure and axis. Settings as run 8 needed: three seeds of 1,000 paths, chunk 1000, three workers, a fresh process per job, one core spare, exact integer totals (380c), a peak-memory line per job (387c), one part dispatched and read before the others. S1 sizes the cost and lists the cases dropped or merged (the grid is larger than run 8's); the guru approves the grid before S2. Records go in `results/final-run/2026-12-NN-run9/` with a run record that reads each prediction.

## Additions 2026-12-12 (author: explore the whole space)
- **Pace axis.** The author's reference is that the taxes are replaced within about 20 years (a vibe, not evidence). The six first-retired take at least 6 x ceil(100 / x) years, so 20 years needs x of about 34 or more; run 8's grid stops at x 30. Add x 40, 50 and 70, and show a 20-year line for the six and for the nine in the report and the explorer; it is a reference line, not a constraint.
- **Schedule and instruments.** If 397c (the schedule control map) is merged, the grid carries the schedule axes it finds worth keeping; if 399c (the multi-instrument council) is ready it enters as a labelled arm. The author decides at S1 what lands before the run.

## Touches
`results/headline/run.py` and its caller workflow, `results/final-run/` (new), `results/headline/predictions.md`.

## Stages
- S1: the grid, its cost, the cases kept (guru approves). Checkpoint: pushed
- S2: part 0 as a checkpoint, then the rest; the merged files and the run record
- S3: the readings on the three axes and the predictions read; the dashboard and the explorer (374c) fed from it

## Acceptance criteria
No lost part; byte-identity of a repeated part as in run 8; the run record reads every prediction; no old flag as a verdict.

## Checks to run
The Actions run and the identity pair.

## Out of scope
Choosing a setting.

## Open questions
Whether 386c and 391c land before the run or go in run 10: the author decides when 385c S2 is read.

## Next in this agent's plan (guru, 2026-12-12 night)
This is the last brief on your list tonight. When it is finished (PR open, checks read, progress block set), wait on your runs by the Automated schedule in `AGENTS.md` (Modes) and read them, then write what you would do next in the progress block and stop.

## Guru ruling on the grid proposal (2026-12-13)
`results/headline/run9-grid-proposal.md` is approved with three changes. 391c, 397c and 399c have moved since it was written: 391c and 397c are merged, 399c S2 is PR 194.
1. **Full proposal (2,077 weight), not the lean option.** The author wants the whole space; the new paces x 40, 50, 70 run at all four levies. Council arm at **N1 only** (364c's collapse held across N1 to N3). Set `SEC_PER_WEIGHT` to 90 with the plan test (the real rate is 22.5 s a weight).
2. **Two labelled arms from merged work, added to the run:** (a) the 391c release (`replace` faster once a fund cap binds) under the proactive council, N1, both situations, x 10, 20 and 30, caps of 2 x and 5 x GDP beside the uncapped cell, 3 seeds x 1,000 paths (about 36 weight); (b) the 397c kept axes: from its control-authority table keep the cells that moved the breach share most (`k_ln` and the threshold; `tau_m` is not worth a cell) on the flat-0.1 and as-built curves, N1, both situations, x 10 and 20, at most 150 weight; list the cells in the S2 plan for me to read before dispatch. **No steps** (author).
3. **A third arm, only if PR 194 has merged before part 0 is dispatched:** the 399c rate multiplier as a labelled arm at its report's reference setting, N1, both situations, x 10 and 20 and 30, at most 100 weight. If not merged, it is run 10 and the Needs `~399c` is dropped.
Total about 2,400 weight, four parts of about 600 (about 3.75 hours each, under the 5.9 cap). One part first as the checkpoint, read, then the others.
**Before part 0 is dispatched:** 389c S2 merged and read by the guru (the run starts from the rebased pack), and the guru's run 9 predictions section committed (each names its measure and axis). Build the job list and the plan test now; do not dispatch. The 20-year line is drawn from the output, as proposed.

## Guru reading of the S2 plan (2026-12-13, night)
The plan is approved: four parts of about 550 weight, the arms as listed, `SEC_PER_WEIGHT` 90. The 397c cell list is approved with both readings confirmed (k_ln on the logistic only; `asbuilt` kind). Two changes:
1. **Cross the flat-0.1 curve with the two thresholds** (75,000 and 300,000): two more shapes, 24 weight (the author wants the whole space; steps stay out).
2. **Add the 399c arm now**: PR 194 is merged (`rate_control`). N1, both situations, x 10, 20, 30, the rate multiplier at the reference setting in 399c's S2 note (if none is named, the middle of its range, written in the plan), at most 100 weight, labelled `rate_control`, with its unreactive pair already in `unreactive_pair`. The Needs is dropped.
Wire the arms, run `--smoke` on Actions, then dispatch part 0 (`--confirm-full 392c`); the predictions are committed (`results/headline/run9-predictions.md`) and 389c S2 is read. Read part 0, then dispatch the other three together. Write each run id as "started, not read".

## Guru ruling on the household closure tolerance (2026-12-14)
Loosen `model/model_v3/core/household.py` line 87 from 1e-9 to **1e-8 relative** to the balance (295c did the same step once; the failing gap is 1.3e-9 to 7e-9 at a large balance, rounding, not a leak). Keep the check and add a test that a gap of 1e-6 relative still raises. Writing the path out is refused: it would hide the cell. The change moves no number (it only stops an assertion), so the tripwire holds and run 9's other cells stand; rerun **only** the two missing cells (`schedule_397`, situation b, `flat_0.1_end_300k`, x 10 and x 20) on Actions as a small arm run and add them to the 397c table of the run 9 report. The two unscored predictions: add the year-50 runway to the arm rows' `summarize` output only if it is a small change, otherwise score 13 from the unreactive grid as the report already does and say the arm rows are the gap; read `flows.csv` for prediction 14.

## Implementation notes
<!-- progress:start -->
- **Mode:** Automated (the author, 2026-12-13 23:51): wait for part 0, read it, then dispatch the other three together.
- **Done:** S1 merged (PR 189); the no-run part of S2 merged (PR 199: `SEC_PER_WEIGHT` 90, plan test, job list, `results/headline/run9-s2-plan.md` with the 397c cell list). Arms wired (branch `code/392-arms`): `results/headline/arms9.py` runs the 152 arm cells (council lags 0, 1, 3 and the unreactive pair; the threshold as second control; the two 385c descents; the 391c release at caps 2 and 5; the 397c kept cells, 9 shapes with the two flat-0.1 x threshold crossings; the 399c `rate_control` arm, 6 cells at the lever's defaults) as one row a seed in `arms.csv`, measured as 364c measured (`summarize`, read from its source); `headline.yml` takes `suite` (run9 starts the same value for every part and the merge, `--confirm-full 392c`); `headline-dry-run9.yml` (a `[dry]` push on `code/392-*`): run 49165817570 green, all 68 arm cells of the dry size ran, no failed cell, 68 of 68 rows found. The grid is run 8's on the 404c pack, at 7 paces.
- **Run:** part 0 of run 9 (the final plan with the guru's two changes: total weight 2,239, four parts of 559.8): run 49167219872, **read** (green, results branch `results/288c-49167219872-chunk-1000`; wall 159 min against the 210 estimate; peak memory 7.6 GB on the big jobs, 4.9 GB an arm job; 111 of 114 arm rows, one failed cell, below). The `[dry]` smoke 49166982026 was green (82 of 82 arm rows, no failed cell). Run 49166410395 (an earlier part 0, before the changes) was cancelled. **Full run:** run 49184342133 (parts 4, one merged run), **read** (green, 56 of 56 cases, flow identities exact, 450 of 456 arm rows; parts 4.2, 2.4, 5.1, 4.1 h; report `results/headline/run9-report.md`, 14 predictions scored, 13 and 14 not scored). It is dispatched whole, not as three `only_part` runs, because the concurrency group (one pending run a ref) cancels the middle one and `only_part` skips the merge; part 0 is therefore run again inside it.
- **Part 0 finding:** one failed cell of 38: `schedule_397`, situation b, x 20, `flat_0.1_end_300k` (arm job 1092): 'the account does not close', gap ~7e-9 at a large balance (household.py line 88, tolerance 1e-9 relative). It is the open finding in `project/brief-suggestions.md` (397c S2, flat 0.1 in situation b): a guru decision on loosening the tolerance or writing the failing path out. Not changed here (outside Touches; changing it mid-run would differ between runs). The flat-0.1 cells in situation b will likely fail the same way in the full run; they are reported as failed cells, not hidden.
- **Next:** the guru reads `results/headline/run9-report.md`; decides the `household.py` tolerance (the two failed `flat_0.1_end_300k` situation b cells, brief-suggestions 397c S2); prediction 13 needs the year-50 runway in the arm rows and 14 needs `flows.csv` read (both not scored).
- **Decisions:** 399c arm in (PR 194 merged): reference setting = the lever's defaults, written in the plan (399c's S2 note names none); the flat-0.1 curve is crossed with the two thresholds (guru); ribbons keep run 8's four paces; arm cells are per-seed rows (shares are exact when the three rows are averaged; a median is one seed's).
- **Gotchas:** prediction 13 (year-50 runway) needs a measure `summarize` does not write: not in the arm rows; read from the run's own series or add it before the full run. A new workflow file cannot be dispatched before it is on main: it starts on a `[dry]` push.
- **Resume:** read the report; the two unscored predictions; the tolerance decision.
- **Not run:** parts 1 to 3.
- **State:** part 0 (run 49167219872) read; the full run (4 parts, merged) = run 49184342133 (suite run9, branch code/392-arms): read; report `results/headline/run9-report.md`
- **S3 (2026-12-14, Manual):** tolerance loosened to 1e-8 relative with its test (`tests/model/model_v3/test_household.py`); the two missing cells rerun on Actions as run 49251464422 (`--arm-cells`, 112 s, no failed cell): b x 10 2.67%, b x 20 71.6%; report updated: 456 of 456 arm rows, prediction 14 scored (hit for a), 13 scored from the unreactive grid only (the arm rows lack the runway), the `rate_control` arm labelled as run on the old default (0.75 to the cap). PR from `code/392-s3`; standard-checks to read.
<!-- progress:end -->
