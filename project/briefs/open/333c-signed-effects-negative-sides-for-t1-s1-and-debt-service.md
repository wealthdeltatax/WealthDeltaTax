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
- **Done:** code, spec, smoke rows, tests; red runs read; waterfall change reverted; two tests fixed.
- **Next:** read the new `standard-checks`; author confirms the points under Deviations.
- **Decisions:** `waterfall.py` stays as on main (its identity test already feeds negative receipts); an amplified return at or below -100% is refused.
- **Gotchas:** `test_effects.py` is at 149 of 150 lines, so the new tests are in `test_effects_signed.py`.
- **Resume:** `gh run list --branch code/333-signed-effects`
- **Not run:** lever smoke and tripwire (skipped after the model suite failed).
- **State:** NEEDS THE AUTHOR
<!-- progress:end -->

Change report
- Task: brief 333c, signed effects for T1, S1 and debt service
- Files changed: `core/effects.py` (ranges; T1 refusal at -100%); `core/replacement.py` (spend from -0.5); `lever_smoke.json` (four negative rows); `model-specs/effects.md`; `test_effects.py` (E6: the refused debt value is now -1.1, as the brief changed the range); `test_effects_signed.py` (new); friction log; brief suggestions
- What is different now: the three levers accept negative sizes; defaults stay 0
- New or changed interfaces: lever ranges T1 -1 to 1, S1 -0.5 to 0.5, S1d -1 to 1
- Acceptance criteria (run 48147989708: the bounds, T1 and S1d tests passed; S1 not yet):
  - Negative bounds accepted, outside refused: tested.
  - T1 more unpaid refunds: partly. The test asks for strictly more refunds due and no fewer unpaid; a strict rise in unpaid is not asserted.
  - S1 larger fund payout: tested on the replacement demand. S1d smaller fund: tested in the runner.
  - Invariants on both sides, `tests/project`, model tests: waiting for the `standard-checks` of the fix.
- Deviations from the brief: `core/replacement.py` is outside Touches. Known limitation, for the author: with the `credited` or `tranche` levy a negative S1d can exceed the year's receipts; the unchanged waterfall adds the excess to the next year's refunds due (paid from S, then L). A first attempt to book it as a cost broke the fund's budget identity test and is reverted.
- Risks / follow-ups: at large negative T1 a run stops if a drawn loss reaches -100% once amplified (at -1, a loss of 50%). `effect_note` in `levers.json` states the old ranges (brief suggestion). 334c can drop its skip label after the merge.
- Instruction friction: one entry (2026-12-08, 333c)
- Verification: `standard-checks` 48147989708 (ab79bbd) failed, 4 of 671 model tests: E6 (old range), the new S1 test (setup error), the budget identity twice (the waterfall change). The other new tests passed. `timing-check` 48147846849: the timing job passed (428 s, budget 1589 s), on 7fdd01f; its `standard-checks` job failed on the same four. The `standard-checks` run of the fix is started, not read.
- Overview sections likely needing an update: `model-specs/lever-register.md` section 3 ("need 333c")
- Commit / branch: `code/333-signed-effects`, pull request 103
