# 268c: the hypothetical governing council, combined test

Study run **47515711843** (brief 268c, commit `e7954f31`, 2026-12-05), read by run 47516754226. Artifact `council-scenario-results` (id 15931411177, zip `sha256:84c1b64136344adf2422d011304342415548574c6d57781d443dcb10038781a2`). Every figure below is from that run unless it says otherwise. Driver `run.py`, `merge.py`; all outputs in `tables.md`; the two full-run records are `results/181c-final-run/2026-12-05-run6/` (situation a) and `-run7/` (b). Analysis only: nothing under `model/` changed.

**Success** is political success, the share of paths with no unmet committed replacement in any year. The 75% line is a screening line, not an acceptable level.

## Verdicts

| | (a) 1.1% growth, net financial and pension | (b) 2.1% growth, all four classes |
|---|---|---|
| a route at the 75% line, base scenario | yes, thinly | yes |
| pace x (see "The pace") | just under 25 (full run at 23.7) | just under 50 (full run at 49.4) |
| success, 10,000 paths (95% interval) | 75.7% (74.8 to 76.5) | 79.7% (78.9 to 80.5) |
| fund failure | 0.2% | 0.0% |
| six replaced, years from schedule start, p10 / median / mean / p90 | 33 / 39 / 41 / 54 | 20 / 21 / 21 / 22 |
| nine replaced, same; never within 100 years | 76 / 84 / 84 / 92; **46%** | 41 / 42 / 47 / 63; 4% |
| median payer, net WDT in life, % of wealth a year (short horizon, mean) | 0.29 | 0.44 |
| wealth-tax / income-tax equivalent (short horizon, mean) | 1.50% of wealth / 15.6% of income | 1.82% / 19.8% |
| success under A1 / A2 / A3 / A4 | **70 / 59** / 88 / **58** | **18 / 47 / 18 / 45** |
| holds in the adverse scenarios? | no (only A3) | no (none of the four) |

**In words.** In the base scenario both situations have a route that clears the 75% line with almost no fund failure, and the council (G1 plus the stall hold) does much better than the passive base at the same pace (75.7% against 43.0% in a, 79.7% against 63.7% in b). Neither route is robust: one path in four to five has an unmet year even in the base, and most adverse scenarios push success under the line, in (b) far under it. In (a) the nine are not reached within 100 years on nearly half the paths.

## Which single lever mattered most
One lever removed at a time, first 1,000 paths, same x. A share on 1,000 paths has a 95% interval of about ±2.7 points; paired intervals were not computed.

| removed or changed | (a) success, base (A3) | (b) success, base (A3) |
|---|---|---|
| nothing (council) | 76.4 (89.4) | 80.7 (16.6) |
| levy 2.82 to 0% of GDP | 44.1 (39.6); fund failure 59.7% | 64.6 (2.4); fund failure 19.6% |
| stall hold | 50.4 (0.2) | 78.8 (0.0) |
| G1 | 65.9 (71.9) | 65.9 (1.0) |
| phase two off | 98.9 (98.1) | 100.0 (87.3) |
| order: parallel at x / 6 | 90.3 (69.0) | 100.0 (37.8) |
| levy 4% of GDP | 86.4 (96.9) | 86.6 (31.2) |

- **(a): the corporate levy** (without it success falls 32 points and the fund fails on 60% of paths). Of the council's own rules, the **stall hold** (26 points; 89 points under A3).
- **(b): the levy and G1 about equally** (16 and 15 points; not separable at this size). The hold hardly matters in the base. Under A3 it is phase two that fails: without it success is 87.3%, not 16.6%.
- The levy is a held input (2.82% of GDP, no incidence in the model: 270c), not something the model shows a council can deliver.
- Phase two off and the parallel order raise success, but neither replaces the nine within 100 years, so neither is a like-for-like alternative.

## The retirement order, and a warning about it
**One tax at a time, smallest receipts first** (inheritance tax, stamp duties, CGT, business rates, council tax, corporation tax). Reason: 266c found it has the best D profile of the five one-at-a-time orders (lowest early D, highest success and delivered replacement); at equal pound pace the order does not matter at all; the decisions line of 2026-12-05 says to use it here.

