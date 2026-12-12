# 288c: the headline run: tables

Labels (370c): a completion not reached by the horizon is "not by year 30", not "never"; the failure flags at 1e-9 of GDP are "numerical, not material" (the tiers above 0.01% and 0.1% of GDP are in section 2b).

Run `dry-run`, brief 288c, commit `b27ae2b2`, mode dry, 50 paths in chunks of 25, 30 years, point seed 20261118; ribbons and cube pooled over seeds [20261118]. Gaps (lever not merged): {'line_growth': False, 'promise_regime': False}. Cells that failed: none. Ribbons are a range across the grid, not a probability.

## Situation a

### 1. Replaced: share of paths by year (%), and time from the start year (years)

| | by 25 | median | P10 | P90 | not by year 30, % |
|---|---:|---:|---:|---:|---:|
| the six | 0.0 | n/a | n/a | n/a | 100.0 |
| the nine | 0.0 | n/a | n/a | n/a | 100.0 |

Completion time, two counts: **calendar years from launch** (the table above) and years from the start of replacement (the count of 359c and 366c); first replacement year, median: 8.0; started 100.0% of paths.

| | from launch, median | from the start of replacement: median (P10 to P90) | not by year 30, % |
|---|---:|---|---:|
| the six | n/a | n/a (n/a to n/a) | 100.0 |
| the nine | n/a | n/a (n/a to n/a) | 100.0 |

### 2. The marks

Paths with an unpaid refund (any year above 1e-9, numerical, not material): 0.0%; total to date at the end, median 0.000% of GDP; peak median 0.000, maximum 0.000; paths with political failure (any year above 1e-9 of GDP, numerical, not material; the materiality tiers are in section 2b): 0.0%.

### 3. Payers, net WDT and the bloc by decade (mean over paths)

| decade ending | payers | net WDT % GDP | bloc | half | maj50 |
|---:|---:|---:|---:|---:|---:|
| 10 | 0.501 | 4.42 | 0.097 | 0.004 | 0.004 |
| 20 | 0.528 | 4.34 | 0.131 | 0.007 | 0.007 |
| 30 | 0.548 | 6.67 | 0.375 | 0.011 | 0.011 |

## Situation b

### 1. Replaced: share of paths by year (%), and time from the start year (years)

| | by 25 | median | P10 | P90 | not by year 30, % |
|---|---:|---:|---:|---:|---:|
| the six | 0.0 | n/a | n/a | n/a | 100.0 |
| the nine | 0.0 | n/a | n/a | n/a | 100.0 |

Completion time, two counts: **calendar years from launch** (the table above) and years from the start of replacement (the count of 359c and 366c); first replacement year, median: 8.0; started 100.0% of paths.

| | from launch, median | from the start of replacement: median (P10 to P90) | not by year 30, % |
|---|---:|---|---:|
| the six | n/a | n/a (n/a to n/a) | 100.0 |
| the nine | n/a | n/a (n/a to n/a) | 100.0 |

### 2. The marks

Paths with an unpaid refund (any year above 1e-9, numerical, not material): 0.0%; total to date at the end, median 0.000% of GDP; peak median 0.000, maximum 0.000; paths with political failure (any year above 1e-9 of GDP, numerical, not material; the materiality tiers are in section 2b): 0.0%.

### 3. Payers, net WDT and the bloc by decade (mean over paths)

| decade ending | payers | net WDT % GDP | bloc | half | maj50 |
|---:|---:|---:|---:|---:|---:|
| 10 | 0.517 | 5.76 | 0.051 | 0.001 | 0.001 |
| 20 | 0.584 | 6.18 | 0.067 | 0.002 | 0.002 |
| 30 | 0.611 | 9.86 | 0.388 | 0.005 | 0.005 |

## 2b. Severity: how bad, beside how often (the point run, then the grid)

