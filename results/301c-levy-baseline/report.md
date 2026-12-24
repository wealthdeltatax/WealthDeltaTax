# 301c: the corporate levy in the baseline. The fund failure, the phase-in and the net levy to use

Runs (brief 301c, council 268c, scenario none, 1,000 paths by seeds 20261118, 20261125, 20261201 unless stated): S1 47710463134 (commit 858ad5a2); S3 map 47773271013 (82552b3c, read first without tables) and its rerun with tables 47791719923 (57c24ca1; same code, same seeds, same cells), the figures below are the rerun's. Stored in `stage1-run47710463134/` and `stage3-run47791719923/`. A fund failure is the first year with an unpaid refund or cost (`insolvent_year > 0`; the 293c definition `fund_fail > 0` gives the same count in every cell of the ruling). Net levy N is the 100-year mean net receipt at full phase (K = N / 6.090, the calm unit levy of 3,000 paths). The phase is `levy_phase: ramp` (net, gross and credit times `min(t / P, 1)`); `with_retirement` is not built (the share retired is a result of the run, not an input: `model-specs/corporate-levy.md`, Phase-in).

## 1. Where the failures come from

**Three causes, in the brief's order** (exclusive shares of the failing paths, S1 `tables.md`, K 0, situation a unless stated):

| pace x | failure | slow fill (the fund empty when the first refunds fall due) | loss-year run (a zero-levy year in the five before) | pace rule not holding (L at or above L* at the start) | other |
|---:|---:|---:|---:|---:|---:|
| 5 | 23.0% | 100% | 0% | 0% | 0% |
| 10 | 23.4% | 98% | 1% | 0% | 0% |
| 15 | 32.9% | 70% | 21% | 0% | 9% |
| 20 | 55.2% | 42% | 42% | 0% | 16% |
| 25 | 71.8% | 32% | 49% | 0% | 19% |

- **A slow fill dominates at low pace, and it is a year-2 failure.** At x 5 and 10, 22 to 23% of paths in (a) and 3.8% in (b) fail, with first year p10 / p50 / p90 of 2 / 2 / 4; in 97% of them the fund is empty at the start of the failing year and in 100% the failing year is a zero-levy year. This is the same for every K from 0 to 0.80 (22.3 to 23.4%) and for every phase (map, x 10: 22.3 to 23.4%), and it is 0.0% with the constant 2.82% levy. The cause as the cell shows it: the fund is empty when the first crash's refunds fall due. A larger K does not remove it; the tranche levy pays nothing in a loss year, and the failing year is a loss year.
- **A run of loss years takes over as the pace rises and K is small.** At x 20 it is 42% of the failures at K 0 and 8% at K 0.80; at x 25 49% and 27%. With larger K the slow-fill share rises (K 0.80, x 20: 89%), because the fund survives the later loss runs.
- **The pace rule not slowing in time is not a cause:** 0% in every cell of both situations (L at or above L* at the start of the failing year never happens).
- (b) has only the year-2 failure, 3.7 to 3.8% for every K and pace up to 20.

**The ruling's cells (K 0, situation a, 3,000 paths each).** Fund failure 34.7% (x 16), 34.9% (16.6), 42.1% (16.94), 42.6% (17.5); the two definitions are equal in every cell; political failure rises with it, 21.2, 21.8, 30.9, 31.8%. So 293c's 33% (read at x 15 to 16.6) and S1's 42.2% (at 16.94) are the same rule on the two sides of a jump of 7 points between x 16.6 and 16.94, not two definitions of failure. What causes the jump in the pace rule was not investigated. This report uses `insolvent_year > 0`.

