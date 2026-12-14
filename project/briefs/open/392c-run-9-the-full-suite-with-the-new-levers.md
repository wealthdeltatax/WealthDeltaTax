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
- **Mode:** Manual (the author's instruction, 2026-12-13): no dispatch; stop here.
- **Done:** S1 merged (PR 189). S2, the part that needs no run: `SEC_PER_WEIGHT` set to 90 (the measured rate; the default plan now estimates run 8's parts at 116 minutes against the real 107 to 126) with `tests/model/model_v3/test_headline_plan.py`; `run.py --suite run9` builds the job list (7 paces x 4 levies x 2 situations = 56 cases, 166 ribbons, 210 cube cells, 138 arm cells: council lags 0, 1, 3 with the unreactive pair, the threshold as second control, the two 385c descents, the 391c release at caps 2 and 5, the 397c kept cells): total weight 2,197, four parts of about 550, about 206 minutes a part (cap 355). The 397c cell list (7 shapes x x 10, 20 x 2 situations = 28 cells, 84 weight) and what remains are in `results/headline/run9-s2-plan.md`. The default suite is run 8's plan unchanged. The run refuses (`ARMS_WIRED` False).
- **Next:** the guru reads the 397c cell list; 389c S2 merged and read; the predictions committed; then I wire the arms (job() for kind `arm`, the `suite` input in `headline.yml`, the merge's `arms.csv`), smoke them, dispatch part 0 and read it, then the rest.
- **Decisions:** 399c arm out (PR 194 not merged; Needs `~399c` can drop); ribbons keep run 8's four paces (the pace axis is in the grid and cube); the flat-0.1 curve is one cell at the default threshold (to confirm).
- **Gotchas:** `headline.yml` has a concurrency group: dispatch once with `parts 4`, never part by part; real wall time is 22.5 s a weight.
- **Resume:** wire the arms after the guru's reading.
- **Not run:** everything (no part, no smoke on Actions of the arms).
- **State:** S2 plan pushed; waits for the guru
<!-- progress:end -->
