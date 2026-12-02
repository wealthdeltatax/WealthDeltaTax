# 238: Test a commitment brake: can any rule that limits committed replacement move political failure?

- **Status:** done; retired 2026-12-02 (guru review: criteria met; no-rule point 0 differences in 164 fields; PR 28 merged, checks green; one extra cap multiple 0.5 added by the agent, accepted)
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
- **Done:** all blocks: driver, 110 runs (11 rules x x 1..10), equality check, report, tables, csv.
- **Next:** the guru reviews (criteria with numbers, status, decisions entry).
- **Decisions:** n 3, p 0.75, o 20 (217c stage-2 base); cap multiples are of l A, 0.5 added as an extra; the reversal restarts its count and cuts every tax; rule 3 counts M1 < 0 after the fill; boundary read on x 1..10 by interpolation.
- **Gotchas:** the hook is not given A, receipts or the return: a wrapper on `waterfall_fund` passes them (patched in the driver, restored).
- **Resume:** none; finished.
- **Not run:** `rough` and the model suites (nothing under `model/` or `tests/` changed).
- **State:** finished

```
Change report
- Task: brief 238c, test a commitment brake
- Files changed: results/commitment-brake/ (brake.py driver, tables.py, report.md, tables.md, brake_table.csv, brake_results.json, brake_paths.npz); this brief's progress block
- What is different now: a study of three rules (cap, reversal, gap trigger) on the 217c household schedule at E0, x 1 to 10, 200 paths. No model change.
- New or changed interfaces: none (driver: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/commitment-brake/brake.py)
- Acceptance criteria:
  1. Each rule at four x with the table, no-rule equals 217c: MET. 11 rules x x 1, 2, 5, 10 in tables.md; no-rule point 0 differences in 164 per-path fields.
  2. Plain answer: MET. Only the cap at 0.5 l A (+10 / +17 / +6.5 points at x 2 / 5 / 10) and the reversal k 3, q 25% (+5 / +15 / +14.5) lift political success; neither reaches 75% at x of 5 or more (42% and 40% at x 5); the boundary x at 75% moves from 2.24 to 2.85 and 2.49. Cost: the cap lowers all-nine replaced share at year 100 by 4 to 9 points (six by 15 points at x 1, under 1 at x 5 and 10); the reversal lowers six by 36 to 40 points at x 5 and 10. The gap trigger changes nothing (0 of 70 fields). Caps at 2 and 3 l A are idle.
  3. Approximations listed: MET (report section 5).
- Deviations from the brief: one extra cap multiple (0.5 l A), because 2 and 3 are idle; the boundary is read on x 1 to 10 (the brief names four x) by interpolation; shortfall size is P3 because 240c's measure does not exist yet.
- Risks / follow-ups: T(six, q) cannot see a reversal (it is first-passage); a time-weighted replaced share would, not computed. Rerun the shortfall column with the 240c measure when it lands (per-path unmet is in brake_paths.npz). One schedule, one seed, E0 only.
- Instruction friction: none new (the stale wdt-code stub path is already in the friction log from 235c).
- Verification: tests/project 93 passed; check_agent_docs and build_lane_plan --check exit 0; equality check 0 of 164; rebuilt M1 equals the run's M1 to 3e-12. Not run: rough and the model suites (nothing under model/ or tests/ changed).
- Overview sections likely needing an update: none
- Commit / branch: brief/238-commitment-brake (see git log)
```
<!-- progress:end -->
