# 288c: the headline run: tables

Run `dry-run`, brief 288c, commit `c0b34227`, mode dry, 50 paths in chunks of 25, 30 years, point seed 20261118; ribbons and cube pooled over seeds [20261118]. Gaps (lever not merged): {'line_growth': False, 'promise_regime': False}. Cells that failed: none. Ribbons are a range across the grid, not a probability.

## Situation a

### 1. Replaced: share of paths by year (%), and time from the start year (years)

| | by 25 | median | P10 | P90 | never % |
|---|---:|---:|---:|---:|---:|
| the six | 0.0 | n/a | n/a | n/a | 100.0 |
| the nine | 0.0 | n/a | n/a | n/a | 100.0 |

### 2. The marks

Paths with an unpaid refund: 0.0%; total to date at the end, median 0.000% of GDP; peak median 0.000, maximum 0.000; paths with political failure: 0.0%.

### 3. Payers, net WDT and the bloc by decade (mean over paths)

| decade ending | payers | net WDT % GDP | bloc | half | maj50 |
|---:|---:|---:|---:|---:|---:|
| 10 | 0.501 | 4.42 | 0.097 | 0.004 | 0.004 |
| 20 | 0.528 | 4.34 | 0.131 | 0.007 | 0.007 |
| 30 | 0.548 | 6.67 | 0.375 | 0.011 | 0.011 |

## Situation b

### 1. Replaced: share of paths by year (%), and time from the start year (years)

| | by 25 | median | P10 | P90 | never % |
|---|---:|---:|---:|---:|---:|
| the six | 0.0 | n/a | n/a | n/a | 100.0 |
| the nine | 0.0 | n/a | n/a | n/a | 100.0 |

### 2. The marks

Paths with an unpaid refund: 0.0%; total to date at the end, median 0.000% of GDP; peak median 0.000, maximum 0.000; paths with political failure: 0.0%.

### 3. Payers, net WDT and the bloc by decade (mean over paths)

| decade ending | payers | net WDT % GDP | bloc | half | maj50 |
|---:|---:|---:|---:|---:|---:|
| 10 | 0.517 | 5.76 | 0.051 | 0.001 | 0.001 |
| 20 | 0.584 | 6.18 | 0.067 | 0.002 | 0.002 |
| 30 | 0.611 | 9.86 | 0.388 | 0.005 | 0.005 |

## 0. The x by levy grid (every case a point run): the six's median time (years), never-share of the six and the nine, refund failure, borrowing

| situation | x | levy | six median (P10 to P90) | six never % | nine never % | paths with an unpaid refund % | paths with a borrowing draw % | peak draw, median % GDP | peak claim, median % GDP |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|
| a | 10 | N1 | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| a | 10 | constant | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| a | 30 | N1 | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| a | 30 | constant | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| b | 10 | N1 | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| b | 10 | constant | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| b | 30 | N1 | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| b | 30 | constant | n/a (n/a to n/a) | 100.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |

## 0b. Acceptance checks of the run

```
{
 "parts": 1,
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
  "m2_reading.csv": 80,
  "flows.csv": 3840
 },
 "identities": {
  "a|10|N1": {
   "cost": 1.0881773523278202e-16,
   "debt": 0.0,
   "opening_reserve_vs_seed": 2.7755575615628914e-15,
   "planned_below_recorded": 9.502462740427264e-14,
   "planned_negative": 4.3108718034777434e-14,
   "refund": 0.0
  },
  "a|10|constant": {
   "cost": 0.0,
   "debt": 0.0,
   "opening_reserve_vs_seed": 2.4424906541753444e-15,
   "planned_below_recorded": 7.8918758352701e-14,
   "planned_negative": 4.515399389598897e-14,
   "refund": 0.0
  },
  "a|30|N1": {
   "cost": 2.0769611712635284e-16,
   "debt": 0.0,
   "opening_reserve_vs_seed": 2.7755575615628914e-15,
   "planned_below_recorded": 1.1757284407647292e-13,
   "planned_negative": 8.139566595412094e-14,
   "refund": 0.0
  },
  "a|30|constant": {
   "cost": 0.0,
   "debt": 0.0,
   "opening_reserve_vs_seed": 2.4424906541753444e-15,
   "planned_below_recorded": 1.3005489259144094e-13,
   "planned_negative": 6.978589535445455e-14,
   "refund": 0.0
  },
  "b|10|N1": {
   "cost": 5.112122896358807e-17,
   "debt": 0.0,
   "opening_reserve_vs_seed": 1.27675647831893e-15,
   "planned_below_recorded": 9.502462740427264e-14,
   "planned_negative": 3.5923931695647856e-14,
   "refund": 0.0
  },
  "b|10|constant": {
   "cost": 0.0,
   "debt": 0.0,
   "opening_reserve_vs_seed": 1.9984014443252818e-15,
   "planned_below_recorded": 1.2482048514968016e-13,
   "planned_negative": 9.81527596100891e-14,
   "refund": 0.0
  },
  "b|30|N1": {
   "cost": 0.0,
   "debt": 0.0,
   "opening_reserve_vs_seed": 1.27675647831893e-15,
   "planned_below_recorded": 2.2910598725860647e-13,
   "planned_negative": 5.2348138458714185e-14,
   "refund": 0.0
  },
  "b|30|constant": {
   "cost": 0.0,
   "debt": 0.0,
   "opening_reserve_vs_seed": 1.9984014443252818e-15,
   "planned_below_recorded": 1.6790368486263428e-13,
   "planned_negative": 6.543517307339273e-14,
   "refund": 0.0
  }
 },
 "axes_x_and_levy_in_fan_ribbons_cube": true,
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

## 4. One lever at a time: the six's median time (years) and never-share, nine's never-share

| situation | lever | value | six median (P10 to P90) | six never | nine never |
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

| situation | levy | x | end threshold | gap | six median time | nine never % | promise severity | fund failure % |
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
