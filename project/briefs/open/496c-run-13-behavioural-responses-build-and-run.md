# 496: Run 13, behavioural responses: build and run

- **Status:** ready; agent 5 (guru, 2026-12-24); S1 and S2 now; the full run (S3) waits for 488c; mode as the session prompt names it
- **Agent:** 5
- **Needs:** ~488c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** 475c (the design); 488c (the control arm's policies and baselines)
- **Read:** `results/475c-behaviour-design/design.md`; `model-specs/effects.md`; `model/model_v3/core/effects.py`; `results/495c-short-reserve/run.py`; `results/488c-confirmation/`

## Goal
Show what each behavioural response would be worth to the recommended policies, both ways. Scenario values, never a forecast or a default.

## Rulings (author, 2026-12-24)
1. The values in design.md sections 3.1 to 3.6 stand, swept both ways.
2. Losses of base are run **both** flat and rate-dependent. The author's hypothesis: avoidance falls under the WDT, because paying is cheaper than avoiding. So the rate-dependent form also runs in the recovering direction.
3. One policy. **The recommended policy (author, 2026-12-24): Fast with T2 and the council's runway band at 40 to 80.** Light-75 and Fast at the old band are dropped. (This replaces the three of the first ruling and of design.md section 5; about a third of the cost.) The control arm is 488c's: `short_reserve_return` 1.46 flat, engine wrapped, stepped.

## Also: the funding figures credit S with L's return (author, 2026-12-24)
`core/revenue.py` (`m1c`, near line 574) credits the whole fund at `f['rr']`, though S earns `short_reserve_return`. Credit L at the fund's return and S at its own. Own commit in S2, before the behaviour switches. Lever off: byte-identical. Lever on: `M1c` and `M1` equal 488c's `M1c_own` and `M1_own` (`results/488c-confirmation/measures.py`). `M1c` also drives retirement when there is no replacement rule (`retire(relief, ...)`): say so in the report. Touches `core/revenue.py` and its test.

## Design
design.md sections 3 to 6, with one addition from ruling 2: a rate-dependent **recovery** beside the loss. Proposed form: the base factor changes by `+/- (1 - exp(-s * tau))`, `s` set so that the change at `tau` 1 is the swept value; relative to today's `1 - I-D5a`; five-year phase-in. The recovering arms mirror the loss arms. The factor multiplies tax, refunds and death receipts, not the declared base. Say in the report that the arms show what the hypothesis would be worth and do not test it. If recovered base would pass the whole of the 12%, label the excess as arrivals.

## Touches
`model/model_v3/core/effects.py`, the runner and `levers.json` for the new switches, their tests and smoke files, `results/496c-behaviour/`, a workflow named `496c-*`.

## Stages and session budget
- S1: driver arms on existing levers; `--plan` with runner-hours. Push.
- S2: model code (rate-dependent loss and recovery, the growth start year), tests. Pull request.
- S3: the two-stage run of design.md section 5, after 488c; report to the author before stage 2.

## Acceptance criteria
- Every new switch off: outputs byte-identical on the rough run.
- A neutrality test and a smoke file per switch; equal stepped and in passes.
- A report of each response against the control, paired by seed and path, naming where a recommended policy stops holding.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
Changing any default; a forecast; price effects of payers' sales; new council rules.

## Open questions
None.
