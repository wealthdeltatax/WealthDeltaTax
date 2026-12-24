# 311c tables: economic effect scenarios, stage one

Brief 311c, commit `68e913a6`, seeds [20261118, 20261125, 20261201], 200 paths each (pooled, 600 a cell), horizon 300 years, 246 runs (0 errors), x_used {'a': 23.7, 'b': 49.4}. **Every effect is assumed, none is estimated:** a row is the fiscal consequence of a stated size of an effect the data cannot show. 310c's severity marks are merged and are not in this run. Constants (levers.json, judgement): {'asset_pass': 0.5, 'capital_share': 0.4, 'ramp_years': 20, 'inflow_years': 10, 'note': 'levers.json defaults; judgement, not estimates'}.

Years are from the start year (the fill year is year 1) unless "calendar"; never = not complete within the horizon; the median and the P90 count never as infinity. The bloc is the share of households better off at year 30 (M16, independent reading), median over paths.

## 0. Checks before the study

| situation | every lever at 0 against the base cell: differences | political failures (of the first 1,000 paths, 100 years) | fund failures | 268c stored | match |
|---|---:|---:|---:|---|---|
| a | 0 | 236 | 2 | 236 and 2 | True |
| b | 0 | 193 | 0 | 193 and 0 | True |

The levers at 0 are also checked byte for byte through the command line by `tests/model/model_v3/test_effects.py` E8 (run on the pull request).

## 1. Each lever, one at a time (both situations)

### none (today)

| sit | size | six: median / P90 / never | nine: median / P90 / never | fund failure | political failure | bloc at year 30, six / nine (net pounds a household, six) |
|---|---:|---|---|---:|---:|---|
| a | base | 40 / 54 / 0.0% | 93 / never / 19.5% | 8.8% | 50.3% | 67.3% / 67.3% (-357) |
| b | base | 21 / 23 / 0.0% | 42 / 76 / 0.0% | 0.0% | 25.7% | 66.4% / 75.6% (105) |

### E1 output level boost, %

| sit | size | six: median / P90 / never | nine: median / P90 / never | fund failure | political failure | bloc at year 30, six / nine (net pounds a household, six) |
|---|---:|---|---|---:|---:|---|
| a | 1 | 39 / 53 / 0.0% | 94 / never / 20.0% | 9.5% | 51.7% | 67.9% / 67.9% (-324) |
| a | 2 | 39 / 53 / 0.0% | 94 / never / 20.7% | 9.8% | 51.7% | 68.1% / 68.1% (-301) |
| a | 5 | 39 / 52 / 0.0% | 94 / never / 20.8% | 9.0% | 53.5% | 69.9% / 69.9% (-230) |
| a | 10 | 39 / 52 / 0.0% | 95 / never / 24.2% | 9.8% | 55.2% | 71.0% / 71.0% (-106) |
| b | 1 | 21 / 23 / 0.0% | 42 / 77 / 0.0% | 0.0% | 26.3% | 66.7% / 76.0% (172) |
| b | 2 | 21 / 23 / 0.0% | 42 / 78 / 0.0% | 0.0% | 27.7% | 67.0% / 76.2% (237) |
| b | 5 | 21 / 23 / 0.0% | 43 / 83 / 0.0% | 0.0% | 29.7% | 68.1% / 77.2% (425) |
| b | 10 | 21 / 23 / 0.0% | 43 / 87 / 0.0% | 0.0% | 36.3% | 70.1% / 78.2% (713) |

### E2 extra growth, points a year

