# 392: Run 9: the full suite with the council, the threshold paths and the three failure axes

- **Status:** hold; waits for the briefs in Needs and the guru writing the predictions
- **Agent:** none
- **Needs:** 385c, 386c, 388c, 389c, ~391c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 288c (run 8, done); 364c, 370c, 380c, 381c, 342c (done); 385c; 386c; 388c; 389c; 391c
- **Read:** `results/final-run/2026-12-11-run8/run-record.md`, `runner-losses.md`; `results/headline/run.py`; `results/headline/predictions.md`; `project/agents/agent-code.md` (a full-size part); `results/threshold-grid/report.md` (when it exists); `results/proactive-council/report.md`

## Goal
The full run over the information space the new levers open: run 8's pace and tranche grid on the rebased pack (389c), now with the threshold start and lowering-pace axis (385c), the proactive council at lags 0, 1 and 3 beside the unreactive baseline (364c), the threshold as a second, reversible control (386c) and the fund-size cap (391c, if done), reported on the three failure axes (370c, 388c), with the 342c effects bracket as a labelled sensitivity.

## Design
The guru writes the predictions (`predictions.md`, run 9 section) before S2 and the author reads them; run 8's P11 mistook the measure, so each prediction names its measure and axis. Settings as run 8 needed: three seeds of 1,000 paths, chunk 1000, three workers, a fresh process per job, one core spare, exact integer totals (380c), a peak-memory line per job (387c), one part dispatched and read before the others. S1 sizes the cost and lists the cases dropped or merged (the grid is larger than run 8's); the guru approves the grid before S2. Records go in `results/final-run/2026-12-NN-run9/` with a run record that reads each prediction.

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
Choosing a setting; the paper rewrite (393w).

## Open questions
Whether 386c and 391c land before the run or go in run 10: the author decides when 385c S2 is read.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** not started
<!-- progress:end -->
