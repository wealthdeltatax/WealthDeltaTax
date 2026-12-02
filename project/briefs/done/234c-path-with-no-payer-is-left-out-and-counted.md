# 234: A path with no payer is left out of a burden cell and counted

- **Status:** done; retired 2026-12-02 (guru review: criteria met; pull request 24 merged, CI green; band cells and O8 keep the marker rule, accepted)
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02 (ruling on 221c part B finding)
- **Depends on:** 221c part B (market paths in the headline run)
- **Read:** `results/household-headline/part-b.md` ("Finding for the guru"); `model/model_v3/core/burden.py` (`m2`); `model/model_v3/out/assemble.py` (`_stats`); how `out_sweeps` leaves out and counts "a draw with no root"

## Goal
With market paths on, one path in 1,000 can have no paying line in the transition window, so its burden is nan, the cell comes out empty at `quick`, and a `final` run would refuse. Ruling: leave such a path out of the cell and count it; never report it as zero (nobody paid, so no burden exists).

## Design
In `_stats`, take the percentiles over the finite draws, record the count left out and the draws kept beside the cell (a field in the output, `n_left_out`), and print it in the run's report line. A cell with no finite draw stays null and a `final` run refuses, as now. Fixed gains: unchanged (no nan path ever). Check other outputs at 1,000 paths in all four horizons and the other schedules for the same cause, and list any.

## Touches
`model/model_v3/out/assemble.py`, `tests/model/model_v3/` (one test: a nan draw is left out and counted; an all-nan cell stays null). Not `burden.py`.

## Acceptance criteria
- The 12 empty `quick` cells of 221c part B are filled and show `n_left_out` of 1 (or the count found).
- Fixed-gains run unchanged (cmp equal).
- The count of cells with any path left out, per output, in the report; the tripwire passes.

## Checks to run
The relevant model tests once on the final commit; CI by pull request.

## Out of scope
Changing what a payer is; any other output.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** `_stats` leaves out and counts a non-finite draw; 12 cells filled; report `results/household-headline/234c.md`.
- **Next:** guru reads the decision below, then merge.
- **Decisions:** band cells and O8 keep the marker rule (153 cells would otherwise turn into numbers over a few paths); `run.py` and `validate_outputs.py` edited though not in Touches.
- **Gotchas:** `run.py` is at its 240-line budget.
- **Resume:** `python -m pytest tests/model/model_v3/test_no_payer_left_out.py`
- **Not run:** `final` size, split run, GDP paths or switches with market paths.
- **State:** review
<!-- progress:end -->

```
Change report
- Task: 234c, a path with no payer is left out of a burden cell and counted.
- Files changed: model/model_v3/out/assemble.py; model/model_v3/run.py (3 small edits); model/tools/validate_outputs.py (two known cell fields); tests/model/model_v3/test_no_payer_left_out.py (new), test_out.py (one line); results/household-headline/234c.md; this brief.
- What is different now: a non-finite draw in a p10_mean_p90 cell is left out and counted (`n_left_out`, `n_kept`, only when present); the run's report line names the outputs. Band cells and O8 keep their marker rule.
- New or changed interfaces: cell fields `n_left_out`, `n_kept`; `assemble.carry_counts`, `assemble.left_out`.
- Acceptance criteria: 12 empty cells filled, count 1: met. Fixed gains cmp equal: met (quick, byte for byte). Count per output in the report: met. Tripwire: met.
- Deviations: Touches did not list run.py or validate_outputs.py; both needed. Band cells and O8 excluded from the count rule (decision above).
- Risks / follow-ups: a band cell over a handful of paths would be meaningless; guru decides whether the count rule should reach them.
- Instruction friction: none.
- Verification: see report; tests below.
- Not run: see progress block.
- Overview sections likely needing an update: output format (two optional cell fields).
```