| sit | size | six: median / P90 / never | nine: median / P90 / never | fund failure | political failure | bloc at year 30, six / nine (net pounds a household, six) |
|---|---:|---|---|---:|---:|---|
| a | 0.1 | 40 / 54 / 0.0% | 96 / never / 21.0% | 7.8% | 53.0% | 67.9% / 67.9% (-329) |
| a | 0.25 | 41 / 55 / 0.0% | 97 / never / 24.7% | 5.0% | 55.3% | 68.0% / 68.0% (-302) |
| a | 0.5 | 42 / 59 / 0.0% | 100 / never / 29.8% | 3.3% | 60.7% | 68.1% / 68.1% (-323) |
| a | 1 | 45 / 63 / 0.0% | 107 / never / 35.2% | 0.8% | 66.0% | 67.8% / 67.8% (-284) |
| b | 0.1 | 21 / 23 / 0.0% | 43 / 83 / 0.0% | 0.0% | 31.8% | 67.2% / 76.5% (299) |
| b | 0.25 | 21 / 23 / 0.0% | 43 / 91 / 0.0% | 0.2% | 42.0% | 68.3% / 77.6% (444) |
| b | 0.5 | 21 / 23 / 0.0% | 43 / 106 / 0.0% | 0.3% | 56.7% | 70.8% / 78.6% (810) |
| b | 1 | 21 / 26 / 0.0% | 46 / 188 / 2.8% | 0.3% | 74.0% | 73.1% / 80.6% (1,240) |

### E3 productivity, %

| sit | size | six: median / P90 / never | nine: median / P90 / never | fund failure | political failure | bloc at year 30, six / nine (net pounds a household, six) |
|---|---:|---|---|---:|---:|---|
| a | 1 | 40 / 54 / 0.0% | 94 / never / 19.5% | 8.7% | 51.5% | 67.8% / 67.8% (-344) |
| a | 2 | 40 / 54 / 0.0% | 95 / never / 20.2% | 9.3% | 52.0% | 67.9% / 67.9% (-335) |
| a | 5 | 40 / 54 / 0.0% | 95 / never / 20.5% | 9.2% | 52.5% | 68.8% / 68.8% (-283) |
| a | 10 | 41 / 54 / 0.0% | 96 / never / 22.2% | 10.5% | 53.8% | 68.9% / 68.9% (-250) |
| b | 1 | 21 / 23 / 0.0% | 43 / 76 / 0.0% | 0.0% | 26.5% | 66.7% / 75.8% (183) |
| b | 2 | 21 / 23 / 0.0% | 43 / 78 / 0.0% | 0.0% | 27.8% | 67.1% / 76.3% (259) |
| b | 5 | 21 / 23 / 0.0% | 43 / 83 / 0.0% | 0.0% | 29.3% | 68.3% / 77.2% (447) |
| b | 10 | 21 / 23 / 0.0% | 43 / 87 / 0.0% | 0.0% | 35.5% | 70.1% / 78.6% (729) |

### E4 efficiency dividend, %

| sit | size | six: median / P90 / never | nine: median / P90 / never | fund failure | political failure | bloc at year 30, six / nine (net pounds a household, six) |
|---|---:|---|---|---:|---:|---|
| a | 1 | 40 / 54 / 0.0% | 94 / never / 19.5% | 9.0% | 51.3% | 67.8% / 67.8% (-350) |
| a | 2 | 40 / 54 / 0.0% | 94 / never / 19.7% | 9.3% | 51.2% | 67.9% / 67.9% (-332) |
| a | 5 | 40 / 54 / 0.0% | 95 / never / 20.3% | 8.7% | 52.0% | 68.2% / 68.2% (-300) |
| a | 10 | 40 / 54 / 0.0% | 95 / never / 21.5% | 9.7% | 52.7% | 68.9% / 68.9% (-261) |
| b | 1 | 21 / 23 / 0.0% | 42 / 76 / 0.0% | 0.0% | 26.3% | 66.7% / 75.8% (176) |
| b | 2 | 21 / 23 / 0.0% | 43 / 78 / 0.0% | 0.0% | 27.7% | 67.0% / 76.2% (245) |
| b | 5 | 21 / 23 / 0.0% | 43 / 82 / 0.0% | 0.0% | 29.0% | 68.1% / 77.1% (409) |
| b | 10 | 21 / 23 / 0.0% | 43 / 86 / 0.0% | 0.0% | 35.2% | 69.8% / 78.2% (660) |

