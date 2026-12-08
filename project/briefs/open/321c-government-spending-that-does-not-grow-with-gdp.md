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

## Progress, S1 to S3 (code, 2026-12-08)
- S1: spec note in `model-specs/effects.md` (the growth scalar, the ramp, where it enters, the three channels, today's spending share 36.82% of GDP (the pack's total row, fiscal year 2019) and the implied share at years 50 and 100 for each e), pushed before the code.
- S2: `effect_spend_elast` (default 1, range 0.5 to 1.5): `core/replacement.py` `factor()` and `Replacement.F` (None at e = 1, so today's arrays are untouched), `m1d`, `m1e`, the base receipts carry F; `core/effects.py` hands `elast` and the ramp to the rule with S1; `levers.json` (+ `levers_sha256` re-pinned in `project/restructure/move-tripwire-baseline.json`), `lever_smoke.json` (+1), tests E10 to E12 in `test_effects.py` (the two existing E1 and E8 assertions now read the lever's default 1 through `ef.DEFAULT`, since this is the one lever whose off value is 1), budget rows `core/effects.py` tests 120 to 150 and the Core group row and Total (tests 5,916).
- S3: `results/effects-spending/{run.py,tables.py}` and `.github/workflows/effects-spending.yml`. Cells: both situations, constant levy and tranche N 3, `fund_cost: government` (levers.json defaults), e on the nine-point grid, then packages (e at the 5-years-saved break-even alone, with S1 0.2 and debt 0.5, with T1 0.75, and each package alone). The gap is payers' wealth growth (`run['wbase']`) minus the growth of GDP x F, annualised to years 25, 50 and 100.
- Runs, all started, not read: study 48044711875 (code 321c effects-spending study, commit e53ddae7; the first, 48044502638, failed on an argument of the loader, fixed, no numbers); pull request 101 (draft) standard-checks 48044721401; timing-check 48044590559.
- Next (S4, a new session): `gh run view 48044711875 --log > run.log`; `python -I project/tools/decode_read.py run.log outdir`; check checks.json first (0 differences at e = 1, the 268c match, e = 0.5 live), then write `results/effects-spending/{tables.md,report.md}` (break-evens both signs, the gap, the package against the sum of its parts, the S1/e double count, e assumed and none estimated), the change report, mark the pull request ready, push.
- Update (2026-12-08, later): `standard-checks` 48045404445 and `timing-check` 48044590559 were red on `test_E5_the_fund_lines`: `fund_kw` added `spend` 0 and `elast` keys to the rule's spec where E5 expects only the keys that are set. Fixed in 7532139c (keys added only when non-default; the spec of every run that has S1 or e set is numerically the same, so no effect on study run 48044711875, not rerun). New: `standard-checks` 48047735088 and `timing-check` 48047726418, started, not read. A study workflow run 48047726861 shows for the same push without `[run]`; it is not the study, do not read it.

## Progress, S4 (code, 2026-12-08)
- Study run 48044711875 (commit e53ddae7) read with `decode_read.py`: checks all pass; no failed cell; three seeds per cell. Report `results/effects-spending/report.md`, tables `tables.md`.
- `standard-checks` 48047819519 and `timing-check` 48047726418 green on the branch head.

## Implementation notes

Change report
- Task: brief 321c, government spending that does not grow with GDP
- Files changed: `core/replacement.py` (growth factor F and ramp, `elast` keys); `core/effects.py` (lever `effect_spend_elast`, default 1); `levers.json`, `lever_smoke.json` (+ entry), `move-tripwire-baseline.json` (levers_sha256); `model-specs/effects.md` (S1-spend-elasticity); `model-specs/architecture.md` (budget rows); `tests/model/model_v3/test_effects.py` (E10 to E12); `results/effects-spending/*` and `.github/workflows/effects-spending.yml` (study).
- What is different now: the replaced revenue can grow at e times GDP growth (0.5 to 1.5, ramped in over 20 years); e = 1 is today, 0 differences. The study measures how large e would have to be.
- New or changed interfaces: lever `effect_spend_elast`; workflow `effects-spending`.
- Acceptance criteria: e = 1 unchanged (0 differences, tripwire, neutral check against 268c: a 236 / 2, b 193 / 0): met. Break-even e for the nine and the six, both situations, both signs, with run id, brief, commit: met (six: not reached in range in both situations, they are pace-floor bound; nine never to 10% / 5% in a: e 0.85 / 0.764 constant, 0.858 / 0.779 N3; to 40% above 1: 1.27 / 1.25; b: at base below, not reached above). Package row and double count named: met (e at max 0.5; overlap shown in political failure, sum of single effects 59.0 points vs 47.3 joint). Effects stated as assumed: met.
- Deviations from the brief: e* for the package is 0.5 (at max) because no e saves 5 years on the six.
- Risks / follow-ups: e is assumed, none estimated; the six are insensitive to e because of the pace floor (312c smooth rule may change that); break-evens depend on x.
- Instruction friction: none
- Verification: study 48044711875 read, checks pass; standard-checks 48047819519 and timing-check 48047726418 green; the first study loader failure (48044502638) fixed, no numbers; E5 fix in 7532139c has no effect on the run (no rerun).
- Overview sections likely needing an update: effects scenarios (spending elasticity result)
- Commit / branch: code/321-spending-elasticity, PR 101
