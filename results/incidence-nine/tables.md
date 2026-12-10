# 354c tables (2000 paths, seed 20261118, commit 035b92a6)

Order of the nine: iht, stamp_duties, cgt, business_rates, council_tax, corporation_tax, income_tax, nics, vat. The median worker is decile D5 (burden.REF_DECILE p50).

## Data status of each tax's decile shares

| tax | proportional | etb |
|---|---|---|
| iht | payers | payers |
| stamp_duties | fallback: gross income | fallback: gross income |
| cgt | payers | payers |
| business_rates | published top decile and bottom five | published top decile and bottom five |
| council_tax | published top decile and bottom five | published top decile and bottom five |
| corporation_tax | fallback: gross income | fallback: gross income |
| income_tax | fallback: gross income | published decile shares |
| nics | fallback: gross income | published decile shares |
| vat | fallback: gross income | published decile shares |

## Full replacement: the saving when all nine are retired (pounds a month; % of income; % of the nine's tax bill, by decile)

**(a) 1.1% growth, net financial and pension**

| method | scope | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| proportional | six | 256; 17.1; 36.2 | 301; 12.4; 41.2 | 331; 10.9; 33.3 | 360; 9.8; 33.7 | 397; 9.0; 29.3 | 460; 8.9; 29.9 | 504; 8.3; 27.3 | 559; 7.7; 23.6 | 620; 7.3; 22.5 | 1,039; 6.7; 17.6 |
| proportional | nine | 623; 41.7; 88.0 | 902; 37.3; 123.6 | 1,092; 35.8; 109.9 | 1,278; 34.9; 119.5 | 1,508; 34.1; 111.5 | 1,752; 34.0; 114.1 | 2,030; 33.5; 110.1 | 2,379; 32.9; 100.4 | 2,757; 32.5; 100.2 | 4,933; 32.0; 83.6 |
| etb | six | 256; 17.1; 36.2 | 301; 12.4; 41.2 | 331; 10.9; 33.3 | 360; 9.8; 33.7 | 397; 9.0; 29.3 | 460; 8.9; 29.9 | 504; 8.3; 27.3 | 559; 7.7; 23.6 | 620; 7.3; 22.5 | 1,039; 6.7; 17.6 |
| etb | nine | 674; 45.1; 95.2 | 743; 30.7; 101.7 | 1,017; 33.4; 102.4 | 1,109; 30.3; 103.7 | 1,342; 30.3; 99.1 | 1,565; 30.4; 101.9 | 1,821; 30.0; 98.8 | 2,284; 31.6; 96.4 | 2,730; 32.2; 99.3 | 5,970; 38.7; 101.2 |

**(b) 2.1% growth, all classes**

| method | scope | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| proportional | six | 256; 17.1; 36.2 | 301; 12.4; 41.2 | 331; 10.9; 33.3 | 360; 9.8; 33.7 | 397; 9.0; 29.3 | 460; 8.9; 29.9 | 504; 8.3; 27.3 | 559; 7.7; 23.6 | 620; 7.3; 22.5 | 1,039; 6.7; 17.6 |
| proportional | nine | 623; 41.7; 88.0 | 902; 37.3; 123.6 | 1,092; 35.8; 109.9 | 1,278; 34.9; 119.5 | 1,508; 34.1; 111.5 | 1,752; 34.0; 114.1 | 2,030; 33.5; 110.1 | 2,379; 32.9; 100.4 | 2,757; 32.5; 100.2 | 4,933; 32.0; 83.6 |
| etb | six | 256; 17.1; 36.2 | 301; 12.4; 41.2 | 331; 10.9; 33.3 | 360; 9.8; 33.7 | 397; 9.0; 29.3 | 460; 8.9; 29.9 | 504; 8.3; 27.3 | 559; 7.7; 23.6 | 620; 7.3; 22.5 | 1,039; 6.7; 17.6 |
| etb | nine | 674; 45.1; 95.2 | 743; 30.7; 101.7 | 1,017; 33.4; 102.4 | 1,109; 30.3; 103.7 | 1,342; 30.3; 99.1 | 1,565; 30.4; 101.9 | 1,821; 30.0; 98.8 | 2,284; 31.6; 96.4 | 2,730; 32.2; 99.3 | 5,970; 38.7; 101.2 |