### B1 taxable base growth, points a year

| sit | size | six: median / P90 / never | nine: median / P90 / never | fund failure | political failure | bloc at year 30, six / nine (net pounds a household, six) |
|---|---:|---|---|---:|---:|---|
| a | 0.5 | 37 / 51 / 0.0% | 89 / 290 / 9.7% | 6.0% | 44.3% | 64.5% / 64.5% (-569) |
| a | 1 | 35 / 48 / 0.0% | 86 / 245 / 3.8% | 2.8% | 37.5% | 60.9% / 60.9% (-995) |
| a | 1.5 | 34 / 45 / 0.0% | 83 / 209 / 1.0% | 1.3% | 31.3% | 56.5% / 56.5% (-1,574) |
| a | 2 | 34 / 43 / 0.0% | 80 / 173 / 0.0% | 0.2% | 26.3% | 54.2% / 54.2% (-2,430) |
| b | 0.5 | 21 / 23 / 0.0% | 42 / 57 / 0.0% | 0.0% | 22.0% | 62.7% / 71.9% (-620) |
| b | 1 | 21 / 23 / 0.0% | 42 / 51 / 0.0% | 0.0% | 19.8% | 59.0% / 68.7% (-1,609) |
| b | 1.5 | 21 / 23 / 0.0% | 42 / 48 / 0.0% | 0.0% | 16.0% | 55.7% / 65.1% (-2,855) |
| b | 2 | 21 / 22 / 0.0% | 42 / 46 / 0.0% | 0.0% | 13.5% | 50.8% / 60.4% (-4,336) |

### M1 inbound (+) or flight (-), % of payers' wealth a year for 10 years

| sit | size | six: median / P90 / never | nine: median / P90 / never | fund failure | political failure | bloc at year 30, six / nine (net pounds a household, six) |
|---|---:|---|---|---:|---:|---|
| a | -2 | 41 / 54 / 0.0% | 96 / never / 22.0% | 11.7% | 53.7% | 70.9% / 70.9% (-108) |
| a | -1 | 40 / 54 / 0.0% | 96 / never / 20.7% | 10.8% | 52.5% | 68.8% / 68.8% (-236) |
| a | 0.5 | 39 / 54 / 0.0% | 93 / never / 18.7% | 8.5% | 49.5% | 66.7% / 66.7% (-353) |
| a | 1 | 39 / 53 / 0.0% | 92 / never / 18.5% | 8.3% | 47.7% | 66.3% / 66.3% (-315) |
| a | 2 | 38 / 53 / 0.0% | 92 / never / 18.0% | 7.8% | 46.3% | 65.3% / 65.3% (-393) |
| b | -2 | 21 / 23 / 0.0% | 42 / 81 / 0.0% | 0.0% | 27.3% | 68.4% / 77.8% (537) |
| b | -1 | 21 / 23 / 0.0% | 42 / 79 / 0.0% | 0.0% | 26.8% | 67.3% / 76.8% (333) |
| b | 0.5 | 21 / 23 / 0.0% | 43 / 73 / 0.0% | 0.0% | 25.2% | 66.0% / 75.2% (16) |
| b | 1 | 21 / 23 / 0.0% | 43 / 74 / 0.0% | 0.0% | 24.7% | 65.5% / 74.8% (-116) |
| b | 2 | 21 / 23 / 0.0% | 43 / 60 / 0.0% | 0.0% | 23.8% | 64.5% / 73.5% (-271) |

### T1 shock dampening, share