**This run does not show it is better than the model's parallel rule.** With the same council, parallel at x / 6 gave higher success *and* replaced the six sooner (a: 90.3%, median 34 years against 39; b: 100%, 16 against 21; `tables.md`). The passive parallel base `P0par` (10,000 paths) is 66.8% (a) and 99.7% (b) against 43.0% and 63.7% for the passive one-at-a-time base. The likely cause, **not isolated by a run**, is phase two: it moves at 0.1 x, and x here is the step of one tax, about six times the parallel x, so phase two runs about six times faster. The brief fixed "m 0.1 of x"; whether it meant that is for the author. `P0par` is also not at exactly the same scheduled time (a: 26 against 30 years; b: 13 against 18, because steps are whole years).

## The pace
| | (a) | (b) |
|---|---|---|
| solved x*, seed 20261118 (bootstrap 95%) | 23.7 (23.2 to 24.0) | 49.5 (49.2 to 49.7) |
| solved x*, second seed 20261125 | 23.6 (23.3 to 23.8) | 49.3 (49.0 to 49.7) |
| success at x just under the step (local probe, 1,000 paths) | x 24.9: 75.8% | x 49.9: 80.4% |
| success at the step | x 25: 63.3% | x 50: 67.7% |

**The solve understates the largest x.** A tax retires in ceil(100 / x) whole years, so success jumps at x = 25 and x = 50. The solve interpolated linearly across the jump. The largest x at 75% is just under 25 and just under 50 (`probe.py`, `step-probe.txt`; run by hand on the study's code, commit `03c94a0`, same `run.py` as `e7954f31`). **The bootstrap intervals above are of the interpolated crossing, not of that largest x, and should not be read as its interval.** In (a) the margin at x 24.9 is 0.8 points on 1,000 paths, so the true boundary there could also be lower. The full runs were not repeated: 23.7 and 49.4 take the same number of years per tax as 24.9 and 49.9 and their success differs by 0.6 and 0.3 points. Scheduled time for the six is 30 years (a) and 18 (b).

## Scenarios and levy
Success, % (fund failure, %), council, 10,000 paths. A1 zero growth years 30 to 49; A2 a 30% fall in year 40; A3 growth 0.5% a year, years 20 to 59; A4 20% falls in years 30 and 60.

| | none | A1 | A2 | A3 | A4 |
|---|---|---|---|---|---|
| (a) | 75.7 (0.2) | 70.0 (0.3) | 59.4 (0.7) | 88.3 (0.0) | 57.8 (0.4) |
| (b) | 79.7 (0.0) | 18.5 (2.1) | 47.1 (0.4) | 17.6 (1.1) | 45.4 (4.1) |

(a) does better under A3 than in the base because the hold slows nearly every path there (six replaced in a median 72 years against 39). Levy 0 / 2.82 / 4% of GDP, base, 1,000 paths: (a) 44.1 / 76.4 / 86.4; (b) 64.6 / 80.7 / 86.6.

## Welfare at priced risk (271c)
One-asset model at each situation's median revenue level (0.764% and 1.194% of wealth a year), not a path distribution, and the same for every council setting. Certainty-equivalent wealth against no tax, basis points (nearer zero is better), at price of risk 0 / 0.2 / 0.5 / 1:

| | flat WDT | progressive WDT | cheapest |
|---|---|---|---|
| (a) | -1587 / -1998 / -2964 / out of reach | -1394 / -1888 / -3041 / out of reach | CGT deferral -1241, -1569; consumption -2286; stock -3243 |
| (b) | -2913 / -3880 / -6038 / out of reach | -2495 / -3703 / -6158 / out of reach | CGT deferral -1814, -2470; consumption -3647; stock -6344 |

Neither WDT is the cheapest system at any price in either situation.

## Headline results: p10 / median / mean / p90 over paths, base scenario, 10,000 paths
Shares of paths (success, fund failure) have no distribution; they are above with intervals. All decades, all scenarios and the other measures are in `tables.md` and the records. "Never" is the share of paths where a time is not reached; the four statistics are over the others.

### Situation a: 1.1% growth, net financial and pension (x 23.7)

| measure | council p10 / median / mean / p90 | P0 | G1 alone |
|---|---|---|---|
| years to replace the six, from the schedule start | 33 / 39 / 41 / 54 (never 0%) | 30 / 30 / 30 / 30 | 32 / 33 / 33 / 34 (never 0%) |
| years to replace the nine | 76 / 84 / 84 / 92 (never 46%) | 73 / 73 / 73 / 73 (never 48%) | 75 / 76 / 76 / 77 (never 45%) |
| reform year the six are done | 38 / 44 / 47 / 59 (never 0%) | 34 / 35 / 35 / 37 | 38 / 38 / 39 / 40 (never 0%) |
| L, % of GDP, year 10 | 35 / 59 / 65 / 103 | 34 / 58 / 64 / 102 | 35 / 59 / 65 / 103 |
| L, % of GDP, year 30 | 147 / 286 / 345 / 616 | 118 / 261 / 320 / 590 | 132 / 278 / 338 / 613 |
| L, % of GDP, year 50 | 209 / 539 / 754 / 1,541 | 32 / 367 / 585 / 1,384 | 87 / 442 / 665 / 1,505 |
| L, % of GDP, year 100 | 0 / 972 / 2,944 / 7,842 | 0 / 20 / 1,974 / 5,815 | 0 / 94 / 2,327 / 6,711 |
| L over L*, year 10 | 1.9 / 2.5 / 2.6 / 3.2 | 1.9 / 2.5 / 2.5 / 3.2 | 1.9 / 2.5 / 2.6 / 3.2 |
| L over L*, year 30 | 8.5 / 11.6 / 12.2 / 16.2 | 6.9 / 10.7 / 11.1 / 15.5 | 7.7 / 11.3 / 11.8 / 16.2 |
| L over L*, year 50 | 7.6 / 18.3 / 19.8 / 32.1 | 0.7 / 7.6 / 11.0 / 24.0 | 2.0 / 10.2 / 13.6 / 27.6 |
| L over L*, year 100 | 0.0 / 10.2 / 20.9 / 61.4 | 0.0 / 0.3 / 12.9 / 48.5 | 0.0 / 1.0 / 15.6 / 55.4 |
| share of the six replaced, year 30 | 0.11 / 0.36 / 0.33 / 0.47 | 0.52 / 0.58 / 0.59 / 0.68 | 0.37 / 0.47 / 0.45 / 0.47 |
| share of the six replaced, year 50 | 0.52 / 1.00 / 0.89 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 |
| share of the six replaced, year 100 | 1.00 / 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 |
| share of the nine replaced, year 30 | 0.03 / 0.09 / 0.08 / 0.12 | 0.13 / 0.15 / 0.15 / 0.18 | 0.10 / 0.12 / 0.12 / 0.12 |
| share of the nine replaced, year 100 | 0.59 / 1.00 / 0.88 / 1.00 | 0.50 / 1.00 / 0.84 / 1.00 | 0.49 / 1.00 / 0.85 / 1.00 |
| P14a unmet years | 0 / 0 / 4 / 16 | 0 / 13 / 18 / 44 | 0 / 0 / 13 / 38 |
| P14b unmet share of committed | 0.00 / 0.00 / 0.06 / 0.27 | 0.00 / 0.18 / 0.22 / 0.53 | 0.00 / 0.00 / 0.17 / 0.48 |
| P14c shortfall, % of GDP-years | 0 / 0 / 44 / 197 | 0 / 198 / 231 / 557 | 0 / 0 / 164 / 456 |
| P14d first unmet year | 73 / 87 / 86 / 97 (never 76%) | 51 / 65 / 67 / 88 (never 43%) | 57 / 71 / 72 / 90 (never 50%) |
| P14d share of last 30 years unmet | 0.00 / 0.00 / 0.12 / 0.53 | 0.00 / 0.37 / 0.44 / 1.00 | 0.00 / 0.00 / 0.36 / 1.00 |
| wealth-tax equivalent M2, % of wealth, short horizon | 0.92 / 1.45 / 1.50 / 2.13 | 0.92 / 1.45 / 1.50 / 2.13 | 0.92 / 1.45 / 1.50 / 2.13 |
| income-tax equivalent M2b, % of income, short horizon | 11.3 / 14.7 / 15.6 / 21.0 | 11.3 / 14.7 / 15.6 / 21.0 | 11.3 / 14.7 / 15.6 / 21.0 |
| median payer, net WDT % of wealth, short horizon | 0.15 / 0.27 / 0.29 / 0.45 | 0.15 / 0.27 / 0.29 / 0.45 | 0.15 / 0.27 / 0.29 / 0.45 |
| non-payer saving M4b, decile 1, % of income, year 30 | 0.8 / 0.8 / 3.1 / 5.8 | 5.8 / 13.1 / 10.2 / 13.1 | 5.8 / 5.8 / 5.7 / 5.8 |
| non-payer saving M4b, decile 5, year 30 | 0.8 / 0.8 / 1.5 / 2.5 | 2.5 / 5.0 / 4.0 / 5.0 | 2.5 / 2.5 / 2.4 / 2.5 |
| non-payer saving M4c, median worker, £ a month, year 30 | 35 / 35 / 67 / 110 | 110 / 219 / 176 / 219 | 110 / 110 / 108 / 110 |
| end state: WDT receipts, multiple of today's income tax, years 91-100 | 0.18 / 0.95 / 1.24 / 2.63 | 0.18 / 0.95 / 1.24 / 2.63 | 0.18 / 0.95 / 1.24 / 2.63 |
| end state: revenue replaced, same multiple, year 100 | 1.73 / 2.87 / 2.58 / 2.97 | 1.50 / 2.97 / 2.50 / 2.97 | 1.44 / 2.97 / 2.51 / 2.97 |

### Situation b: 2.1% growth, all four classes (x 49.4)

| measure | council p10 / median / mean / p90 | P0 | G1 alone |
|---|---|---|---|
| years to replace the six, from the schedule start | 20 / 21 / 21 / 22 | 18 / 18 / 18 / 18 | 20 / 21 / 21 / 22 |
| years to replace the nine | 41 / 42 / 47 / 63 (never 4%) | 39 / 39 / 45 / 71 (never 1%) | 41 / 42 / 47 / 66 (never 4%) |
| reform year the six are done | 26 / 26 / 27 / 28 | 22 / 23 / 23 / 24 | 26 / 26 / 27 / 28 |
| L, % of GDP, year 10 | 51 / 84 / 90 / 137 | 50 / 82 / 88 / 135 | 51 / 84 / 90 / 137 |
| L, % of GDP, year 30 | 192 / 405 / 486 / 871 | 142 / 346 / 425 / 798 | 190 / 405 / 485 / 871 |
| L, % of GDP, year 50 | 82 / 587 / 911 / 2,149 | 0 / 400 / 717 / 1,852 | 65 / 574 / 899 / 2,143 |
| L, % of GDP, year 100 | 228 / 2,092 / 4,643 / 11,418 | 152 / 1,505 / 3,773 / 9,468 | 219 / 2,044 / 4,595 / 11,355 |
| L over L*, year 10 | 1.9 / 2.5 / 2.5 / 3.1 | 1.8 / 2.4 / 2.4 / 3.0 | 1.9 / 2.5 / 2.5 / 3.1 |
| L over L*, year 30 | 4.9 / 8.0 / 8.3 / 11.8 | 3.0 / 6.6 / 6.8 / 10.6 | 4.9 / 8.0 / 8.3 / 11.8 |
| L over L*, year 50 | 1.0 / 6.2 / 9.0 / 19.2 | 0.0 / 4.2 / 7.0 / 16.7 | 0.8 / 6.0 / 8.9 / 19.3 |
| L over L*, year 100 | 1.0 / 9.5 / 16.0 / 41.2 | 0.7 / 6.5 / 12.8 / 35.1 | 0.9 / 9.3 / 15.9 / 41.1 |
| share of the six replaced, year 30 | 1.00 / 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 |
| share of the six replaced, year 50 | 1.00 / 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 |
| share of the six replaced, year 100 | 1.00 / 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 |
| share of the nine replaced, year 30 | 0.33 / 0.40 / 0.38 / 0.40 | 0.48 / 0.51 / 0.50 / 0.55 | 0.33 / 0.40 / 0.38 / 0.40 |
| share of the nine replaced, year 100 | 1.00 / 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 / 1.00 |
| P14a unmet years | 0 / 0 / 2 / 11 | 0 / 0 / 6 / 21 | 0 / 0 / 3 / 12 |
| P14b unmet share of committed | 0.00 / 0.00 / 0.01 / 0.06 | 0.00 / 0.00 / 0.03 / 0.12 | 0.00 / 0.00 / 0.02 / 0.07 |
| P14c shortfall, % of GDP-years | 0 / 0 / 27 / 115 | 0 / 0 / 67 / 253 | 0 / 0 / 31 / 130 |
| P14d first unmet year | 51 / 62 / 64 / 82 (never 80%) | 42 / 52 / 55 / 74 (never 64%) | 49 / 61 / 63 / 82 (never 78%) |
| P14d share of last 30 years unmet | 0.00 / 0.00 / 0.04 / 0.13 | 0.00 / 0.00 / 0.06 / 0.27 | 0.00 / 0.00 / 0.04 / 0.17 |
| wealth-tax equivalent M2, % of wealth, short horizon | 1.39 / 1.76 / 1.82 / 2.30 | 1.39 / 1.76 / 1.81 / 2.30 | 1.39 / 1.76 / 1.82 / 2.30 |
| income-tax equivalent M2b, % of income, short horizon | 14.6 / 18.8 / 19.8 / 26.4 | 14.6 / 18.8 / 19.8 / 26.4 | 14.6 / 18.8 / 19.8 / 26.4 |
| median payer, net WDT % of wealth, short horizon | 0.27 / 0.42 / 0.44 / 0.63 | 0.27 / 0.42 / 0.44 / 0.63 | 0.27 / 0.42 / 0.44 / 0.63 |
| non-payer saving M4b, decile 1, % of income, year 30 | 17.1 / 17.1 / 17.1 / 17.1 | 17.1 / 17.1 / 17.1 / 17.1 | 17.1 / 17.1 / 17.1 / 17.1 |
| non-payer saving M4b, decile 5, year 30 | 9.0 / 9.0 / 8.9 / 9.0 | 9.0 / 9.0 / 9.0 / 9.0 | 9.0 / 9.0 / 8.9 / 9.0 |
| non-payer saving M4c, median worker, £ a month, year 30 | 397 / 397 / 393 / 397 | 397 / 397 / 397 / 397 | 397 / 397 / 396 / 397 |
| end state: WDT receipts, multiple of today's income tax, years 91-100 | 2.37 / 4.53 / 4.98 / 7.93 | 2.37 / 4.53 / 4.98 / 7.93 | 2.37 / 4.53 / 4.98 / 7.93 |
| end state: revenue replaced, same multiple, year 100 | 2.97 / 2.97 / 2.95 / 2.97 | 2.97 / 2.97 / 2.96 / 2.97 | 2.97 / 2.97 / 2.95 / 2.97 |

**Read the long horizon with care.** In (b) the year 91 to 100 receipts are a median 48% of GDP and L a median 21 times GDP at year 100. That is 90 years of compounding with no rate trim or re-entry valve (both excluded by design), not a forecast. In (a) the fund is empty at year 100 on at least one path in ten.

## Choices made here, and what this does not show
- **Situation (b)** is the all-class reading (+3.509 pp on every class; author, 2026-12-05). The brief's "s about 98.2%" belongs to the other reading. Realised growth, median, 200 paths: 1.04% (a), 2.05% (b).
- **O7 and OD1 are not reported on this scenario's settings:** 274c has not landed. They come from a single wealth line without the household arm (267c), so nothing in this scenario reaches them.
- **P0 and G1 alone** run in the same ascending order at the same x, on the same paths.
- **Income-tax equivalent** is M2b (net WDT over income, including death assessments); **wealth-tax equivalent** is M2 (in life). **End-state rate multiple** is read as receipts and replaced revenue over today's income tax receipts (10.6% of GDP). The brief did not define it.
- **A path depends slightly on its batch.** Run in two halves instead of one, success, fund failure, years, replaced shares, D and unmet years were identical, but receipts and L differed on some paths from about year 51; the four statistics moved by at most 0.02 for L/L* and 1.9% of GDP for L (`checks.json`). Pre-existing model behaviour, logged in `project/brief-suggestions.md`.
- **Checks:** the driver reproduces the stored 266c rows and the 272c D5_n10_m8 rows (`checks.json`).
- Not shown: phase two at the parallel pace under the one-at-a-time order; seed sets beyond the pace solve; parameter uncertainty (intervals are path sampling only).
