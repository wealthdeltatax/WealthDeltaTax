# 361: Fix the `fund_cap` `replace` rule (release that keeps L at n times the new D)

- **Status:** hold (after 288c's first run; the author's ruling 2026-12-11)
- **Agent:** none
- **Needs:** 288c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (from 360c)
- **Depends on:** 360c (done), 336c
- **Read:** `results/fund-cap-trace/report.md` (verdict and trace); `model-specs/fund-cap.md`; `model/model_v3/core/replacement.py` (`cap_cut`, `_fill`, lines 170 to 195), `core/waterfall.py` (L*, line 191); `results/fund-middle-path/report.md`

## Goal
360c found that the `replace` use releases X = L - c L* as cuts whose annual cost X joins D the next year, so L* = n (D + X) jumps (a, x 20, c 3: 18 to 72 per cent of GDP), L falls below p L*, D drains L to 0 and political failure is 82 to 100%. The spec's "L never falls below L* by a release" holds only against the L* of the release year. Make the release safe: limit it so that after the cut L stays at or above the L* it will have to hold, and test whether any cap setting then bounds L without stalling the replacement.

## Design
- New value of `cap_release`: `replace_safe` (default off; `replace` and `rebate` unchanged, so every stored result reads as before). Release X = min(L - c L*, (L - n D) / (1 + n)) where D is the year's replaced-revenue cost and n the cover multiple (L after the release is L - X; it must be at least n (D + X)). Say if the formula needs a term for the fund's other uses of L in the same year and justify it from the waterfall order.
- Spec: `model-specs/fund-cap.md` states the rule and the corrected sentence ("L never falls below n times the D it will carry, by a release").
- Tests: a hand case where X is limited by the new term; the same case with `replace` reproduces 360c's cliff; unit tests of the budget and of `cap_release` off byte for byte.
- Study: 350c's `replace` cells (c 1, 2, 3, 5; `l_bound` off, 2) at x 10 and 20, N1 and N3, both situations, `pace_carry` on, headline setting; whether L is bounded, whether the six and nine finish, political failure and borrowing against `rebate` and no cap. Say whether a cap now works; do not choose one.

## Stages
- S1: the lever, spec edit, tests, tripwire re-pin
- S2: the study on Actions, read, `results/fund-cap-fix/report.md`, the change report

## Touches
`model/model_v3/core/replacement.py` (and `waterfall.py` if the formula needs it), `levers.json`, `model-specs/fund-cap.md`, `model-specs/lever-register.md`, `model-specs/architecture.md` (budget rows), `model/model_v3/lever_smoke.json`, tests, `results/fund-cap-fix/`, the tripwire baseline.

## Acceptance criteria
- `replace` and `rebate` byte for byte unchanged; `replace_safe` off by default; budget and tripwire pass.
- The hand case and the 360c cliff reproduced; the study table as above.
- No default, register value or point changes; the cap stays a swept row.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the model tripwire; `tests/model/model_v3/test_budget.py`; the model suite.

## Out of scope
Choosing a cap; the headline run; changing `rebate`.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** hold until 288c's first run is read.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** hold
<!-- progress:end -->