| sit | size | six: median / P90 / never | nine: median / P90 / never | fund failure | political failure | bloc at year 30, six / nine (net pounds a household, six) |
|---|---:|---|---|---:|---:|---|
| a | 0.25 | 38 / 52 / 0.0% | 90 / never / 11.2% | 4.2% | 46.7% | 66.0% / 66.0% (-444) |
| a | 0.5 | 37 / 51 / 0.0% | 87 / 259 / 4.5% | 0.8% | 40.5% | 65.9% / 65.9% (-430) |
| a | 0.75 | 35 / 47 / 0.0% | 84 / 219 / 0.7% | 0.0% | 34.7% | 65.8% / 65.8% (-575) |
| a | 1 | 34 / 44 / 0.0% | 81 / 194 / 0.2% | 0.0% | 30.5% | 65.9% / 65.9% (-613) |
| b | 0.25 | 21 / 22 / 0.0% | 42 / 59 / 0.0% | 0.0% | 22.0% | 65.1% / 74.6% (-282) |
| b | 0.5 | 21 / 22 / 0.0% | 42 / 50 / 0.0% | 0.0% | 19.2% | 62.7% / 72.5% (-777) |
| b | 0.75 | 21 / 22 / 0.0% | 42 / 47 / 0.0% | 0.0% | 15.5% | 60.8% / 71.5% (-1,203) |
| b | 1 | 21 / 22 / 0.0% | 42 / 44 / 0.0% | 0.0% | 13.5% | 59.1% / 69.9% (-1,708) |

### S1 spending response, share

| sit | size | six: median / P90 / never | nine: median / P90 / never | fund failure | political failure | bloc at year 30, six / nine (net pounds a household, six) |
|---|---:|---|---|---:|---:|---|
| a | 0.1 | 40 / 54 / 0.0% | 93 / never / 16.0% | 6.8% | 43.2% | 67.3% / 67.3% (-357) |
| a | 0.2 | 40 / 54 / 0.0% | 92 / never / 10.8% | 6.3% | 34.5% | 67.3% / 67.3% (-357) |
| a | 0.3 | 40 / 54 / 0.0% | 91 / 191 / 6.3% | 4.3% | 26.0% | 67.3% / 67.3% (-357) |
| a | 0.5 | 40 / 54 / 0.0% | 91 / 113 / 1.2% | 1.8% | 11.2% | 67.3% / 67.3% (-357) |
| b | 0.1 | 21 / 23 / 0.0% | 42 / 51 / 0.0% | 0.0% | 14.8% | 66.4% / 75.6% (105) |
| b | 0.2 | 21 / 23 / 0.0% | 42 / 48 / 0.0% | 0.0% | 6.7% | 66.4% / 75.6% (105) |
| b | 0.3 | 21 / 23 / 0.0% | 42 / 47 / 0.0% | 0.0% | 1.3% | 66.4% / 75.6% (105) |
| b | 0.5 | 21 / 23 / 0.0% | 42 / 47 / 0.0% | 0.0% | 0.0% | 66.4% / 75.6% (105) |

### S1 debt-service inflow, % of GDP a year

| sit | size | six: median / P90 / never | nine: median / P90 / never | fund failure | political failure | bloc at year 30, six / nine (net pounds a household, six) |
|---|---:|---|---|---:|---:|---|
| a | 0.25 | 40 / 54 / 0.0% | 93 / never / 17.5% | 7.2% | 48.3% | 67.3% / 67.3% (-357) |
| a | 0.5 | 40 / 54 / 0.0% | 93 / never / 17.2% | 5.8% | 46.2% | 67.3% / 67.3% (-366) |
| a | 0.75 | 40 / 54 / 0.0% | 93 / never / 16.8% | 4.3% | 44.5% | 67.2% / 67.2% (-373) |
| a | 1 | 40 / 54 / 0.0% | 93 / never / 16.2% | 3.7% | 43.0% | 67.2% / 67.2% (-373) |
| b | 0.25 | 21 / 23 / 0.0% | 42 / 73 / 0.0% | 0.0% | 23.8% | 66.4% / 75.6% (105) |
| b | 0.5 | 21 / 23 / 0.0% | 42 / 64 / 0.0% | 0.0% | 22.7% | 66.4% / 75.6% (105) |
| b | 0.75 | 21 / 23 / 0.0% | 42 / 57 / 0.0% | 0.0% | 21.0% | 66.4% / 75.6% (105) |
| b | 1 | 21 / 23 / 0.0% | 42 / 55 / 0.0% | 0.0% | 20.0% | 66.4% / 75.6% (105) |

