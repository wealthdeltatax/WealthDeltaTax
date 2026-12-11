# 362c tables (1000 paths, seed 20261118, 300 years, commit e217bd6a)

Setting: the headline's grounded case (tranche levy N1, reference pace x 10, household arm, nine taxes). Each cell is the default run or the run with the row switched off; the differences are against the default of the same situation.

## (a) 1.1% growth: levels

| variant | six median year | six never | nine median year | nine never | political failure | paths with borrowing | payer share y30 |
|---|---|---|---|---|---|---|---|
| default | 96 | 0.9% | 222 | 15.3% | 16.5% | 1.4% | 54.0% |
| N10 wealth scale off | 96 | 0.9% | 222 | 15.3% | 16.5% | 1.4% | 54.0% |
| N10 payer loss off | 97 | 0.5% | 225 | 9.1% | 10.4% | 1.0% | 55.0% |
| N22 tail pension ceiling off | 95 | 1.3% | 220 | 18.3% | 19.8% | 1.3% | 52.2% |

## (a) 1.1% growth: difference from the default (switched off minus default; percentage points for shares, years for years)

| variant | six median year | six never | nine median year | nine never | political failure | paths with borrowing | payer share y30 |
|---|---|---|---|---|---|---|---|
| N10 wealth scale off | +0.0 | +0.0 | +0.0 | +0.0 | +0.0 | +0.0 | +0.0 |
| N10 payer loss off | +1.0 | -0.4 | +3.0 | -6.2 | -6.1 | -0.4 | +0.9 |
| N22 tail pension ceiling off | -1.0 | +0.4 | -2.0 | +3.0 | +3.3 | -0.1 | -1.8 |

## (b) 2.1% growth: levels

| variant | six median year | six never | nine median year | nine never | political failure | paths with borrowing | payer share y30 |
|---|---|---|---|---|---|---|---|
| default | 78 | 0.0% | 194 | 0.0% | 0.7% | 0.3% | 62.4% |
| N10 wealth scale off | 78 | 0.0% | 194 | 0.0% | 0.7% | 0.3% | 62.4% |
| N10 payer loss off | 80 | 0.0% | 196 | 0.0% | 0.2% | 0.4% | 62.4% |
| N22 tail pension ceiling off | 79 | 0.0% | 195 | 0.1% | 3.0% | 0.1% | 62.0% |

## (b) 2.1% growth: difference from the default (switched off minus default; percentage points for shares, years for years)

| variant | six median year | six never | nine median year | nine never | political failure | paths with borrowing | payer share y30 |
|---|---|---|---|---|---|---|---|
| N10 wealth scale off | +0.0 | +0.0 | +0.0 | +0.0 | +0.0 | +0.0 | +0.0 |
| N10 payer loss off | +2.0 | +0.0 | +2.0 | +0.0 | -0.5 | +0.1 | -0.0 |
| N22 tail pension ceiling off | +1.0 | +0.0 | +1.0 | +0.1 | +2.3 | -0.2 | -0.4 |

## 366c: the default against 359c (x 10, N 1; one seed of 1,000 paths against the mean of two seeds)

Reproduces: True. Medians within 5 years, shares within 3 points (a) and 1.5 points (b).

| situation | measure | this run | 359c | within |
|---|---|---|---|---|
| (a) 1.1% growth | six_median | 88.0 | 87.5 | yes |
| (a) 1.1% growth | six_never | 0.9 | 0.9 | yes |
| (a) 1.1% growth | nine_median | 214.0 | 213.0 | yes |
| (a) 1.1% growth | nine_never | 15.3 | 17.1 | yes |
| (a) 1.1% growth | political | 16.5 | 18.1 | yes |
| (a) 1.1% growth | gov_draw | 1.4 | 6.7 | NO (not gating) |
| (b) 2.1% growth | six_median | 70.0 | 70.0 | yes |
| (b) 2.1% growth | six_never | 0.0 | 0.0 | yes |
| (b) 2.1% growth | nine_median | 186.5 | 186.0 | yes |
| (b) 2.1% growth | nine_never | 0.0 | 0.1 | yes |
| (b) 2.1% growth | political | 0.7 | 0.8 | yes |
| (b) 2.1% growth | gov_draw | 0.3 | 2.8 | NO (not gating) |

## N12: route-unit rescale counters on the default run

| situation | after a settlement: share of line-years | mean absolute rescale | at a phase opening: share of line-years | mean absolute rescale |
|---|---|---|---|---|
| (a) 1.1% growth | 0.157% | 1.55 | 0.333% | 0.26 |
| (b) 2.1% growth | 0.227% | 1 | 0.333% | 0.26 |

## The meta fields of the default run (point.json `meta.ledger`)

```
{
 "a": {
  "N10": {
   "wealth_scale_mean": 1.0,
   "wealth_scale_min": 1.0,
   "wealth_scale_max": 1.0,
   "payer_factor_mean": 0.8800000000000002,
   "payer_factor_min": 0.88,
   "payer_factor_max": 0.88
  },
  "N12": {
   "share_of_line_years": 0.0015710238095238095,
   "mean_abs_rescale": 1.5490319738500242,
   "opening_share_of_line_years": 0.0033333333333333335,
   "opening_mean_abs_rescale": 0.2600715970099454
  },
  "N13": {
   "income_scale": 1.3732686993201337
  }
 },
 "b": {
  "N10": {
   "wealth_scale_mean": 1.0,
   "wealth_scale_min": 1.0,
   "wealth_scale_max": 1.0,
   "payer_factor_mean": 0.8800000000000002,
   "payer_factor_min": 0.88,
   "payer_factor_max": 0.88
  },
  "N12": {
   "share_of_line_years": 0.00227,
   "mean_abs_rescale": 1.0009248104733381,
   "opening_share_of_line_years": 0.0033333333333333335,
   "opening_mean_abs_rescale": 0.2600715970099454
  },
  "N13": {
   "income_scale": 1.3732686993201337
  }
 }
}
```

## N15 and N19 from the pack

```
{
 "N15": {
  "w_min_gbp": 0.15,
  "d1_to_d3_wealth_gbp": [
   0.002667769446122966,
   0.015054842846855257,
   0.03755302544358256
  ],
  "d1_to_d3_at_or_above_w_min": [
   false,
   false,
   false
  ],
  "liquid_d1_to_d3": [
   NaN,
   NaN,
   NaN
  ]
 },
 "N19": {
  "rows": 150,
  "pairs": 149,
  "kept": 117,
  "dropped_missing_value": 32,
  "dropped_not_consecutive": 0,
  "first_year": 1870,
  "last_year": 2019,
  "sample": {
   "n": 117,
   "arithmetic": 4.742325706491746,
   "geometric": 4.419970612203784,
   "sd": 8.218826361234534,
   "lag1": 0.3029605260098919,
   "n_eff": 62.59101241277629
  }
 }
}
```