**The early check** (constant levy 0% at 23.4 a, 48.5 b; K 0 at 16.9 / 35.6: 42.2% a, 12.3% b against 293c's 33% and 12%): the constant levy and (b) agree; (a) differs by the jump above.

## 2. The phase-in

`levy_phase: fixed` is today's levy bit for bit and `ramp` with P 0 equals `fixed` (S2, tests green in `standard-checks`). The ramp lowers the net receipt in the first years (decade-1 share of inflow at N 3: 2.99 at P 0, 1.65 at P 10, 0.82 at P 20, 0.55 at P 30) and the mean over 100 years (2.57 at P 30). It does not move the year-2 failure (22.7 to 23.0% at x 10, N 3). Its effect on the 75%-line pace is small and mixed: in (a) N 3 the pace falls from 22.7 (P 0) to 20.8 (P 30), the nine finishing 48.5% to 31.1%; in (b) from 46.1 to 43.6. A slower phase never gives more in the first decades and costs the nine in (a).

## 3. The map (net levy N x ramp P, at the 75% line; full table in `stage3-run47791719923/tables.md`)

Situation a (P 0): N 0: pace 16.7, fund failure 42.0%, six 48 years (95.9% finish), nine never; N 0.5: 16.7, 36.9%, six 48; N 1: 18.4, 35.8%, six 47, nine 3.4% finish; N 2: 19.9, 30.8%, six 47, nine 11.8%; N 3: 22.7, 35.2%, six 39, nine 48.5% (median 86); constant 2.82%: 23.2, 0.1%, six 39, nine 52.2% (median 85). Situation b (P 0): N 0: 34.7, 11.7%, six 22, nine 89.4% (median 52); N 1: 39.5, 11.3%; N 2: 43.6, 11.1%, nine 94.8% (45); N 3: 46.1, 9.5%, six 21, nine 96.3% (44); constant: 47.6, 0.0%, six 21, nine 96.1% (44). The gross drain on companies: N 3 is 3.18% of GDP (P 0) against today's 2.89%; N 2 is 2.08, N 1 is 1.08, N 0.5 is 0.58; the constant levy is 2.82. At fixed x 20 in (a) the fund failure falls from 55.2% (K 0) to 50.4, 45.3, 37.0 and 31.9% as N rises to 0.5, 1, 2, 3 (P 0).

**Beneficiary bloc (M16, 200 paths).** The first year above 50% is 8.3 to 8.4 (a) and 14.7 to 15.8 (b) for every case; at year 100 the six's bloc is 78.2% (a) and 70.0% (b) in every case, the nine's is 88.4 to 92.3% (a) against 83.2 to 83.5% (b). The levy and the ramp change the bloc by a few points at year 30 and nothing at year 100.

## 4. Recommendation (for the author to confirm)

No net levy on the tranche rule removes the fund failure at the 75% line in (a): it stays 31 to 37% for every N above 0 (the year-2 failure is not a function of N). The constant 2.82% levy removes it (0.0 to 0.1%), because it pays from year 1 whatever the fund holds. So the baseline needs a statement of the early years, not only a level. Three points a baseline could report:
1. **N 3 (net 3% of GDP at full phase, P 0).** It matches the constant levy's receipts and results (pace 22.7 a / 46.1 b, six 39 / 21 years, nine finishing in 48.5 / 96.3% of paths), but the gross drain, 3.18%, is above today's 2.89%, and the year-2 failure remains (22.4% at x 10 in (a)).
2. **N 2 (gross 2.08% of GDP, within today's business taxes).** Six at 47 / 21 years; the nine finish in 11.8% (a) and 94.8% (b) of paths; fund failure at x 20 in (a) 37.0%.
3. **N 1 or under (gross 1.08%).** Only for a baseline that does not need the nine within 100 years in (a) (3.4% finish; (b) 92.9%): the six still finish in 47 / 22 years.

Do not choose a ramp for revenue: P 10 to 30 only delays receipts and costs the nine in (a). A baseline that must keep the fund solvent at x 10 needs more than a level: that is a new question (the year-2 refunds against an empty fund), not answered here.

## Limits
- Scenario none; the 268c council; two situations; bloc on 200 paths of the first seed. The 300-year extension of the map (295c's horizon) was run (`h300.jsonl` of run 47773271013) but not printed in the rerun's tables and is not used here.
- The ruling's jump between x 16.6 and 16.94 is shown, not explained.
