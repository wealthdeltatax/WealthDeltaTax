# 333: Signed effects: let T1, S1 and the debt-service lever go negative

- **Status:** ready
- **Agent:** none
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
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** ready
<!-- progress:end -->
