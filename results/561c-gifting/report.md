# 561c: what giving before death saves

Run 53135770640 (brief 561c, commit f020b059; 120 cell-seeds, none failed, no point left out). Rows: `rows.csv`, `series.csv.gz`; all figures: `tables.md` (`tables.py`). Artifact zip sha256 by job 0 to 7: d665b927..., f795a66b..., 9ea82118..., 74decc45..., a7a601fe..., ce451471..., a5bc24da..., cf137cb1.... First run 53129920637 (commit 924044d2; zips 81184777..., 51873e95..., fb1bcd8d..., 681b5b06..., 9b7dbff8..., 26573a68..., 3ee05425..., 181fcd17...): its heir comparison was wrong (below). Model results under named scenarios, not forecasts.

**Upper bound.** The death year is known, so share 1 is the most that planning on timing could do in this model. Who gives, and when, is not modelled.

## Answer

- **Under the area rule, giving pays most holders who have paid tax, and more share pays more.** Tier 1 rises sharply, retirement is 4 to 6 years later and the fund is smaller.
- **Under the end-point rule, giving the whole estate refunds nothing.** The rate is read at the wealth left, which is zero. The effect rises to about half given and falls back.
- **Tier 2 stays at or under 0.03% of paths** and paths short over 0.5% of GDP stay at or under 0.30%.

| scenario, rule | tier 1 %, share 0 / 0.5 / 1 | retired, year, 0 / 1 | fund y100 % GDP, 0 / 1 |
|---|---|---|---|
| W0-a-r4.74-l1, area | 30.4 / 67.6 / 77.0 | 87.3 / 91.0 | 1405 / 1339 |
| W0-b-r4.74-l1, area | 0.1 / 6.3 / 15.5 | 67.3 / 71.0 | 1718 / 1694 |
| X5-y30-a (worst tier 1, area), area | 69.9 / 95.7 / 98.1 | 167.0 / 173.3 | 548 / 482 |
| res10-a-r5.5 (worst, end-point), area | 61.0 / 86.9 / 90.9 | 70.3 / 74.0 | 1701 / 1630 |
| W0-a-r4.74-l1, end-point | 16.6 / 34.0 / 17.1 | 84.0 / 84.3 | 1450 / 1451 |
| W0-b-r4.74-l1, end-point | 0.0 / 1.0 / 0.0 | 65.7 / 65.7 | 1731 / 1734 |
| X5-y30-a, end-point | 29.3 / 47.8 / 30.5 | 163.3 / 163.3 | 597 / 596 |
| res10-a-r5.5, end-point | 39.2 / 64.1 / 40.1 | 68.0 / 68.0 | 1732 / 1734 |

## Burden, D10, years 31 to 100, % a year (area; share 0 / 1)

| scenario | with settlement at death (O2d) | in life (O2) |
|---|---|---|
| W0-a-r4.74-l1 | 0.668 / 0.541 | 0.375 / 0.471 |
| X5-y30-a | 0.739 / 0.548 | 0.362 / 0.414 |

The gift counts with what a death triggers, so it is in O2d and not in O2. O2 still rises because later holders are richer. Other bands, scenarios and periods: `tables.md` (bands none to D10; the tiers above D10 are not in these columns).

## Money and heirs, years 31 to 100, % of GDP (area; share 0 / 1)

| scenario | receipts before refunds | refunds | of which the gift's | heirs' wealth after tax |
|---|---|---|---|---|
| W0-a-r4.74-l1 | 4.46 / 5.22 | 0.43 / 1.55 | 0 / 2.38 | 23.6 / 26.2 |
| W0-b-r4.74-l1 | 10.61 / 12.26 | 0.10 / 2.39 | 0 / 5.19 | 39.3 / 44.8 |

The gift's refund is netted inside the year's death-triggered flow against the death's own bill, so it can exceed "refunds". Receipts here count only the positive part of that netted flow.

## Written off and unpaid

Nothing is unpaid (Route D, or at death) in any cell. Written off at the floor is at most 0.07bn under the area rule. Under the end-point rule it is about 100 to 137bn in the a scenarios at every share, and 4.9 to 11.3bn in W0-b.

## Where giving does not pay

At each death the same state was run with and without the gift, and the heirs' net worth compared (`tables.md`, last table).

- **Nothing paid in:** no refund is possible. D1 to D5: 45 to 71% of deaths. D9 and D10: 12 to 42%.
- **End-point rule, whole estate:** no refund at all; the heir's change is slightly negative.
- **End-point rule, large shares, lower bands:** D1 to D8 lose in more deaths as the share rises past 0.5.
- **A waived Route D price:** left at death, the heir takes the recorded price; given, the gain is billed. Rich tiers lose in 3 to 9% of deaths under the area rule. A local exploratory run (20 paths, one seed, not on Actions) with `death_waiver hard` in place of `any` removed these losses.
- This comparison does not take off the tax the heir still owes later on a gain carried at the old price, so it overstates the loss from giving where the waiver applies.

## What was done instead of two holders

The walk keeps one line for giver and heir. The gift is a second assessment of the giver at the death step, not a year earlier; the units stay in the line and the heir's assessment taxes the gift and the estate together. The year between is omitted: the part given is taxed in the giver's hands for that year, not the recipient's. The size and sign of that were not measured. There is one recipient, so giving does not split the tax on receipt.

## Checks

- Share 0 equals 554c's `both` rows in the 12 shared cell-seeds: receipts years 1 to 30, tier 1, retirement year, fund year 100.
- Rough run at share 0: every output equals `main`'s.
- The household hook's I1 check passed in every job at every share.
- The rerun differs from the first run only in the heir and band columns (and timings). The first driver left out a refund that had paid a pension lien but was not yet taken off it, which read as a loss to the heir.
