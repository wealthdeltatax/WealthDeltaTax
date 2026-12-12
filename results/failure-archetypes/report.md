# What a failure looks like, defined from run 8 (brief 382c, S1 and S2)

Point of run 8: x 10, levy N1, seed 20261118, 10,000 paths, horizon 300 years. Situation a = baseline; b = the second situation of 288c. Breach = unmet replaced revenue above 0.01% of GDP in a year (288c materiality tier). Tables: `tables/*.csv`; rules: `analyse.py`. Every threshold below is a **proposal with its evidence**; none is chosen.

## Archetype rules (exclusive, in this order)

1. never breach: no breach year. 2. early collapse: first breach in year 100 or earlier. 3. breach and recover: breaches, none in the last 10 years. 4. long persistent hole: still in breach at the end, longest spell 100 years or more. 5. late slow drain: still in breach at the end, first breach after year 100, spell under 100 years.

Archetypes 4 and 5 share one mechanism (L drains over about 130 years, then cash falls short and stays short); they differ only in how long the spell lasted before the horizon ended, so the split is a horizon effect, not a different path type. The 300-year horizon censors every spell that starts late.

## Findings (point of run 8; figures from the tables below)

- Situation a: 84.1% never breach, 15.9% breach. Of the breaching paths almost all (1,432 of 1,586) breach after year 100 and are still in breach at year 300; only 3 breach by year 100 and 151 recover. Situation b: 99.1% never breach, 0.8% breach and recover (spell median 2 years), 6 paths end in breach, none collapse early.
- The typical path to a breach is one slow drain: L peaks around year 100 to 120 and is 10% below its peak by year 13 to 16, the runway drops under 30 about 36 years before the first breach, under 20 about 23, under 10 about 10 and under 5 about 4 (median, situation a).
- Runway under 30, 20, 10 and 5 years, read from year 50, fires before the breach on all 1,432 late-breach paths; the false-alarm shares among never-breach paths are 2.9%, 1.0%, 0.2% and 0.1%. L against its target fires only 1 to 2 years ahead, and cash against cost fires on every path, so neither is a usable warning as defined.
- The old flags do not grade a breach: the fund flag at 1e-9 catches every breach path and 0.8% of never-breach paths in a, so it is a near copy of the breach; the "never finishes" marker mixes the two (it is 12% of 1 to 9 year breaches, 49% of 10 to 49 year ones and 95% to 100% of those of 50 years or more).
- Runway tier R4 (under 5 years) includes paths where L has reached 0 (runway 0); it is the breach in another unit, not an earlier warning.

## Situation a: archetypes (S1, part 1)

Years are model years; medians over the paths in the group that reach the event. `rw` = runway = L at the start of the year over the structural gap (D minus cash paid), read from year 50. Shares sum to 100%.

| archetype | paths | share_pct | L_falls_10pct_median | first_breach_median | L_peak_year_median | rw30_median | rw30_share_pct | rw20_median | rw20_share_pct | rw10_median | rw10_share_pct | rw5_median | rw5_share_pct | gap_at_first_breach_median | maxgap_median | maxgap_p90 | spell_median | spell_p90 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| never breach | 8414 | 84.1 | 16.0 | nan | 298.0 | 165.5 | 2.9 | 234.0 | 1.0 | 295.0 | 0.2 | 299.0 | 0.1 | nan | nan | nan | nan | nan |
| early collapse | 3 | 0.0 | 15.0 | 93.0 | 71.0 | 73.0 | 100.0 | 79.0 | 100.0 | 84.0 | 100.0 | 90.0 | 100.0 | 1.9 | 8.1 | 8.9 | 144.0 | 195.2 |
| breach and recover | 151 | 1.5 | 12.0 | 147.0 | 121.0 | 113.0 | 100.0 | 124.0 | 100.0 | 134.0 | 100.0 | 141.0 | 100.0 | 4.1 | 11.6 | 19.3 | 46.0 | 95.0 |
| late slow drain | 791 | 7.9 | 13.0 | 209.0 | 121.0 | 154.0 | 100.0 | 179.0 | 100.0 | 198.0 | 100.0 | 205.0 | 100.0 | 7.7 | 22.1 | 31.5 | 67.0 | 94.0 |
| long persistent hole | 641 | 6.4 | 13.0 | 166.0 | 97.0 | 130.0 | 100.0 | 143.0 | 100.0 | 155.0 | 100.0 | 162.0 | 100.0 | 6.5 | 15.3 | 21.6 | 127.0 | 160.0 |