## 2. Break-even sizes (targets set by the author, 2026-12-08)

The base is far from the old 50 and 25 year targets (the six take a median of 40 years in (a) and 21 in (b), from the start year; 45 and 26 by calendar year; the nine never finish in 19.5% of (a) paths, P90 of the six 54 and 23 years), so the targets are what an effect has to buy against the base. Each is found on the grid of sizes (section 1) by linear interpolation between the two neighbouring sizes, pooled paths. "not reached in range" means no size on the grid reaches the target; nothing is extrapolated beyond the largest size. "at base" means the base already meets it. The range of each lever is its grid in section 1 (the module allows more). Every size is an assumption.

### 2.1 The size that saves 5 and 10 years on the six's median, from the start year

| lever | range | situation a: 5 years | situation a: 10 years | situation b: 5 years | situation b: 10 years |
|---|---|---|---|---|---|
| E1 output level boost, % | 1 to 10 | not reached in range | not reached in range | not reached in range | not reached in range |
| E2 extra growth, points a year | 0.1 to 1 | not reached in range | not reached in range | not reached in range | not reached in range |
| E3 productivity, % | 1 to 10 | not reached in range | not reached in range | not reached in range | not reached in range |
| E4 efficiency dividend, % | 1 to 10 | not reached in range | not reached in range | not reached in range | not reached in range |
| B1 taxable base growth, points a year | 0.5 to 2 | 1 points a year | not reached in range | not reached in range | not reached in range |
| M1 inbound (+) or flight (-), % of payers' wealth a year for 10 years | 0.5 to 2 | not reached in range | not reached in range | not reached in range | not reached in range |
| T1 shock dampening, share | 0.25 to 1 | 0.75 | not reached in range | not reached in range | not reached in range |
| S1 spending response, share | 0.1 to 0.5 | not reached in range | not reached in range | not reached in range | not reached in range |
| S1 debt-service inflow, % of GDP a year | 0.25 to 1 | not reached in range | not reached in range | not reached in range | not reached in range |

### 2.2 The same by calendar year (the median calendar year in which the six are fully replaced, sooner by 5 and by 10)

| lever | situation a: 5 | situation a: 10 | situation b: 5 | situation b: 10 |
|---|---|---|---|---|
| E1 output level boost, % | not reached in range | not reached in range | not reached in range | not reached in range |
| E2 extra growth, points a year | not reached in range | not reached in range | not reached in range | not reached in range |
| E3 productivity, % | not reached in range | not reached in range | not reached in range | not reached in range |
| E4 efficiency dividend, % | not reached in range | not reached in range | not reached in range | not reached in range |
| B1 taxable base growth, points a year | 1.5 points a year | not reached in range | not reached in range | not reached in range |
| M1 inbound (+) or flight (-), % of payers' wealth a year for 10 years | not reached in range | not reached in range | not reached in range | not reached in range |
| T1 shock dampening, share | 0.875 | not reached in range | not reached in range | not reached in range |
| S1 spending response, share | not reached in range | not reached in range | not reached in range | not reached in range |
| S1 debt-service inflow, % of GDP a year | not reached in range | not reached in range | not reached in range | not reached in range |

### 2.3 The size at which the nine's never-finish share falls to 10% and to 5% (base: 19.5% in (a), 0.0% in (b))

