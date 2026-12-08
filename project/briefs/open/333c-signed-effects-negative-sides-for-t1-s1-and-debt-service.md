# 333: Signed effects: let T1, S1 and the debt-service lever go negative

- **Status:** ready
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** 311c (done)
- **Read:** `model/model_v3/core/effects.py` (`SIZES`, the T1, S1 and S1d lines); `model-specs/lever-register.md` section 3; `model-specs/effects.md`

## Goal
The author wants every effect lever swept on both sides of zero to map the space. E1 to E4, B1 and M1 already accept negative values (`SIZES`). T1 `effect_shock_absorb` (0 to 1), S1 `effect_spend_share` (0 to 0.5) and S1d `effect_debt_pct` (0 to 1) are bounded at zero. Allow them to go negative.

## Design
1. Widen `SIZES`: `effect_shock_absorb` (-1, 1), `effect_spend_share` (-0.5, 0.5), `effect_debt_pct` (-1, 1).
2. Meaning of the negative side: T1 < 0 amplifies a household's negative real return (moral hazard: the refund raises risk-taking); S1 < 0 means the replaced revenue the fund pays is larger (tax cuts do not lower welfare or health demand, or raise it); S1d < 0 means the fund adds borrowing cost. Check each formula in `effects.py` does this with a negative value and does not clip or divide; fix where it does not.
3. Update `model-specs/effects.md` and `lever_smoke.json` with one negative row each; keep the invariants (I1 and the rest) green on the negative side and add tests like E9.
4. Run no study. Smoke only.

## Touches
`model/model_v3/core/effects.py`, `model/model_v3/lever_smoke.json`, `model-specs/effects.md`, tests.

## Acceptance criteria
- Each of the three accepts its negative bound; a value outside is rejected as before.
- At a small negative value each moves its outputs the opposite way to the positive value (T1: more unpaid refunds, S1: a larger fund payout, S1d: a smaller fund).
- Invariants pass on both sides; `tests/project` and the model tests pass.

## Checks to run
The model test suite; `lever_smoke.json` rows.

## Out of scope
Any study; any change to the positive side; defaults stay 0.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** code, spec, four smoke rows, tests; pushed; pull request 103 open.
- **Next:** read the two runs; fix any failing test; author confirms the points under Deviations.
- **Decisions:** receipts below 0 are a step 3 cost; an amplified return at or below -100% is refused.
- **Gotchas:** `test_effects.py` is at 149 of 150 lines, so the new tests are in `test_effects_signed.py`.
- **Resume:** `gh run list --branch code/333-signed-effects`
- **Not run:** no test run has been read.
- **State:** NEEDS THE AUTHOR
<!-- progress:end -->

Change report
- Task: brief 333c, signed effects for T1, S1 and debt service
- Files changed: `core/effects.py` (ranges; T1 refusal at -100%); `core/replacement.py` (spend from -0.5); `core/waterfall.py` (receipts below 0 become a cost); `lever_smoke.json` (four negative rows); `model-specs/effects.md`; `tests/model/model_v3/test_effects_signed.py` (new); friction log; brief suggestions
- What is different now: the three levers accept negative sizes; defaults stay 0
- New or changed interfaces: lever ranges T1 -1 to 1, S1 -0.5 to 0.5, S1d -1 to 1; `cost_due` also holds any borrowing cost above the year's receipts
- Acceptance criteria (written as tests, none measured until the run is read):
  - Negative bounds accepted, outside refused: tested.
  - T1 more unpaid refunds: partly. The test asks for strictly more refunds due and no fewer unpaid; a strict rise in unpaid is not asserted.
  - S1 larger fund payout: tested on the replacement demand. S1d smaller fund: tested in the runner.
  - Invariants on both sides, `tests/project`, model tests: waiting for `standard-checks`.
- Deviations from the brief: `core/replacement.py` and `core/waterfall.py` are outside Touches. With the `credited` or `tranche` levy (nil in loss years) a negative S1d can make receipts negative, which the waterfall would have booked as unpaid refunds; it now pays them as a cost (author to confirm).
- Risks / follow-ups: at large negative T1 a run stops if a drawn loss reaches -100% once amplified (at -1, a loss of 50%). The waterfall change should not move positive-side runs, since receipts are not expected below 0 there. `effect_note` in `levers.json` states the old ranges (brief suggestion). 334c can drop its skip label after the merge.
- Instruction friction: one entry (2026-12-08, 333c)
- Verification: `check_agent_docs.py` and `build_lane_plan.py --check` passed locally; sources parse. `timing-check` 48147846849 started, not read. `standard-checks` on pull request 103 started, not read (first run 48147869164; the push of this report starts a newer one).
- Overview sections likely needing an update: `model-specs/lever-register.md` section 3 ("need 333c")
- Commit / branch: code `7fdd01f`, `code/333-signed-effects`, pull request 103
