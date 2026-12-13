# 392: Run 9: the full suite with the council, the threshold paths and the three failure axes

- **Status:** review; S1 the grid proposal is PR 189 (stops for the guru's approval); S2 waits for the briefs in Needs
- **Agent:** 4
- **Needs:** 385c, 386c, 388c, 389c, ~391c, ~397c, ~398c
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
Choosing a setting; the paper rewrite (393w).

## Open questions
Whether 386c and 391c land before the run or go in run 10: the author decides when 385c S2 is read.

## Next in this agent's plan (guru, 2026-12-12 night)
This is the last brief on your list tonight. When it is finished (PR open, checks read, progress block set), wait on your runs by the Automated schedule in `AGENTS.md` (Modes) and read them, then write what you would do next in the progress block and stop.

## Implementation notes
<!-- progress:start -->
- **Done:** S1: the grid proposal `results/headline/run9-grid-proposal.md` (pushed): full 2,077 weight (about 3.2 h a part on four, cap 5.9 h), lean 1,704; real rate 22.5 s a weight against the plan's 13.75.
- **Next:** waits for the guru's approval of the grid and the author's choice of what lands (391c, 397c proposed for run 10); then S2.
- **Decisions:** council arm at N1 only; other 385c descents dropped (kept: 200-year to £600,000 and 50-year to £300,000); 20-year line drawn from the output, not run.
- **Gotchas:** `--plan` underestimates wall time by 1.64 (set `SEC_PER_WEIGHT` to 90 in S2); no workflow concurrency for parts: dispatching three parts at once cancels the middle one (the group keeps one pending).
- **Resume:** S2 after approval.
- **Not run:** everything (no run started).
- **State:** S1 pushed, waits for the author/guru approval
<!-- progress:end -->
