# 505c: the area rule beside the end-point rule

Run 51670447378 (26 cells, 78 jobs, 3 seeds of 1,000 paths, none failed or unsettled). Rows `rows.csv`, yearly `series.csv.gz`, tables `tables.md` (`tables.py`). Policy: Fast T2, council runway band 40 to 80, the policy's schedule (tau_0 0.04, tau_m 0.9, k 1, ratio 0.5). These are model results under named scenarios, not forecasts; no behaviour is modelled.

**Check.** The end-point cells on the six 489c scenarios and two centrals equal 488c's rows in every column but the M1 and M1c families, which 497c redefined since (M1c credits S at its own rate).

## What the switch does (eight scenarios, rates unchanged)

- **Receipts, years 1 to 30: 11 to 13% lower** (central a 2.79 to 2.44% of GDP, central b 4.67 to 4.17).
- **Years 31 to 100: about level** (0 to 10% lower). **Years 101 to 300: 2 to 5% higher**, because less is taken early and the base grows.
- **The mix moves from transfers to the living.** Heir and death assessments fall from 33 to 74% of tax to 29 to 46%.
- **Refunds take a slightly larger share of tax** (central a 29.6 to 31.6%; central b 13.0 to 12.3%).
- **Tier 1 (L pays a refund, nothing unpaid) is more frequent:** central a 27 to 39% of paths, central b 0.9 to 1.7%, the worst case X5-y30-a 73 to 94%.
- **Tier 2 and short paths stay at or under 0.4%** under both rules.
- **Retirement is 1 to 3 years later** at the median; unfinished is within 0.5 point; the fund at year 100 is 2 to 8% smaller.

## Who pays more or less (centrals, `tables.md`)

In-life net tax over wealth, so the death and heir parts are not in the band figures.
- **Years 1 to 30:** bands D4 to D9 pay the same or slightly less, D10 the same.
- **Later years:** D10 pays more (central a years 31 to 100: 0.455 to 0.482% a year; central b 0.631 to 0.706).
- **Heirs pay less.** A receipt from zero is charged the area, not the whole receipt at the top rate reached (`hand.md`).

## Recalibration: what brings area receipts to end-point receipts

No single change matches every window: raising rates lifts early receipts and lowers the late ones. To match **years 1 to 30**, linear interpolation between run cells (an estimate, not a run) gives:

| option | central a | central b |
|---|---|---|
| steeper curve, k (now 1) | about 1.2 | about 1.2 |
| higher starting rate, tau_0 (now 0.04) | about 0.056 | about 0.053 |

- **k raises the upper bands:** at k 1.5 (more than the match), D10 pays 0.51% against 0.35 and D8-9 0.15 against 0.10 in central a; D4-5 does not move.
- **tau_0 reaches further down:** at tau_0 0.08 (more than the match), D4-5 returns to 0.009 (end-point), D6-7 0.083 against 0.045, D10 0.48.
- **Cost of going further:** short paths rise (k2 with tau_0 0.08: 1.7% central a, 2.5% central b) while retirement comes up to 13 years sooner.

None is chosen. tau_m is already 0.9, so it was not varied.

## Windows

Run 51745093351: central a with the even staggered mix (W2, no deferral charge, no levy), each rule on each base, 3 seeds. None of the eight scenarios had a window base that could be varied, hence the added cells. Rows `rows-windows.csv`.

| cell | M1a 1-30 | 31-100 | 101-300 | refunds/tax % | tier 1 % | short % | retired P50 | unfinished % | fund y100 | D10 31-100 |
|---|---|---|---|---|---|---|---|---|---|---|
| area-delta | 2.44 | 3.58 | 6.30 | 19.0 | 52.7 | 0.07 | 91 | 0.0 | 1299 | 0.483 |
| area-overlay | 2.38 | 3.65 | 6.35 | 18.9 | 53.2 | 0.07 | 91 | 0.0 | 1295 | 0.483 |
| endpoint-delta | 2.81 | 3.77 | 6.27 | 15.0 | 36.0 | 0.07 | 89 | 0.0 | 1360 | 0.456 |
| endpoint-overlay | 2.72 | 3.75 | 6.20 | 17.1 | 38.1 | 0.07 | 89 | 0.0 | 1358 | 0.455 |

**Reading.** Under area the two bases are close: receipts within 0.07 point of GDP, the same retirement year and short paths. `delta` gives a little more in years 1 to 30 and a little less later. The area rule's effect against end-point is the same sign on both bases.

## For the author

1. **Deferred payment (lien), ruled (decisions.md, 2026-12-25).** Existing debts, unpaid liens included, reduce net worth; the bill being assessed is not subtracted before it is calculated. The model does this already, so the study stands. A consequence under area: a deferred 10, 100, 10 round trip still leaves 48.9 owed (cash nets to zero).
2. With a threshold index that moves, a rise and fall do not cancel exactly.
3. The brief's flat-rate equality holds above the threshold only.