## Situation b: archetypes (S1, part 1)

Years are model years; medians over the paths in the group that reach the event. `rw` = runway = L at the start of the year over the structural gap (D minus cash paid), read from year 50. Shares sum to 100%.

| archetype | paths | share_pct | L_falls_10pct_median | first_breach_median | L_peak_year_median | rw30_median | rw30_share_pct | rw20_median | rw20_share_pct | rw10_median | rw10_share_pct | rw5_median | rw5_share_pct | gap_at_first_breach_median | maxgap_median | maxgap_p90 | spell_median | spell_p90 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| never breach | 9910 | 99.1 | 20.0 | nan | 298.0 | 117.0 | 6.2 | 130.0 | 3.4 | 153.0 | 1.2 | 148.0 | 0.5 | nan | nan | nan | nan | nan |
| early collapse | 0 | 0.0 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| breach and recover | 84 | 0.8 | 15.5 | 170.0 | 299.0 | 107.0 | 100.0 | 122.0 | 100.0 | 141.0 | 100.0 | 157.5 | 100.0 | 6.6 | 19.4 | 29.1 | 2.0 | 2.0 |
| late slow drain | 6 | 0.1 | 21.5 | 239.5 | 124.0 | 187.5 | 100.0 | 192.0 | 100.0 | 216.0 | 100.0 | 233.0 | 100.0 | 3.9 | 29.9 | 31.5 | 11.0 | 33.0 |
| long persistent hole | 0 | 0.0 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## Situation a: leading indicators for the late-drain and long-hole paths (S1, part 2)

Group = paths still in breach at the end with first breach after year 100. Lead = first breach year minus the year the signal first fires. A false alarm is a never-breach path where the signal fires at all. `rw` = runway under 30/20/10/5 years; `lr` = L under 50% or 25% of its target; `cov` = cash under 90% or 50% of the cost D. Read from year 50 or from year 1.

| signal | read_from_year | group_paths | fires_before_breach | fires_pct | lead_p10 | lead_median | lead_p90 | never_paths | false_alarm_paths | false_alarm_pct |
|---|---|---|---|---|---|---|---|---|---|---|
| rw30 | 50 | 1432 | 1432 | 100.0 | 22.0 | 36.0 | 71.0 | 8414 | 242 | 2.9 |
| rw30 | 1 | 1432 | 1432 | 100.0 | 22.0 | 36.0 | 73.0 | 8414 | 307 | 3.6 |
| rw20 | 50 | 1432 | 1432 | 100.0 | 15.0 | 23.0 | 41.0 | 8414 | 83 | 1.0 |
| rw20 | 1 | 1432 | 1432 | 100.0 | 15.0 | 23.0 | 43.0 | 8414 | 148 | 1.8 |
| rw10 | 50 | 1432 | 1432 | 100.0 | 7.0 | 10.0 | 16.0 | 8414 | 17 | 0.2 |
| rw10 | 1 | 1432 | 1432 | 100.0 | 7.0 | 10.0 | 16.0 | 8414 | 82 | 1.0 |
| rw5 | 50 | 1432 | 1432 | 100.0 | 3.0 | 4.0 | 6.0 | 8414 | 5 | 0.1 |
| rw5 | 1 | 1432 | 1432 | 100.0 | 3.0 | 4.0 | 6.0 | 8414 | 70 | 0.8 |
| lr50 | 50 | 1432 | 1432 | 100.0 | 1.0 | 2.0 | 3.0 | 8414 | 0 | 0.0 |
| lr50 | 1 | 1432 | 1432 | 100.0 | 133.0 | 180.0 | 245.9 | 8414 | 8414 | 100.0 |
| lr25 | 50 | 1432 | 1281 | 89.5 | 1.0 | 1.0 | 1.0 | 8414 | 0 | 0.0 |
| lr25 | 1 | 1432 | 1432 | 100.0 | 133.0 | 180.0 | 245.9 | 8414 | 8414 | 100.0 |
| cov90 | 50 | 1432 | 1432 | 100.0 | 82.0 | 128.0 | 195.0 | 8414 | 8414 | 100.0 |
| cov90 | 1 | 1432 | 1432 | 100.0 | 116.0 | 163.0 | 231.0 | 8414 | 8414 | 100.0 |
| cov50 | 50 | 1432 | 1432 | 100.0 | 82.0 | 128.0 | 194.0 | 8414 | 8414 | 100.0 |
| cov50 | 1 | 1432 | 1432 | 100.0 | 116.0 | 163.0 | 231.0 | 8414 | 8414 | 100.0 |