## Reconciliation and the one factor (N1)

Recorded household tax bill (the pack's `total_tax`, the M4a denominator): 23,106 pounds per household a year, mean of the deciles. The nine's national receipts per household, before the factor: 24,924 (108% of the bill). One factor scales the nine's pounds to the bill: **0.9270** (the same in both situations and under both methods; the shares by decile are unchanged). The model states it in the run label under `incidence`: `{"scope": "nine", "method": "proportional", "scale": 0.927, "rule": "the nine taxes' pounds per household scaled by one factor to equal the household tax bill (national receipts and the pack differ); the shares by decile are unchanged"}`. The six's rows below are the model's `six` figures (no factor).

## The median worker (D5) over the paths: saving as % of the tax bill (M4a, the nine with the factor), median (P10 to P90), by year read

**(a) 1.1% growth, net financial and pension**

| method | scope | y30 | y50 | y100 |
|---|---|---|---|---|
| proportional | six | 2.6 (2.6 to 8.1) | 29.3 (8.1 to 29.3) | 29.3 (29.3 to 29.3) |
| proportional | nine | 2.4 (2.4 to 7.5) | 27.2 (7.5 to 27.2) | 111.5 (27.2 to 111.5) |
| etb | six | 2.6 (2.6 to 8.1) | 29.3 (8.1 to 29.3) | 29.3 (29.3 to 29.3) |
| etb | nine | 2.4 (2.4 to 7.5) | 27.2 (7.5 to 27.2) | 99.1 (27.2 to 99.1) |

**(b) 2.1% growth, all classes**

| method | scope | y30 | y50 | y100 |
|---|---|---|---|---|
| proportional | six | 29.3 (29.3 to 29.3) | 29.3 (29.3 to 29.3) | 29.3 (29.3 to 29.3) |
| proportional | nine | 27.2 (27.2 to 27.2) | 111.5 (27.2 to 111.5) | 111.5 (111.5 to 111.5) |
| etb | six | 29.3 (29.3 to 29.3) | 29.3 (29.3 to 29.3) | 29.3 (29.3 to 29.3) |
| etb | nine | 27.2 (27.2 to 27.2) | 99.1 (27.2 to 99.1) | 99.1 (99.1 to 99.1) |

## The median worker (D5): M4b (% of income) and M4c (pounds a month), nine, median over paths

**(a) 1.1% growth, net financial and pension**

| method | y30: M4b; M4c | y50: M4b; M4c | y100: M4b; M4c |
|---|---|---|---|
| proportional | 0.7; 32 | 8.3; 368 | 34.1; 1,508 |
| etb | 0.7; 32 | 8.3; 368 | 30.3; 1,342 |

**(b) 2.1% growth, all classes**

| method | y30: M4b; M4c | y50: M4b; M4c | y100: M4b; M4c |
|---|---|---|---|
| proportional | 8.3; 368 | 34.1; 1,508 | 34.1; 1,508 |
| etb | 8.3; 368 | 30.3; 1,342 | 30.3; 1,342 |

## Share of paths with all nine retired by the year read

| situation | y30 | y50 | y100 |
|---|---|---|---|
| (a) 1.1% growth, net financial and pension | 0% | 0% | 55% |
| (b) 2.1% growth, all classes | 0% | 75% | 96% |

## Range of the D5 share of the nine's tax bill across the two methods (full replacement, and the median path at each year)

- (a) 1.1% growth, net financial and pension: full replacement 99.1% (proportional 111.5, etb 99.1) to 111.5%; at y100 median path 99.1% to 111.5%
- (b) 2.1% growth, all classes: full replacement 99.1% (proportional 111.5, etb 99.1) to 111.5%; at y100 median path 99.1% to 111.5%

## Checks

```
{
 "six_equals_prefix": {
  "a": true,
  "b": true
 },
 "sum_test": {
  "a": true,
  "b": true
 }
}
```