| lever | range | situation a: 10% | situation a: 5% | situation b: 10% | situation b: 5% |
|---|---|---|---|---|---|
| E1 output level boost, % | 1 to 10 | not reached in range | not reached in range | at base (0) | at base (0) |
| E2 extra growth, points a year | 0.1 to 1 | not reached in range | not reached in range | at base (0) | at base (0) |
| E3 productivity, % | 1 to 10 | not reached in range | not reached in range | at base (0) | at base (0) |
| E4 efficiency dividend, % | 1 to 10 | not reached in range | not reached in range | at base (0) | at base (0) |
| B1 taxable base growth, points a year | 0.5 to 2 | 0.483 points a year | 0.9 points a year | at base (0) | at base (0) |
| M1 inbound (+) or flight (-), % of payers' wealth a year for 10 years | 0.5 to 2 | not reached in range | not reached in range | at base (0) | at base (0) |
| T1 shock dampening, share | 0.25 to 1 | 0.294 | 0.481 | at base (0) | at base (0) |
| S1 spending response, share | 0.1 to 0.5 | 0.219 | 0.352 | at base (0) | at base (0) |
| S1 debt-service inflow, % of GDP a year | 0.25 to 1 | not reached in range | not reached in range | at base (0) | at base (0) |

### 2.4 The size at which the six are within 25 years in 90% of paths (P90 of the six at most 25)

| lever | range | situation a | situation b |
|---|---|---|---|
| E1 output level boost, % | 1 to 10 | not reached in range | at base (0) |
| E2 extra growth, points a year | 0.1 to 1 | not reached in range | at base (0) |
| E3 productivity, % | 1 to 10 | not reached in range | at base (0) |
| E4 efficiency dividend, % | 1 to 10 | not reached in range | at base (0) |
| B1 taxable base growth, points a year | 0.5 to 2 | not reached in range | at base (0) |
| M1 inbound (+) or flight (-), % of payers' wealth a year for 10 years | 0.5 to 2 | not reached in range | at base (0) |
| T1 shock dampening, share | 0.25 to 1 | not reached in range | at base (0) |
| S1 spending response, share | 0.1 to 0.5 | not reached in range | at base (0) |
| S1 debt-service inflow, % of GDP a year | 0.25 to 1 | not reached in range | at base (0) |

## 3. Combinations at their break-evens (E4 with B1, E4 with T1)

Each lever at its break-even for the target (the 5 and 10 years saved, from the start year, section 2.1); a lever whose break-even is not reached in range enters at its largest size and is marked **at maximum**; a combination whose levers are both at base is not run.

| sit | combination | target | status of each break-even | six: median / P90 / never | nine: median / P90 / never | fund failure | political failure | bloc at year 30, six / nine (net pounds a household, six) |
|---|---|---:|---|---|---|---:|---:|---|
| a | E4 10 + B1 2 | six median 10 years sooner than base | E4: not reached in range (at maximum); B1: not reached in range (at maximum) | 34 / 44 / 0.0% | 81 / 180 / 0.0% | 0.3% | 28.2% | 54.9% / 54.9% (-2,175) |
| a | E4 10 + B1 1 | six median 5 years sooner than base | E4: not reached in range (at maximum); B1: interpolated | 37 / 48 / 0.0% | 86 / 252 / 4.3% | 2.8% | 40.5% | 61.5% / 61.5% (-897) |
| a | E4 10 + T1 0.75 | six median 5 years sooner than base | E4: not reached in range (at maximum); T1: interpolated | 37 / 49 / 0.0% | 85 / 229 / 0.7% | 0.0% | 38.3% | 65.9% / 65.9% (-552) |
| a | E4 10 + T1 1 | six median 10 years sooner than base | E4: not reached in range (at maximum); T1: not reached in range (at maximum) | 35 / 46 / 0.0% | 82 / 200 / 0.0% | 0.0% | 32.0% | 65.1% / 65.1% (-621) |
| b | E4 10 + B1 2 | six median 5 years sooner than base | E4: not reached in range (at maximum); B1: not reached in range (at maximum) | 21 / 23 / 0.0% | 42 / 49 / 0.0% | 0.0% | 16.7% | 53.8% / 63.3% (-3,413) |
| b | E4 10 + T1 1 | six median 5 years sooner than base | E4: not reached in range (at maximum); T1: not reached in range (at maximum) | 21 / 22 / 0.0% | 42 / 46 / 0.0% | 0.0% | 18.2% | 62.5% / 73.0% (-892) |
