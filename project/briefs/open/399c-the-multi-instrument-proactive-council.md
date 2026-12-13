# 399: The multi-instrument proactive council: pace, threshold and a rate multiplier managed together

- **Status:** hold; after 397c (the control map) and 386c (the threshold control)
- **Agent:** 6
- **Needs:** 397c, 386c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 364c (done: the pace control); 386c; 397c; 259c (`lam`); 382c (the failure axes)
- **Read:** `results/proactive-council/design.md` and `report.md`; the 386c design; the 397c report; `model/model_v3/core/council.py`; `model-specs/lever-register.md` (council control)

## Goal
The author's view: the WDT only works with a proactive council that monitors conditions and guides it through unpredictable, unforecastable times; a balancing game. This brief builds the council that manages several instruments at once, and reads how much each is used and whether together they beat the pace-only and threshold-only councils.

## Design
The council reads cash, L and its own D only (never the situation, growth or the path ahead), exactly as 364c. Instruments, each with a signed level menu (symmetric, 5 levels default; 3, 5, 9 swept), lag 0, 1 or 3, and the same four anti-oscillation parts (dead band, smoothed runway, step limit, minimum dwell): (1) the pace f x (364c); (2) the threshold, reversible (386c); (3) a rate multiplier on the whole schedule (`lam`), bounded by what 397c shows is buildable and by the 100% cap; no step curves. Coordination: which instrument moves first when the runway shortens or lengthens is a swept ordering (rate first, threshold first, pace first, all three together), because the order is a policy choice, not a fact. Read, against the unreactive baseline, the pace-only council (364c) and the threshold council (386c): the three failure axes, the retired share at years 100, 200, 300, the time to replace the six and the nine, and the use of each instrument (years at each end of its range, number of changes, the take's path as M2). Shocks: the 288c situations, the stall shocks and the 342c effects bracket as a labelled sensitivity. No setting is chosen.

## Touches
`model/model_v3/core/council.py` and the instrument hooks, `levers.json`, `lever-register.md`, `runner.py`, `conftest.py`, `architecture.md`, the tripwire, a study driver and caller workflow, tests.

## Stages
- S1: the design note (instruments, ordering, interaction, how a rate move prices the cuts and the take), accepted by the author. Checkpoint: pushed
- S2: the control, tests, the identity (all instruments off equals 364c's cells), the tripwire re-pin
- S3: the study on Actions (one part first), the report

## Acceptance criteria
With every instrument but the pace off the cells equal 364c's; with the rate multiplier fixed at 1 they equal 386c's; the report reads every cell against the baselines.

## Checks to run
The control tests, the identities, the tripwire, the Actions run.

## Out of scope
Choosing a setting; stepped curves; search over rule parameters (400c); behavioural responses.

## Open questions
S1 stops for the author's reading before S2.

## Next in this agent's plan (guru, 2026-12-12 night)
This is the last brief on your list tonight. When it is finished (PR open, checks read, progress block set), poll your runs to the end and read them (the author lifted the no-polling rule for this session), then write what you would do next in the progress block and stop.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 design note `results/multi-instrument-council/design.md` (three instruments, the rate ladder, the stagger rule for the orderings, the joint fixed point, stable, identities, a hand case).
- **Next:** S2, once 397c is on main (the rate multiplier's buildable range) and 386c (PR 177) is merged.
- **Decisions:** author accepted all five S1 assumptions on 2026-12-13 (rate 0.75 to 1.5; stagger 10 years; first in, first out; keep the one-year lag; sensitivities on reference cells only).
- **Gotchas:** the walk-side instruments (threshold, rate) read the runway one year late; a joint fixed point of two instruments may need many passes or cycle.
- **Resume:** S2 on a branch from main once 386c (PR 177) and 397c are merged.
- **Not run:** everything but `check_agent_docs.py`.
- **State:** hold (waits for 397c and 386c on main)
<!-- progress:end -->