Gap in % of GDP unless the column says pounds (the run's own GDP path, real pounds a year). Tiers: paths whose maximum is above 1e-9 ("numerical, not material"), above 0.01% of GDP, above 0.1% of GDP. A path with no breach has its first-breach year at the horizon (censored, never "never"). Gap-years and spell: among affected paths only (median / P90). Maximum: median / P90 / P95 across paths. Expected shortfall: mean of the maximum over the worst 5% of paths.

| case | measure | paths with a breach % | first breach year, median (P10 to P90) | maximum gap % GDP (P50 / P90 / P95) | maximum gap, pounds (P50 / P90 / P95) | expected shortfall 5% | gap-years | longest spell | cumulative % GDP-years (P50 / P90) | tiers % (1e-9 / 0.01% / 0.1%) |
|---|---|---:|---|---|---|---:|---|---|---|---|
| point, situation a | annual shortfall (replaced revenue not raised) | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| point, situation a | unpaid refund stock | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| point, situation b | annual shortfall (replaced revenue not raised) | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| point, situation b | unpaid refund stock | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 10 / N1 | annual shortfall (replaced revenue not raised) | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 10 / N1 | unpaid refund stock | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 10 / constant | annual shortfall (replaced revenue not raised) | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 10 / constant | unpaid refund stock | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 30 / N1 | annual shortfall (replaced revenue not raised) | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 30 / N1 | unpaid refund stock | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 30 / constant | annual shortfall (replaced revenue not raised) | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 30 / constant | unpaid refund stock | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 10 / N1 | annual shortfall (replaced revenue not raised) | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 10 / N1 | unpaid refund stock | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 10 / constant | annual shortfall (replaced revenue not raised) | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 10 / constant | unpaid refund stock | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 30 / N1 | annual shortfall (replaced revenue not raised) | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 30 / N1 | unpaid refund stock | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 30 / constant | annual shortfall (replaced revenue not raised) | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 30 / constant | unpaid refund stock | 0.0 | 30.0 (30.0 to 30.0), 100.0% censored at 30 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |

Cumulative event shares (% of paths) by year 30, 50, 100, 300, the point run:

| situation | year | unpaid refund (1e-9, numerical, not material) | political failure (1e-9, numerical, not material) | government draw | six not done | nine not done |
|---|---:|---:|---:|---:|---:|---:|
| a | 30 | 0.0 | 0.0 | 0.0 | 100.0 | 100.0 |
| b | 30 | 0.0 | 0.0 | 0.0 | 100.0 | 100.0 |

The completion curves (share of paths with the six and the nine replaced, by year; the horizon is censoring) are in `completion.csv`; the fan of the annual shortfall (P10, P25, median, P75, P90, P95) in `shortfall_fan.csv`.

## 0. The x by levy grid (every case a point run): the six's median time (years), share of the six and the nine not complete by the horizon, refund failure, borrowing

| situation | x | levy | six median, calendar years from launch (P10 to P90) | six not by year 30, % | nine not by year 30, % | paths with an unpaid refund % (1e-9, numerical, not material) | paths with a borrowing draw % | peak draw, median % GDP | peak claim, median % GDP |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|
| a | 10 | N1 | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| a | 10 | constant | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| a | 30 | N1 | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| a | 30 | constant | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| b | 10 | N1 | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| b | 10 | constant | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| b | 30 | N1 | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| b | 30 | constant | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |

Labels. Every completion time above is **calendar years from launch**; the years from the start of replacement are in `headline.json` (`from_start`) and in the point tables, with the first replacement year. The borrowing draw share is for the headline fund (A2, s 6, cap flag off, a labelled choice, not a result); the 359c rows (a 6.7%, b 2.8% at x 10, N1) are the base fund A2 s 3, and 361c has 5.5% for the base against 0.7% for A2 s 6 (a). Severity (section 2b) covers the 32 grid and point cases, not the ribbon and cube cells.

### Accepted limits (the run record)

- one seed for the point (10,000 paths), against three seeds for the ribbons and cube cells (author, first run)
- M5 and M8 are read in life, with the with-death reading beside (m2_reading.csv); never shown unlabelled
- the L/GDP explosion is reported plainly as a stress of the rule, not smoothed
- (b) year-300 wealth/GDP is a mechanical extrapolation of the model, not a forecast
- the replace and replace_safe fund_cap ribbon rows read "cap fails at every setting tested (361c)"
- the council is unreactive in this baseline (364c is the reactive council)
- severity covers the 32 grid and point cases; the ribbon and cube cells keep their contract columns
- completion times are calendar years from launch; years from the start of replacement (359c, 366c count) are beside them in headline.json from_start
- the government draw share is for the headline fund (A2 s 6, cap off, a labelled choice); 359c rows are the base fund A2 s 3 (361c: 5.5% base against 0.7% at A2 s 6, x 10, N1, a)

## 0b. Acceptance checks of the run

```
{
 "parts": 2,
 "cases_expected": 8,
 "cases_found": 8,
 "flow_identities_failed": {},
 "flow_identity_cases": 8,
 "second_point_read_back": true,
 "contract_files_read_back": [
  "cube.csv",
  "fan.csv",
  "levers.csv",
  "point.json",
  "ribbons.csv"
 ],
 "extra_files_rows": {
  "m17.csv": 480,
  "m2_reading.csv": 160,
  "flows.csv": 3840,
  "completion.csv": 240,
  "shortfall_fan.csv": 480
 },
 "identities": {
  "a|10|N1": {
   "cost": 1.0881773523278202e-16,
   "debt": 0.0,
   "opening_reserve_vs_seed": 2.7755575615628914e-15,
   "planned_below_recorded": 9.502462740427264e-14,
   "planned_negative": 4.3108718034777434e-14,
   "refund": 0.0,
   "stock": 1.701314499908211e-13
  },
  "a|30|N1": {
   "cost": 2.0769611712635284e-16,
   "debt": 0.0,
   "opening_reserve_vs_seed": 2.7755575615628914e-15,
   "planned_below_recorded": 1.1757284407647292e-13,
   "planned_negative": 8.139566595412094e-14,
   "refund": 0.0,
   "stock": 1.43957380761464e-13
  },
  "b|10|N1": {
   "cost": 5.112122896358807e-17,
   "debt": 0.0,
   "opening_reserve_vs_seed": 1.27675647831893e-15,
   "planned_below_recorded": 9.502462740427264e-14,
   "planned_negative": 3.5923931695647856e-14,
   "refund": 0.0,
   "stock": 1.3291854727389707e-13
  },
  "b|30|N1": {
   "cost": 0.0,
   "debt": 0.0,
   "opening_reserve_vs_seed": 1.27675647831893e-15,
   "planned_below_recorded": 2.2910598725860647e-13,
   "planned_negative": 5.2348138458714185e-14,
   "refund": 0.0,
   "stock": 2.319245143426315e-13
  },
  "a|10|constant": {
   "cost": 0.0,
   "debt": 0.0,
   "opening_reserve_vs_seed": 2.4424906541753444e-15,
   "planned_below_recorded": 7.8918758352701e-14,
   "planned_negative": 4.515399389598897e-14,
   "refund": 0.0,
   "stock": 2.3926592692955844e-13
  },
  "a|30|constant": {
   "cost": 0.0,
   "debt": 0.0,
   "opening_reserve_vs_seed": 2.4424906541753444e-15,
   "planned_below_recorded": 1.3005489259144094e-13,
   "planned_negative": 6.978589535445455e-14,
   "refund": 0.0,
   "stock": 1.9971277623948824e-13
  },
  "b|10|constant": {
   "cost": 0.0,
   "debt": 0.0,
   "opening_reserve_vs_seed": 1.9984014443252818e-15,
   "planned_below_recorded": 1.2482048514968016e-13,
   "planned_negative": 9.81527596100891e-14,
   "refund": 0.0,
   "stock": 1.9500138153714539e-13
  },
  "b|30|constant": {
   "cost": 0.0,
   "debt": 0.0,
   "opening_reserve_vs_seed": 1.9984014443252818e-15,
   "planned_below_recorded": 1.6790368486263428e-13,
   "planned_negative": 6.543517307339273e-14,
   "refund": 0.0,
   "stock": 2.3556662306421384e-13
  }
 },
 "axes_x_and_levy_in_fan_ribbons_cube": true,
 "ribbon_share_columns_read_back": true,
 "ribbon_rows_read_back": 1712,
 "dry_equals_direct_max_abs_diff": {
  "a": {
   "borrowing_pct_gdp": 0.0,
   "fund_pct_gdp": 0.0,
   "net_wdt_pct_gdp": 0.0,
   "six_share": 0.0
  },
  "b": {
   "borrowing_pct_gdp": 0.0,
   "fund_pct_gdp": 0.0,
   "net_wdt_pct_gdp": 0.0,
   "six_share": 0.0
  }
 },
 "dry_equals_direct": true
}
```

## 4. One lever at a time: the six's median time (years) and the share not complete by the horizon, the nine's share

| situation | lever | value | six median (P10 to P90) | six not by year 30 | nine not by year 30 |
|---|---|---|---|---|---|
| a | pace x (council parameter) | 30.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | pace x (council parameter) | old x 268c (23.7 a, 49.4 b) | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | corporate levy (tranche net % of GDP, or constant 2.82) | constant | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | end threshold, GBP an adult | 75000.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | end threshold, GBP an adult | 600000.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | threshold path | descent 10m over 40 years | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | threshold path | coupled (milestone 1, floor 0, dwell 5) | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | fund cost rule (government grant, years) | own | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | fund cost rule (government grant, years) | g100 10 years, cooperation on | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | opening short reserve, % of year-1 GDP | 0.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | opening short reserve, % of year-1 GDP | 2.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | pace_carry | off | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)] | 1.0 | 11.0 (8.0 to 15.8) | 4.0 | 96.0 |
| a | fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)] | 5.0 | 17.0 (14.0 to 20.0) | 12.0 | 70.0 |
| a | fund_cap (multiple of L*, release rebated to payers) | 1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | fund_cap (multiple of L*, release rebated to payers) | 5.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | l_bound (L* bound, multiple of GDP) | 1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | l_bound (L* bound, multiple of GDP) | 3.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | fund size s (S target, A2) | 3.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | fund cap flag | on | 11.0 (8.0 to 20.0) | 4.0 | 94.0 |
| a | fund running cost o, basis points | 5.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | fund running cost o, basis points | 55.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | promise regime | rule | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | promise regime | capped q 1, levy form, deferred | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | line_growth | persons | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | line_anchor | arm | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | incidence_scope | six | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | crash scenario | A1 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | crash scenario | A4 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | incidence of the retired taxes | etb | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | E1 output level, % | -10.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | E1 output level, % | 10.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | E2 extra growth, points a year | -1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | E2 extra growth, points a year | 1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | E3 productivity, % | -10.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | E3 productivity, % | 10.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | E4 efficiency, % | -10.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | E4 efficiency, % | 10.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | B1 base growth, points a year | -2.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | B1 base growth, points a year | 2.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | M1 inbound investment, % a year | -2.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | M1 inbound investment, % a year | 2.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | T1 shock dampening, share | -1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | T1 shock dampening, share | 1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | S1 spending share | -0.5 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | S1 spending share | 0.5 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | S1d debt-service inflow, % of GDP | -1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | S1d debt-service inflow, % of GDP | 1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | spending-growth scalar e | 0.5 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | spending-growth scalar e | 1.5 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | pace x (council parameter) | 30.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | pace x (council parameter) | old x 268c (23.7 a, 49.4 b) | 25.0 (24.0 to 28.0) | 14.0 | 100.0 |
| b | corporate levy (tranche net % of GDP, or constant 2.82) | constant | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | end threshold, GBP an adult | 75000.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | end threshold, GBP an adult | 600000.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | threshold path | descent 10m over 40 years | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | threshold path | coupled (milestone 1, floor 0, dwell 5) | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | fund cost rule (government grant, years) | own | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | fund cost rule (government grant, years) | g100 10 years, cooperation on | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | opening short reserve, % of year-1 GDP | 0.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | opening short reserve, % of year-1 GDP | 2.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | pace_carry | off | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)] | 1.0 | 11.0 (8.0 to 15.0) | 2.0 | 94.0 |
| b | fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)] | 5.0 | 17.0 (14.0 to 20.0) | 4.0 | 64.0 |
| b | fund_cap (multiple of L*, release rebated to payers) | 1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | fund_cap (multiple of L*, release rebated to payers) | 5.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | l_bound (L* bound, multiple of GDP) | 1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | l_bound (L* bound, multiple of GDP) | 3.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | fund size s (S target, A2) | 3.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | fund cap flag | on | 11.0 (8.0 to 13.3) | 4.0 | 94.0 |
| b | fund running cost o, basis points | 5.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | fund running cost o, basis points | 55.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | promise regime | rule | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | promise regime | capped q 1, levy form, deferred | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | line_growth | persons | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | line_anchor | arm | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | incidence_scope | six | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | crash scenario | A1 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | crash scenario | A4 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | incidence of the retired taxes | etb | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | E1 output level, % | -10.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | E1 output level, % | 10.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | E2 extra growth, points a year | -1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | E2 extra growth, points a year | 1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | E3 productivity, % | -10.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | E3 productivity, % | 10.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | E4 efficiency, % | -10.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | E4 efficiency, % | 10.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | B1 base growth, points a year | -2.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | B1 base growth, points a year | 2.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | M1 inbound investment, % a year | -2.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | M1 inbound investment, % a year | 2.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | T1 shock dampening, share | -1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | T1 shock dampening, share | 1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | S1 spending share | -0.5 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | S1 spending share | 0.5 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | S1d debt-service inflow, % of GDP | -1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | S1d debt-service inflow, % of GDP | 1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | spending-growth scalar e | 0.5 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | spending-growth scalar e | 1.5 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | rate ceiling tau_m | 0.5 | skipped: schedule levers rebuild the tranche rows and the solved x (294c); the council core takes x as given, so these need the stored 294c solves wired per cell: skipped, ledger row to add | | |
| a | steepness k_ln | 0.5 | skipped: schedule lever, as the rate ceiling (294c): skipped, ledger row to add | | |
| a | anchor tau_0 | 0.08 | skipped: schedule lever, as the rate ceiling (294c): skipped, ledger row to add | | |
| a | route shares and lien rate r_def | I-D13 scenario range | skipped: the kernel reads them from the pack; no study driver sets them: skipped, ledger row to add | | |
| a | GDP draw | history | skipped: 314c sets it in its own driver (the 146r draw); not imported here: skipped, ledger row to add | | |
| a | fund reserves n, p | unranked | skipped: n and p are unranked (320c, parked): skipped | | |
| b | rate ceiling tau_m | 0.5 | skipped: schedule levers rebuild the tranche rows and the solved x (294c); the council core takes x as given, so these need the stored 294c solves wired per cell: skipped, ledger row to add | | |
| b | steepness k_ln | 0.5 | skipped: schedule lever, as the rate ceiling (294c): skipped, ledger row to add | | |
| b | anchor tau_0 | 0.08 | skipped: schedule lever, as the rate ceiling (294c): skipped, ledger row to add | | |
| b | route shares and lien rate r_def | I-D13 scenario range | skipped: the kernel reads them from the pack; no study driver sets them: skipped, ledger row to add | | |
| b | GDP draw | history | skipped: 314c sets it in its own driver (the 146r draw); not imported here: skipped, ledger row to add | | |
| b | fund reserves n, p | unranked | skipped: n and p are unranked (320c, parked): skipped | | |

