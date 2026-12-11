# 362c tables (1000 paths, seed 20261118, 300 years, commit 8c94af85)

Setting: the headline's grounded case (tranche levy N1, reference pace x 10, household arm, nine taxes). Each cell is the default run or the run with the row switched off; the differences are against the default of the same situation.

## (a) 1.1% growth: levels

| variant | six median year | six never | nine median year | nine never | political failure | paths with borrowing | payer share y30 |
|---|---|---|---|---|---|---|---|
| default | never | 100.0% | never | 100.0% | 1.0% | 0.0% | 54.0% |
| N10 wealth scale off | never | 100.0% | never | 100.0% | 1.0% | 0.0% | 54.0% |
| N10 payer loss off | never | 100.0% | never | 100.0% | 0.9% | 0.0% | 55.0% |
| N22 tail pension ceiling off | never | 100.0% | never | 100.0% | 1.3% | 0.0% | 52.2% |

## (a) 1.1% growth: difference from the default (switched off minus default; percentage points for shares, years for years)

| variant | six median year | six never | nine median year | nine never | political failure | paths with borrowing | payer share y30 |
|---|---|---|---|---|---|---|---|
| N10 wealth scale off | n/a | +0.0 | n/a | +0.0 | +0.0 | +0.0 | +0.0 |
| N10 payer loss off | n/a | +0.0 | n/a | +0.0 | -0.1 | +0.0 | +0.9 |
| N22 tail pension ceiling off | n/a | +0.0 | n/a | +0.0 | +0.3 | +0.0 | -1.8 |

## (b) 2.1% growth: levels

| variant | six median year | six never | nine median year | nine never | political failure | paths with borrowing | payer share y30 |
|---|---|---|---|---|---|---|---|
| default | never | 100.0% | never | 100.0% | 0.1% | 0.3% | 62.4% |
| N10 wealth scale off | never | 100.0% | never | 100.0% | 0.1% | 0.3% | 62.4% |
| N10 payer loss off | never | 100.0% | never | 100.0% | 0.1% | 0.4% | 62.4% |
| N22 tail pension ceiling off | never | 100.0% | never | 100.0% | 1.2% | 0.1% | 62.0% |

## (b) 2.1% growth: difference from the default (switched off minus default; percentage points for shares, years for years)

| variant | six median year | six never | nine median year | nine never | political failure | paths with borrowing | payer share y30 |
|---|---|---|---|---|---|---|---|
| N10 wealth scale off | n/a | +0.0 | n/a | +0.0 | +0.0 | +0.0 | +0.0 |
| N10 payer loss off | n/a | +0.0 | n/a | +0.0 | +0.0 | +0.1 | -0.0 |
| N22 tail pension ceiling off | n/a | +0.0 | n/a | +0.0 | +1.1 | -0.2 | -0.4 |

## N12: route-unit rescale counters on the default run

| situation | after a settlement: share of line-years | mean absolute rescale | at a phase opening: share of line-years | mean absolute rescale |
|---|---|---|---|---|
| (a) 1.1% growth | 0.000% | 0 | 3.333% | 0.26 |
| (b) 2.1% growth | 0.000% | 0 | 3.333% | 0.26 |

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
   "share_of_line_years": 0.0,
   "mean_abs_rescale": 0.0,
   "opening_share_of_line_years": 0.03333333333333333,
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
   "share_of_line_years": 0.0,
   "mean_abs_rescale": 0.0,
   "opening_share_of_line_years": 0.03333333333333333,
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
