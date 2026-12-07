# 311: Economic effect scenarios, stage one: the author's predicted effects as levers, and how large each must be

- **Status:** ready
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 306c, 294c, 295c, 299c
- **Read:** `model-specs/coarse-effects-plan.md` (the plan and the author's eight predictions mapped to channels); `model/model_v3/` return and GDP draws; `results/pace-of-replacement/` (306c)

## Goal
The author predicts effects the data cannot show. Build each as a swept lever, zero by default, and report for each how large it would have to be to change the result. The model measures the fiscal consequence of an assumed effect; it never estimates the effect.

## Design
1. **Levers (level 1, default 0, zero case equals today's output, 0 differences):** E1 output level boost (1 to 10%); E2 extra annual growth (0 to 1 point); E3 productivity; E4 efficiency dividend (from lower friction in tax decisions and the end of NI, both sides); B1 taxable base growth (automation and corporate wealth tolerated, the labour share falling and wealth share rising); T1 shock dampening (a share of A1 to A4's outflow shock absorbed by the refund commitment); S1 spending response (government spending path lower as the burden on average households falls; and as the fund lowers borrowing and interest, a debt-service line); M1 inbound investment and migration (positive base inflow), swept beside the negative case (flight, avoidance) with the same size. Each names its transmission (wages, profits, asset returns, consumption, taxable wealth accrual, WDT receipts); a GDP rise is not assumed to become revenue one for one.
2. **Output per lever:** the six's and the nine's median time to replace and never-share (both situations), fund and promise marks (310c's severity if merged), the bloc at year 30. And the **break-even**: the size of each effect at which the six replace in 50 years (median) and in 25 years.
3. **Combinations:** the efficiency dividend with base growth, and with shock dampening, at their break-evens; no other.

## Touches
`model/model_v3/levers.json`, the return and GDP draw module and `runner/`, `model-specs/coarse-effects-plan.md` (stage 1 specified), `model-specs/effects.md` (new, written before the code), `tests/model/model_v3/`, `lever_smoke.json` (one entry per lever), `results/effects-stage-one/` (new), its workflow. Names the layer, budget and tripwire rows (guru checklist).

## Stages
- S1: the spec note per lever and its transmission; push. S2: the levers, tests, smoke entries; zero equals today's (0 differences); push. S3: the study; dispatch with `[run]`; push. S4: read; break-even table; report; change report; pull request.

## Acceptance criteria
- Zero for every lever equals today's results; no lever alters another with it at zero.
- The break-even table for each lever, both situations, with run id, brief and commit.
- The report states that each effect is assumed, none estimated.

## Out of scope
Behavioural simulation, political durability (stage 3 of the plan), institutional stress (stage 4), and any claim that an effect is real.

## Progress (code)
- S1 done: model-specs/effects.md. S2 done: core/effects.py (+ replacement `spend`, runner Ctx.eff and core_run, levers.json keys, lever_smoke 10 entries, test_effects.py 8 tests, LAYER and budget rows, tripwire levers_sha256 re-pinned); rough local checks only (test_effects, test_budget, test_rules, six rough runs); the full checks run on the pull request. Next: S3 the study driver (results/effects-stage-one/run.py, tables.py, workflow), dispatch with [run]. Resume: branch code/311-economic-effect-scenarios.
