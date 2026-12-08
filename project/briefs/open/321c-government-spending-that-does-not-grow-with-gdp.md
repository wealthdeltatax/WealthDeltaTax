# 321: Government spending that does not grow with GDP: a spending-growth scalar

- **Status:** ready
- **Agent:** 3
- **Needs:** none
- **Length:** 4
- **Asks:** none; the author reads the break-even
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** 306c, 311c, 314c (done)
- **Read:** `model-specs/effects.md` (S1 `effect_spend_share`, `effect_debt_pct`: what 311c built, and what it did not); `model/model_v3/core/effects.py`; `results/effects-stage-one/report.md` (311c: the spending response cuts the nine's never-finish share but does not speed the six); `results/pace-of-replacement/report.md` (306c: the nine fail in (a) because payers' wealth grows 0.2 to 1.0% a year against GDP's 1.57%); `model-specs/coarse-effects-plan.md` (the author's predicted effects 3 and 5); `model-specs/comparator.md` (308c's ageing and automation drift on the other side)

## Goal
The author's hypothesis: government spending does not have to grow with GDP. The WDT's SWF lowers borrowing and so interest; lower tax burden on average households means less need for welfare, less stress and ill health, less dependence on pensions. 311c modelled a level cut: the replaced revenue is smaller by a fixed share from the first step (S1, 0 to 0.5), and a debt-service inflow. It did not model a spending path that grows more slowly than GDP, which is the thing that matters: the nine fail in (a) because the revenue to replace grows with GDP (1.57%) faster than payers' wealth (0.2 to 1.0%). If the revenue to replace grows more slowly, the gap narrows. Test it.

## Design
1. **The lever** `effect_spend_elast` e (default 1: today, the replaced revenue `b_k(t)` follows GDP one for one, 0 differences, every stored result unchanged): the growth of `b_k` is e times the year's GDP growth (the exponent form: `b_k(t) = b_k(0) x (G_t / G_0)^e`, with G the GDP index; with `constant` GDP, e times 1.57%). Range 0.5 to 1.5; e below 1 is the author's hypothesis, e above 1 the opposite sign (the ageing drift of 308c, spending rising faster than GDP). It applies on the existing ramp (`effect_ramp_years`, 20): the effect on the growth rate builds in over the ramp, since the claimed health and welfare effects take time.
2. **Separate channels, one scalar.** The author names three mechanisms (lower interest, lower welfare, lower health and pension need). The scalar does not split them; say in `effects.md` which of the existing levers carries the interest channel (`effect_debt_pct`, a level inflow) and why a growth scalar is the right shape for the welfare, health and pension channels, and give the size of e in the units the author can compare to evidence: the spending share of GDP at year 50 and 100 that each e implies against today's (state today's share and the year used).
3. **Study:** the 268c council, both situations, 200 paths by three seeds, 300 years, tranche N 3 and the constant levy beside it, `fund_cost: government`, the base cell of 311c (x 23.7 a, 49.4 b). Grid e in {0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5}. Report per cell: the six's and the nine's median time and never-share, fund failure, political failure, the bloc at year 30; the **gap** (payers' wealth growth against the growth of the replaced revenue) at years 25, 50 and 100.
4. **Break-evens (311c's targets):** the e at which the nine's never share in (a) falls to 10% and to 5% (base 19.5%); the e that saves 5 and 10 years on the six; "at base" and "not reached in range" printed, never extrapolated. The same for e above 1: the e at which the nine's never share in (a) reaches 40%, and whether the six stay finishing in every path.
5. **A spending package:** e at its break-even together with S1 0.2 and the debt inflow 0.5% (311c's levers), and with T1 0.75, to show whether the spending channels and the shock dampening add or overlap (state any double-count: S1 and e both lower the replaced revenue). Not a forecast.
6. State plainly that e is assumed, none estimated; and that the model measures how large e would have to be.

## Touches
`model/model_v3/core/effects.py` and the place the replaced revenue grows (find it: `core/revenue.py` or `core/replacement.py`, where `b_k(t)` follows GDP), `levers.json`, `lever_smoke.json` (one entry), `model-specs/effects.md` (written before the code), `tests/model/model_v3/test_effects.py` (e = 1 byte-equal; e = 0.5 over a constant GDP gives b growth of half the GDP's; the ramp), `results/effects-spending/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`), its workflow. Name the layer, budget and tripwire rows (guru checklist).

## Stages
- S1: the spec note; push. S2: the lever, tests, smoke entry (e = 1 equals today, 0 differences); push. S3: the study; dispatch with `[run]`; push. S4: read; report; change report; pull request.

## Acceptance criteria
- e = 1 unchanged (0 differences, tripwire, neutral check against 268c).
- The break-even e for the nine and for the six in both situations, both signs, with run id, brief and commit.
- The package row and any double-count named; effects stated as assumed.

## Out of scope
Splitting e into interest, welfare, health and pension (no data in the pack), a political model of the spending cut, the headline (288c).
