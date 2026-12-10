# 354c tables (2000 paths, seed 20261118, commit 154d8bce)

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
| proportional | nine | 672; 44.9; 94.9 | 973; 40.2; 133.4 | 1,178; 38.6; 118.6 | 1,379; 37.6; 128.9 | 1,627; 36.7; 120.2 | 1,890; 36.7; 123.1 | 2,190; 36.1; 118.7 | 2,566; 35.5; 108.3 | 2,974; 35.1; 108.1 | 5,321; 34.5; 90.2 |
| etb | six | 256; 17.1; 36.2 | 301; 12.4; 41.2 | 331; 10.9; 33.3 | 360; 9.8; 33.7 | 397; 9.0; 29.3 | 460; 8.9; 29.9 | 504; 8.3; 27.3 | 559; 7.7; 23.6 | 620; 7.3; 22.5 | 1,039; 6.7; 17.6 |
| etb | nine | 727; 48.6; 102.7 | 801; 33.1; 109.8 | 1,097; 36.0; 110.4 | 1,197; 32.6; 111.9 | 1,447; 32.7; 106.9 | 1,688; 32.8; 109.9 | 1,965; 32.4; 106.5 | 2,464; 34.1; 104.0 | 2,945; 34.7; 107.1 | 6,440; 41.8; 109.2 |

**(b) 2.1% growth, all classes**

| method | scope | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| proportional | six | 256; 17.1; 36.2 | 301; 12.4; 41.2 | 331; 10.9; 33.3 | 360; 9.8; 33.7 | 397; 9.0; 29.3 | 460; 8.9; 29.9 | 504; 8.3; 27.3 | 559; 7.7; 23.6 | 620; 7.3; 22.5 | 1,039; 6.7; 17.6 |
| proportional | nine | 672; 44.9; 94.9 | 973; 40.2; 133.4 | 1,178; 38.6; 118.6 | 1,379; 37.6; 128.9 | 1,627; 36.7; 120.2 | 1,890; 36.7; 123.1 | 2,190; 36.1; 118.7 | 2,566; 35.5; 108.3 | 2,974; 35.1; 108.1 | 5,321; 34.5; 90.2 |
| etb | six | 256; 17.1; 36.2 | 301; 12.4; 41.2 | 331; 10.9; 33.3 | 360; 9.8; 33.7 | 397; 9.0; 29.3 | 460; 8.9; 29.9 | 504; 8.3; 27.3 | 559; 7.7; 23.6 | 620; 7.3; 22.5 | 1,039; 6.7; 17.6 |
| etb | nine | 727; 48.6; 102.7 | 801; 33.1; 109.8 | 1,097; 36.0; 110.4 | 1,197; 32.6; 111.9 | 1,447; 32.7; 106.9 | 1,688; 32.8; 109.9 | 1,965; 32.4; 106.5 | 2,464; 34.1; 104.0 | 2,945; 34.7; 107.1 | 6,440; 41.8; 109.2 |

## Reconciliation: the nine taxes' pounds against the recorded household tax bill (mean pounds per household a year, all deciles)

Recorded bill (the pack's `total_tax`, the M4a denominator): 23,106.

| situation | method | six | the three | nine | nine over the bill |
|---|---|---|---|---|---|
| (a) 1.1% growth, net financial and pension | proportional | 5,793 | 19,132 | 24,924 | 108% |
| (a) 1.1% growth, net financial and pension | etb | 5,793 | 19,132 | 24,924 | 108% |
| (b) 2.1% growth, all classes | proportional | 5,793 | 19,132 | 24,924 | 108% |
| (b) 2.1% growth, all classes | etb | 5,793 | 19,132 | 24,924 | 108% |

A share above 100% means the nine's national receipts per household exceed the recorded household bill, so the saving read against that bill (M4a) can pass 100%.

## The median worker (D5) over the paths: saving as % of the tax bill (M4a), median (P10 to P90), by year read

**(a) 1.1% growth, net financial and pension**

| method | scope | y30 | y50 | y100 |
|---|---|---|---|---|
| proportional | six | 2.6 (2.6 to 8.1) | 29.3 (8.1 to 29.3) | 29.3 (29.3 to 29.3) |
| proportional | nine | 2.6 (2.6 to 8.1) | 29.3 (8.1 to 29.3) | 120.2 (29.3 to 120.2) |
| etb | six | 2.6 (2.6 to 8.1) | 29.3 (8.1 to 29.3) | 29.3 (29.3 to 29.3) |
| etb | nine | 2.6 (2.6 to 8.1) | 29.3 (8.1 to 29.3) | 106.9 (29.3 to 106.9) |

**(b) 2.1% growth, all classes**

| method | scope | y30 | y50 | y100 |
|---|---|---|---|---|
| proportional | six | 29.3 (29.3 to 29.3) | 29.3 (29.3 to 29.3) | 29.3 (29.3 to 29.3) |
| proportional | nine | 29.3 (29.3 to 29.3) | 120.2 (29.3 to 120.2) | 120.2 (120.2 to 120.2) |
| etb | six | 29.3 (29.3 to 29.3) | 29.3 (29.3 to 29.3) | 29.3 (29.3 to 29.3) |
| etb | nine | 29.3 (29.3 to 29.3) | 106.9 (29.3 to 106.9) | 106.9 (106.9 to 106.9) |

## The median worker (D5): M4b (% of income) and M4c (pounds a month), nine, median over paths

**(a) 1.1% growth, net financial and pension**

| method | y30: M4b; M4c | y50: M4b; M4c | y100: M4b; M4c |
|---|---|---|---|
| proportional | 0.8; 35 | 9.0; 397 | 36.7; 1,627 |
| etb | 0.8; 35 | 9.0; 397 | 32.7; 1,447 |

**(b) 2.1% growth, all classes**

| method | y30: M4b; M4c | y50: M4b; M4c | y100: M4b; M4c |
|---|---|---|---|
| proportional | 9.0; 397 | 36.7; 1,627 | 36.7; 1,627 |
| etb | 9.0; 397 | 32.7; 1,447 | 32.7; 1,447 |

## Share of paths with all nine retired by the year read

| situation | y30 | y50 | y100 |
|---|---|---|---|
| (a) 1.1% growth, net financial and pension | 0% | 0% | 55% |
| (b) 2.1% growth, all classes | 0% | 75% | 96% |

## Range of the D5 share of the nine's tax bill across the two methods (full replacement, and the median path at each year)

- (a) 1.1% growth, net financial and pension: full replacement 106.9% (proportional 120.2, etb 106.9) to 120.2%; at y100 median path 106.9% to 120.2%
- (b) 2.1% growth, all classes: full replacement 106.9% (proportional 120.2, etb 106.9) to 120.2%; at y100 median path 106.9% to 120.2%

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
