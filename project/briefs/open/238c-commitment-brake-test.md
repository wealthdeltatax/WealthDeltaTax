# 238: Test a commitment brake: can any rule that limits committed replacement move political failure?

- **Status:** ready
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 229c (a pause cannot undo a cut already made), 235c (retired: no fault on the receipts side)
- **Read:** `results/p-trace/report.md` (229c); `model/model_v3/core/waterfall.py` (`unmet`, the pause, L*, replacement); `model-specs/swf-redesign.md` sections 4 and 6; `results/screening/report.md`; `results/rate-trace/report.md` (235c)

## Goal
229c found the pause p cannot undo a cut already committed, so no setting of p or n moves political failure. The author wants to know whether any rule that limits or reverses committed replacement can, and what it costs in replacement speed. This is a design test, not a recommendation.

## Design
A study driver (a copy of the waterfall step or a wrapper passing a different rule; **no change to `model/`**, implemented in the driver, as 229c did for traces). Candidate rules, each at x of 1, 2, 5, 10% at E0, 200 paths, household arm, the 217c schedule:
1. **Cap**: the planned step is limited so that committed demand D never exceeds a fixed multiple of what L plus expected receipts can back (state the multiple; try 1, 2, 3 times the L target).
2. **Reversal**: when L is below the pause level for k years (k = 3, 5), D is reduced by a share q of the replaced revenue (taxes reinstated at q = 10%, 25% of the replaced share).
3. **Trigger on the gap**: pause also when M1 (net) has been negative for k years.
Report for each: political success, fund failure, T(six, 0.5), T(six, 0.9), the replaced share at year 100, years paused, shortfall size (the 240c measure if it exists, else cumulative unmet over GDP), and the boundary x at 75%. Say which rule moves political failure and how many points of replacement speed it costs. Say what a reinstated tax means in the model and that none of this is a policy proposal.

## Touches
`results/commitment-brake/` (driver, report, csv); nothing under `model/`.

## Acceptance criteria
- Each rule at four x, with the table above; the no-rule point equals 217c (a count of differences, expected 0).
- A plain answer: which rule, if any, lifts political success at a given x, and at what cost in T.
- Anything the driver had to approximate is listed.

## Checks to run
`tests/project`; the equality check.

## Out of scope
Changing `model/`; a recommendation; the legacy arm.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** block 0; block 1: driver `results/commitment-brake/brake.py` (Replacement subclass + waterfall_fund wrapper patched in the driver only; E0, household, n 3, p 0.75, o 20); smoke at x 5: no-rule equals 217c (0 of 41 fields differ), rebuilt M1 equals the run's M1 (max diff 2e-12).
- **Next:** full run (11 rules x x 1..10), then report.md and the table; tests/project; change report; PR; dispatch speed is not needed (no model/ change).
- **Decisions:** n 3, p 0.75, o 20 (the 217c stage-2 base); cap multiples are of l A (l 3), with 0.5 added as an extra because D/3A peaks near 1 to 1.7; reversal restarts its count after it fires; rule 3 counts M1 < 0 only after the fill (as P4 does); boundary read on x 1 to 10 (linear interpolation), tables at x 1, 2, 5, 10.
- **Gotchas:** the hook is not given A, receipts or the return: a wrapper on `waterfall_fund` passes them. `after` is a copy of the 208c step for E0, proved equal by the equality check.
- **Resume:** run `NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/commitment-brake/brake.py` from the repo root (about 5 min), then write the report from `brake_results.json`.
- **Not run:** nothing under `model/` changed, so no `rough` and no model suites.
- **State:** in progress
<!-- progress:end -->