## Situation b: leading indicators for the late-drain and long-hole paths (S1, part 2)

Group = paths still in breach at the end with first breach after year 100. Lead = first breach year minus the year the signal first fires. A false alarm is a never-breach path where the signal fires at all. `rw` = runway under 30/20/10/5 years; `lr` = L under 50% or 25% of its target; `cov` = cash under 90% or 50% of the cost D. Read from year 50 or from year 1.

| signal | read_from_year | group_paths | fires_before_breach | fires_pct | lead_p10 | lead_median | lead_p90 | never_paths | false_alarm_paths | false_alarm_pct |
|---|---|---|---|---|---|---|---|---|---|---|
| rw30 | 50 | 6 | 6 | 100.0 | 25.5 | 49.0 | 98.0 | 9910 | 616 | 6.2 |
| rw30 | 1 | 6 | 6 | 100.0 | 25.5 | 49.0 | 98.0 | 9910 | 645 | 6.5 |
| rw20 | 50 | 6 | 6 | 100.0 | 19.0 | 24.0 | 76.0 | 9910 | 338 | 3.4 |
| rw20 | 1 | 6 | 6 | 100.0 | 19.0 | 24.0 | 76.0 | 9910 | 369 | 3.7 |
| rw10 | 50 | 6 | 6 | 100.0 | 7.5 | 12.0 | 36.5 | 9910 | 117 | 1.2 |
| rw10 | 1 | 6 | 6 | 100.0 | 7.5 | 12.0 | 36.5 | 9910 | 148 | 1.5 |
| rw5 | 50 | 6 | 6 | 100.0 | 3.0 | 4.5 | 12.5 | 9910 | 45 | 0.5 |
| rw5 | 1 | 6 | 6 | 100.0 | 3.0 | 4.5 | 12.5 | 9910 | 76 | 0.8 |
| lr50 | 50 | 6 | 6 | 100.0 | 1.0 | 1.5 | 6.5 | 9910 | 21 | 0.2 |
| lr50 | 1 | 6 | 6 | 100.0 | 205.0 | 238.5 | 291.0 | 9910 | 9910 | 100.0 |
| lr25 | 50 | 6 | 4 | 66.7 | 1.0 | 1.0 | 2.4 | 9910 | 10 | 0.1 |
| lr25 | 1 | 6 | 6 | 100.0 | 205.0 | 238.5 | 291.0 | 9910 | 9910 | 100.0 |
| cov90 | 50 | 6 | 6 | 100.0 | 153.0 | 187.0 | 239.0 | 9910 | 9910 | 100.0 |
| cov90 | 1 | 6 | 6 | 100.0 | 191.0 | 224.0 | 267.5 | 9910 | 9910 | 100.0 |
| cov50 | 50 | 6 | 6 | 100.0 | 153.0 | 187.0 | 239.0 | 9910 | 9910 | 100.0 |
| cov50 | 1 | 6 | 6 | 100.0 | 191.0 | 224.0 | 267.5 | 9910 | 9910 | 100.0 |

The cover signals (`cov`) fire on every path from the first years, because cash covers under 90% of D everywhere: they carry no information as defined and are reported only to show that. The `lr` signals fire about one or two years before the breach, so they are not leading. The runway signals lead by years to decades.

## Situation a: proposed definitions and what the old markers say (S2)

Three axes, each a short set of tiers. Cut points are proposals (round numbers near the spread of the breaching paths). Old markers: the fund flag at 1e-9 and "never finishes" (all lines done, or the first six) are listed per tier as shares of the paths in the tier. Political failure is not recorded in the features and is not compared.

