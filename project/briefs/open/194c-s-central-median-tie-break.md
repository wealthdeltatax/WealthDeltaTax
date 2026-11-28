# 194: S_central is the median feasible point by M2

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-28
- **Depends on:** 191c (merged: the finding), none else. Best merged before the first official run.
- **Read:** `results/191c-evidence/named-{smoke,quick,final}.json`; `model-specs/architecture.md` 2.8 (the S_central rule has no tie-break); `model/model_v3/runner/` the map and `choose`

## Goal
All 16 feasible grid points have F1 = 100%, so `choose` breaks a 16-way tie by the lowest M2 and S_central = S_low. Author ruling: S_central is the **median feasible point by M2** (for an even count, the lower of the two middle points, so it is a real grid point). Highest F1 still comes first; the median applies within the set tied on F1.

## Method
1. Change `choose` for S_central only; S_low (lowest M2) and S_high unchanged. Break M2 ties by grid order.
2. Write the rule into `architecture.md` 2.8 and the manifest if it names the rule.
3. Run smoke, `quick` and final-size maps (`model/studies/run-cost/named_specs.py`) and report the three named schedules at each size.
4. This changes named schedules and every downstream number. Regenerate pins, list each changed pin, and re-run the validation of `results/final-run/` (181c baseline) to say which numbers moved and whether the three point misses change.
5. Check that 191c's dedupe now finds three distinct specs and the saving it gave is gone (say the `quick` time before and after; do not hide it).

## Acceptance criteria
- The three named specs distinct at smoke, `quick` and final; tests for the median and the tie order; `fast` green; the rule in architecture.md.
- Unit list unchanged in shape (the plan names stay).

## Out of scope
Changing the feasibility rule, F1, or the grid; the o1e draw-unit repetition.
