# 229c: why p and n move no outcome in the 217c screen

**Trace only; no model change; no register measure changed.** Driver `trace.py` (fresh `core_run` runs with the yearly records kept; the 217c driver's setup imported), results `trace.json`. Points: legacy and household arm, x = 2% and 5%, E0 and E1, `median_mid`, the 217c schedule, 200 paths, seed 20261118, o = 20 bp. p = 0.5 against 1.0 at n = 3; n = 0 (and 1) against 3 at p = 0.75. Paired means the same paths (same seed): a comparison per path, not of two means. Commit: see `git log` of this branch.

## 1. What political failure is, from the code

- `unmet = D_t - cash - (what L pays)`: the year's replacement demand `D_t` (the revenue of the taxes already cut, `hook.demand(t)`) less what cash and then L can pay, `model/model_v3/core/waterfall.py` lines 102 to 110 (`replace()` returns `D - pay - rL`); it is computed every year, before the planned and extra cuts of that year are drawn.
- The political failure flag of a year is `unmet > TOL` (`waterfall.py` line 144); `political_year` is the first such year and `political_n` the count (line 164 names the first `unmet_year`). The **political failure share** of the screen is the share of paths with `political_n > 0`: **any year in 100 with a replacement shortfall, a binary per path** (spec section 9: "P3 = 0").
- The pause is `L < p L*` with L after step 6 and before the planned draw (`replacement.py` line 92); it zeroes only the planned and extra cut of **that** year (`replacement.py` line 94), not the demand `D_t`, which is already committed by earlier cuts.
- So a pause can **move** a shortfall to a later year or **shrink** it by deferring future cuts, but it cannot remove a shortfall that earlier cuts already committed. And a shortfall that is only delayed by a few years still counts as a failure in a 100-year binary.

## 2. Paired per-path comparison, p = 0.5 against 1.0 (n = 3, p-pair)

Cells: the share of the 200 paths in which the quantity differs between the two runs.

| arm, x, case | paused years differ | first pause differs | first unmet year differs | unmet size (£bn) differs | **failure differs** | paused years change, failure not | failure share p 0.5 / 1.0 |
|---|--:|--:|--:|--:|--:|--:|--:|
| legacy x2 E0 | 38% | 38% | 14% | 34% | 0.5% | 38% | 34 / 34 |
| legacy x2 E1 | 71% | 60% | 18% | 63% | 0% | 71% | 100 / 100 |
| legacy x5 E0 | 70% | 70% | 35% | 70% | 0% | 70% | 70 / 70 |
| legacy x5 E1 | 70% | 60% | 26% | 64% | 0% | 70% | 100 / 100 |
| household x2 E0 | 22% | 22% | 6.5% | 18% | 0% | 22% | 18 / 18 |
| household x2 E1 | 56% | 52% | 18% | 54% | 0% | 56% | 100 / 100 |
| household x5 E0 | 77% | 77% | 30% | 75% | 0% | 77% | 75 / 75 |
| household x5 E1 | 56% | 53% | 28% | 56% | 0% | 56% | 100 / 100 |

## 3. Paired per-path comparison, n = 0 against 3 (p = 0.75)

| arm, x, case | n term sets L* in years: n = 0 / 1 / 3 (mean) | L* differs (n 0 vs 3) | paused years differ | fill year differs | **failure differs** | years below target (mean) n = 0 / 3 |
|---|--:|--:|--:|--:|--:|--:|
| legacy x2 E0 | 0 / 15 / 63 | 100% | 36% | 0% | 0% | 11.5 / 12.7 |
| legacy x2 E1 | 0 / 61 / 91 | 100% | 50% | 0% | 0% | 91.6 / 91.9 |
| legacy x5 E0 | 0 / 31 / 78 | 100% | 70% | 0% | 0% | 39.1 / 41.3 |
| legacy x5 E1 | 0 / 60 / 91 | 100% | 48% | 0% | 0% | 91.7 / 92.0 |
| household x2 E0 | 0 / 6 / 60 | 100% | 20% | 0% | 0% | 5.1 / 5.7 |
| household x2 E1 | 0 / 44 / 92 | 100% | 42% | 0% | 0% | 92.0 / 92.2 |
| household x5 E0 | 0 / 19 / 78 | 100% | 76% | 0% | 0% | 36.4 / 39.1 |
| household x5 E1 | 0 / 44 / 92 | 100% | 40% | 0% | 0% | 92.0 / 92.2 |

## 4. What p and n do, in numbers (candidate measures at both p)

| arm, x, case | first pause (median yr) p 0.5 / 1.0 | first unmet year (median) | pause leads first unmet by (yrs, p 0.5) | first unmet year moves by (yrs, 1.0 vs 0.5) | unmet size mean (£bn) 0.5 / 1.0 | years below L target 0.5 / 1.0 | planned cut drawn (£bn) 0.5 / 1.0 | six taxes replaced by year 50 (share) |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| legacy x2 E0 | 64.0 / 59.5 | 65.5 / 66.0 | 3.6 | 0.9 | 3894 / 3605 | 12.8 / 12.7 | 410 / 405 | 0.88 / 0.88 |
| legacy x2 E1 | 11.0 / 8.0 | 13.0 / 13.0 | 3.5 | 0.0 | 56268 / 56839 | 91.9 / 91.9 | 16 / 9 | 0.98 / 0.98 |
| legacy x5 E0 | 38.0 / 34.0 | 42.0 / 43.0 | 3.4 | 1.2 | 15020 / 13772 | 41.4 / 41.1 | 461 / 450 | 0.98 / 0.97 |
| legacy x5 E1 | 11.0 / 8.0 | 13.0 / 13.0 | 3.5 | 0.3 | 55339 / 56608 | 92.0 / 91.9 | 37 / 24 | 0.98 / 0.97 |
| household x2 E0 | 75.0 / 72.0 | 76.0 / 76.0 | 3.1 | 0.5 | 1702 / 1604 | 5.7 / 5.7 | 436 / 434 | 0.89 / 0.89 |
| household x2 E1 | 9.0 / 9.0 | 13.0 / 13.0 | 4.0 | -0.1 | 40577 / 40906 | 92.2 / 92.1 | 15 / 9 | 0.99 / 1.00 |
| household x5 E0 | 49.0 / 45.0 | 52.0 / 53.0 | 2.8 | 1.1 | 14101 / 12856 | 39.2 / 38.8 | 473 / 459 | 1.00 / 0.99 |
| household x5 E1 | 9.0 / 9.0 | 13.0 / 13.0 | 4.0 | 0.1 | 39937 / 40348 | 92.3 / 92.2 | 35 / 23 | 0.99 / 0.99 |

Read: with p = 1.0 the pause starts 5 to 8 years earlier than with 0.5 on average per path (E0; about 2 at E1), but the first unmet year moves by only 0.5 to 1.2 years (E0), and the unmet size by 6 to 9%. At p = 0.5 the first pause comes only 3 to 4 years before the first unmet year, on every point.

## 5. Answer: (c) neither by construction alone nor inert: both, with the cause found

(a) **By construction the failure measure cannot see them.** Political failure is a binary over 100 years. p changes the paused years in 22 to 77% of paths (E0) and 56 to 71% (E1) and the first unmet year in 6 to 35%, but the failure verdict itself in 0 to 0.5% of paths (one path in 200, legacy x = 2%, E0). Under E1 it is saturated at 100% in both runs, so no pause level could show. n likewise sets L* in 100% of paths (L* differs from the n = 0 run in every path) and changes the paused years in 20 to 76%, with 0% change in failure.

(b) **And the pause is a weak brake in this schedule, so the outcomes it feeds change little.** The first pause comes only 3 to 4 years before the first unmet year (p = 0.5): L is drawn down by the committed demand `D_t` faster than L* can be kept, then falls under p L* shortly before it runs out. Raising p to 1.0 brings the pause forward by 5 to 8 years (E0), but the fill ends in year 6 and the planned step is x a year, so without a pause the six taxes are complete at about year 26 (x = 5%) and 56 (x = 2%), while the first pause comes at a median year 34 to 49 (x = 5%) and 59.5 to 75 (x = 2%): after the six are complete (the share replaced at year 50 is 0.88 to 0.89 at x = 2% and 0.98 to 1.0 at x = 5%). What is left to defer is phase two and the growth of the demand with GDP. The first unmet year moves by at most 1.2 years and the unmet size by 6 to 9% (E0). Under E1 the pause starts in years 8 to 11, inside the fill-to-cut period, and does defer cuts (planned cut drawn, mean: 16 £bn at p 0.5 against 9 at p 1.0, legacy x = 2%), but failure is already certain.

n: the n term raises L* (it sets L* in 60 to 92% of years at n = 3), so the fund holds more L in the good years and is below target for about one year more in the mean (legacy x = 2%, E0: 11.5 years at n = 0 against 12.7 at n = 3; the section 3 table has every pair); the **fill year is the same in every path** because D = 0 during the fill (the n term is zero before the first cut). Failure does not change because L, whatever its target, is spent by the committed demand.

**What I could not trace.** (i) Whether a different schedule (a smaller phase-one x, or phase two later) would give the pause something to defer; only x = 2% and 5% were traced. (ii) The exact mechanism by which L falls under p L* only 3 to 4 years before it empties (the yearly L, L* and D series are in the records but I did not trace single paths year by year). (iii) The x = 10% and 1% points; nothing here says p stays inert there.

## 6. Candidate measures that would see p and n (flagged as candidates, not added to the register)

All computed from the same runs; values at p = 0.5 and 1.0 are in section 4.

| Candidate | Sees p? | Sees n? | Note |
|---|---|---|---|
| Paused years, mean (share of the 100) | yes: 11.7 against 12.6 (legacy x = 2%, E0), 89.1 against 91.8 (E1) | yes: 11.3 (n = 0) against 12.1 (n = 3) | already a column in the screen |
| First unmet year (median, among failing paths) | small: 65.5 against 66 (E0 legacy x = 2%) | small | the shift per path is 0 to 1.2 years |
| Unmet size, summed £bn, mean | yes at E0: 15,020 against 13,772 (legacy x = 5%) (8%) | not shown here | the size is recorded; not a failure count |
| Cut deferred: planned cut drawn, £bn | yes at E1: 37 against 24 (legacy x = 5%) | not shown here | a measure of how much the pause withholds |
| Years below the L target | no: 12.75 against 12.66 | yes: 11.5 (n = 0) against 12.7 (n = 3) | sees n, not p |

The measures that see p are **paused years** (already recorded), **unmet size** and, under E1, the **planned cut drawn**; a measure that sees both is not among these. These are candidates for a later screen; none is in the register.

## 7. Reproduce

`NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/229c-p-trace/trace.py` (about 3 minutes); output `trace.json`.