| axis | tier | paths | share_of_all_pct | old_fund_flag_1e-9_pct | old_never_finishes_pct | old_never_finishes_six_pct |
|---|---|---|---|---|---|---|
| severity: maximum gap, % of GDP | S0: under 5% | 16 | 0.2 | 100.0 | 93.8 | 75.0 |
| severity: maximum gap, % of GDP | S1: 5 to 10% | 198 | 2.0 | 100.0 | 99.5 | 28.3 |
| severity: maximum gap, % of GDP | S2: 10 to 20% | 785 | 7.8 | 100.0 | 99.6 | 0.0 |
| severity: maximum gap, % of GDP | S3: 20% or more | 587 | 5.9 | 100.0 | 84.0 | 0.0 |
| persistence: years in breach | P1: 1 to 9 years | 17 | 0.2 | 100.0 | 11.8 | 0.0 |
| persistence: years in breach | P2: 10 to 49 | 122 | 1.2 | 100.0 | 49.2 | 0.0 |
| persistence: years in breach | P3: 50 to 99 | 475 | 4.8 | 100.0 | 95.4 | 0.8 |
| persistence: years in breach | P4: 100 or more | 972 | 9.7 | 100.0 | 100.0 | 6.6 |
| runway: lowest runway reached from year 50 | R0: 30 or more | 8172 | 81.7 | 0.8 | 0.2 | 0.0 |
| runway: lowest runway reached from year 50 | R1: 20 to 30 | 159 | 1.6 | 0.0 | 0.6 | 0.0 |
| runway: lowest runway reached from year 50 | R2: 10 to 20 | 66 | 0.7 | 0.0 | 3.0 | 0.0 |
| runway: lowest runway reached from year 50 | R3: 5 to 10 | 12 | 0.1 | 0.0 | 8.3 | 0.0 |
| runway: lowest runway reached from year 50 | R4: under 5 | 1591 | 15.9 | 99.7 | 93.5 | 4.3 |

Old markers by archetype (Situation a):

| archetype | paths | fund_flag_1e-9_pct | breach_1e-4_pct | never_finishes_pct | never_finishes_six_pct |
|---|---|---|---|---|---|
| never breach | 8414 | 0.8 | 0.0 | 0.3 | 0.0 |
| early collapse | 3 | 100.0 | 100.0 | 100.0 | 33.3 |
| breach and recover | 151 | 100.0 | 100.0 | 97.4 | 5.3 |
| late slow drain | 791 | 100.0 | 100.0 | 88.0 | 5.2 |
| long persistent hole | 641 | 100.0 | 100.0 | 100.0 | 2.8 |

## Situation b: proposed definitions and what the old markers say (S2)

Three axes, each a short set of tiers. Cut points are proposals (round numbers near the spread of the breaching paths). Old markers: the fund flag at 1e-9 and "never finishes" (all lines done, or the first six) are listed per tier as shares of the paths in the tier. Political failure is not recorded in the features and is not compared.

| axis | tier | paths | share_of_all_pct | old_fund_flag_1e-9_pct | old_never_finishes_pct | old_never_finishes_six_pct |
|---|---|---|---|---|---|---|
| severity: maximum gap, % of GDP | S0: under 5% | 4 | 0.0 | 100.0 | 0.0 | 0.0 |
| severity: maximum gap, % of GDP | S1: 5 to 10% | 8 | 0.1 | 100.0 | 0.0 | 0.0 |
| severity: maximum gap, % of GDP | S2: 10 to 20% | 35 | 0.3 | 100.0 | 0.0 | 0.0 |
| severity: maximum gap, % of GDP | S3: 20% or more | 43 | 0.4 | 100.0 | 9.3 | 0.0 |
| persistence: years in breach | P1: 1 to 9 years | 68 | 0.7 | 100.0 | 0.0 | 0.0 |
| persistence: years in breach | P2: 10 to 49 | 19 | 0.2 | 100.0 | 5.3 | 0.0 |
| persistence: years in breach | P3: 50 to 99 | 3 | 0.0 | 100.0 | 100.0 | 0.0 |
| persistence: years in breach | P4: 100 or more | 0 | 0.0 | nan | nan | nan |
| runway: lowest runway reached from year 50 | R0: 30 or more | 9294 | 92.9 | 0.3 | 0.0 | 0.0 |
| runway: lowest runway reached from year 50 | R1: 20 to 30 | 278 | 2.8 | 0.7 | 0.0 | 0.0 |
| runway: lowest runway reached from year 50 | R2: 10 to 20 | 221 | 2.2 | 0.0 | 0.0 | 0.0 |
| runway: lowest runway reached from year 50 | R3: 5 to 10 | 72 | 0.7 | 0.0 | 0.0 | 0.0 |
| runway: lowest runway reached from year 50 | R4: under 5 | 135 | 1.4 | 67.4 | 3.0 | 0.0 |