## 5. The cube

| situation | levy | x | end threshold | gap | six median time | nine not by year 30, % | promise severity | fund failure % (1e-9, numerical, not material) |
|---|---|---:|---|---|---:|---:|---:|---:|
| a | N1 | 10.0 | 300000 | a | n/a | 100.0 | 0.000 | 0.0 |
| a | N1 | 30.0 | 300000 | a | n/a | 100.0 | 0.000 | 0.0 |
| a | N1 | 10.0 | fixed | a | n/a | 100.0 | 0.000 | 0.0 |
| a | N1 | 30.0 | fixed | a | n/a | 100.0 | 0.000 | 0.0 |
| a | constant | 10.0 | 300000 | a | n/a | 100.0 | 0.000 | 0.0 |
| a | constant | 30.0 | 300000 | a | n/a | 100.0 | 0.000 | 0.0 |
| a | constant | 10.0 | fixed | a | n/a | 100.0 | 0.000 | 0.0 |
| a | constant | 30.0 | fixed | a | n/a | 100.0 | 0.000 | 0.0 |
| b | N1 | 10.0 | 300000 | b | n/a | 100.0 | 0.000 | 0.0 |
| b | N1 | 30.0 | 300000 | b | n/a | 100.0 | 0.000 | 0.0 |
| b | N1 | 10.0 | fixed | b | n/a | 100.0 | 0.000 | 0.0 |
| b | N1 | 30.0 | fixed | b | n/a | 100.0 | 0.000 | 0.0 |
| b | constant | 10.0 | 300000 | b | n/a | 100.0 | 0.000 | 0.0 |
| b | constant | 30.0 | 300000 | b | n/a | 100.0 | 0.000 | 0.0 |
| b | constant | 10.0 | fixed | b | n/a | 100.0 | 0.000 | 0.0 |
| b | constant | 30.0 | fixed | b | n/a | 100.0 | 0.000 | 0.0 |