Old markers by archetype (Situation b):

| archetype | paths | fund_flag_1e-9_pct | breach_1e-4_pct | never_finishes_pct | never_finishes_six_pct |
|---|---|---|---|---|---|
| never breach | 9910 | 0.3 | 0.0 | 0.0 | 0.0 |
| early collapse | 0 | 0.0 | 0.0 | 0.0 | 0.0 |
| breach and recover | 84 | 100.0 | 100.0 | 1.2 | 0.0 |
| late slow drain | 6 | 100.0 | 100.0 | 50.0 | 0.0 |
| long persistent hole | 0 | 0.0 | 0.0 | 0.0 | 0.0 |

## Grid (22 cells, first 1,000 paths each): archetype shares

| situation | x | levy | paths | never_breach_pct | early_collapse_pct | breach_and_recover_pct | late_slow_drain_pct | long_persistent_hole_pct | maxgap_median_of_breaching |
|---|---|---|---|---|---|---|---|---|---|
| a | 5 | N1 | 1000 | 99.8 | 0.0 | 0.0 | 0.2 | 0.0 | 8.8 |
| a | 5 | N2 | 1000 | 99.9 | 0.0 | 0.0 | 0.1 | 0.0 | 4.0 |
| a | 5 | N3 | 1000 | 99.9 | 0.0 | 0.0 | 0.1 | 0.0 | 5.6 |
| a | 10 | N2 | 1000 | 92.1 | 0.0 | 0.4 | 5.1 | 2.4 | 16.5 |
| a | 10 | N3 | 1000 | 95.0 | 0.0 | 0.4 | 3.6 | 1.0 | 19.2 |
| a | 20 | N1 | 1000 | 39.5 | 27.1 | 1.8 | 6.6 | 25.0 | 21.6 |
| a | 20 | N2 | 1000 | 50.3 | 14.3 | 1.9 | 9.2 | 24.3 | 24.0 |
| a | 20 | N3 | 1000 | 59.4 | 6.5 | 2.1 | 12.1 | 19.9 | 27.0 |
| a | 30 | N1 | 1000 | 17.9 | 67.5 | 0.1 | 1.5 | 13.0 | 21.1 |
| a | 30 | N2 | 1000 | 24.0 | 54.3 | 0.2 | 3.7 | 17.8 | 25.6 |
| a | 30 | N3 | 1000 | 33.8 | 41.9 | 0.6 | 6.6 | 17.1 | 28.2 |
| b | 5 | N1 | 1000 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| b | 5 | N2 | 1000 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| b | 5 | N3 | 1000 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| b | 10 | N2 | 1000 | 99.7 | 0.0 | 0.3 | 0.0 | 0.0 | 15.6 |
| b | 10 | N3 | 1000 | 99.8 | 0.0 | 0.2 | 0.0 | 0.0 | 10.1 |
| b | 20 | N1 | 1000 | 58.3 | 19.3 | 7.0 | 14.9 | 0.5 | 30.9 |
| b | 20 | N2 | 1000 | 68.2 | 11.5 | 9.9 | 10.4 | 0.0 | 31.0 |
| b | 20 | N3 | 1000 | 76.7 | 6.9 | 11.9 | 4.5 | 0.0 | 30.8 |
| b | 30 | N1 | 1000 | 30.3 | 56.2 | 0.9 | 8.4 | 4.2 | 31.5 |
| b | 30 | N2 | 1000 | 40.4 | 46.6 | 2.2 | 9.4 | 1.4 | 31.5 |
| b | 30 | N3 | 1000 | 46.9 | 37.6 | 4.0 | 11.0 | 0.5 | 31.5 |

## Limits

- 300-year horizon: late breaches have censored spells; the "long hole" and "late drain" split moves with the horizon.
- The grid cells use 1,000 paths; a share of 1% there is 10 paths.
- The old fund flag (1e-9) and the breach (0.01% of GDP) differ in the paths they catch; see the old-markers tables.
- No model setting and no baseline was changed. No definition is applied to a pass-or-fail test (370c).
