# 400c S2: the screen (one parameter at a time)

Written by `code`, 2026-12-14. Run 49169249689 (commit eddaa7e4, 2 parts, no failed cell): 35 rules x 14 cells x 300 paths, seed 20261118. Data: `data/screen_scores.csv`, `data/screen_cells.csv`. Identity: run 49167189811, all five hold. No rule is chosen.

## The reference
x 34, end threshold 150k, k_ln 1.0, lag 1, fixed threshold, levels 5, bands 10-30. Without a shock it breaches on no path in a or b. The six are replaced in a median 37 (a) and 31 (b) years from launch, 79 and 72 under crash A3.

## What the screen keeps
Kept if it moves the worst cell's breach share by 2 points or more, or the mean years to six by 3 years or more.

| parameter | verdict | what moved it |
|---|---|---|
| cap | keep | cap 1x GDP: worst breach 92%, six in 19 years on average; cap 3: 3.7%; cap 5: 1.0% |
| bands | keep | 5-15: worst breach 15% |
| ewma | keep | 5 years of smoothing: worst breach 36% |
| path | keep | a slower descent is 15 to 31 years slower; over 50 years worst breach 9%; controlled is 7 years slower |
| tau_0 | keep | 0.12: 4 years slower |
| step, rate_control, family, tau_m, lag (screen values), levels, dwell, dead | drop | under both limits |

Four screen parameters and `tau_0` matter, so the full budget stays (the guru's ruling). The design stage searches x, end, k_ln, lag (core) with cap, bands, ewma, path and tau_0: 9 dimensions, 256 Sobol rules and the 10 reference points. `controlled` stays out of the design (screen only).

## Limits of a one-at-a-time screen
- The reference breaches almost nowhere, so the screen can show a change doing harm but hardly any change doing good. `rate_control` in particular has little to respond to here (it takes about a year off the time to six and no path off the breach share). It costs about 10 plain rules a rule, so it is left out of the design; it can be put on the front's rules afterwards.
- Only x moves the time to six far: x 50 gives 28 and 24 years without a shock (a, b), and 29 in its slowest cell. Nothing in the screen reaches 20 years with a breach share under 5%; the only rule under 20 is cap 1x GDP, which breaches on 53% and 89% of paths without a shock. The design goes to x 70.
- The take's volatility is the same for every council setting (it comes from the schedule's receipts), so as a measure of the council's movement only the level changes separate rules.

## All rules
| change from the reference | breach %, mean / worst cell | no-shock breach %, a / b | years to six from launch, mean / worst | level changes |
|---|---|---|---|---|
| reference | 0.05 / 0.67 | 0.00 / 0.00 | 40.1 / 79.0 | 49 |
| bands 15-45 | 0.00 / 0.00 | 0.00 / 0.00 | 41.0 / 82.5 | 47 |
| bands 5-15 | 8.26 / 14.67 | 7.67 / 10.33 | 39.8 / 76.0 | 38 |
| cap 1 | 69.19 / 91.67 | 53.33 / 88.67 | 18.9 / 23.0 | 78 |
| cap 2 | 9.45 / 21.33 | 3.33 / 20.67 | 34.7 / 74.0 | 81 |
| cap 3 | 1.79 / 3.67 | 0.00 / 3.33 | 38.8 / 78.0 | 79 |
| cap 5 | 0.36 / 1.00 | 0.00 / 0.67 | 39.6 / 78.0 | 72 |
| council off | 88.67 / 98.00 | 85.67 / 76.33 | 39.8 / 77.0 | 0 |
| dead 0.3 | 0.07 / 0.67 | 0.00 / 0.00 | 40.1 / 78.5 | 49 |
| dwell 5 | 0.05 / 0.67 | 0.00 / 0.00 | 40.4 / 81.0 | 24 |
| end 300000 | 0.05 / 0.67 | 0.00 / 0.00 | 39.8 / 85.0 | 45 |
| end 75000 | 0.07 / 0.33 | 0.00 / 0.33 | 43.2 / 78.0 | 51 |
| ewma 5 | 18.76 / 35.67 | 10.33 / 18.00 | 39.8 / 76.5 | 29 |
| family flat | 0.19 / 2.00 | 0.00 / 0.00 | 40.1 / 76.0 | 52 |
| family ramp | 0.05 / 0.33 | 0.00 / 0.00 | 41.8 / 78.0 | 51 |
| k_ln 0.5 | 0.05 / 0.33 | 0.00 / 0.00 | 40.6 / 85.0 | 45 |
| k_ln 4 | 0.00 / 0.00 | 0.00 / 0.00 | 52.6 / 77.0 | 38 |
| lag 0 | 0.00 / 0.00 | 0.00 / 0.00 | 40.6 / 80.0 | 63 |
| lag 3 | 0.29 / 1.00 | 0.00 / 0.33 | 40.0 / 78.0 | 33 |
| levels 3 | 0.00 / 0.00 | 0.00 / 0.00 | 40.1 / 80.0 | 32 |
| levels 9 | 0.05 / 0.33 | 0.00 / 0.00 | 40.2 / 79.0 | 63 |
| path controlled | 0.21 / 1.67 | 0.00 / 0.00 | 46.9 / 91.0 | 42 |
| path desc100 | 0.07 / 0.67 | 0.00 / 0.00 | 65.4 / 92.0 | 37 |
| path desc20 | 0.40 / 4.67 | 0.00 / 0.00 | 36.2 / 82.0 | 48 |
| path desc200 | 0.24 / 1.00 | 0.33 / 0.00 | 70.8 / 106.5 | 35 |
| path desc50 | 0.81 / 9.33 | 0.00 / 0.33 | 55.0 / 87.0 | 44 |
| rate_control 1.5 | 0.12 / 0.67 | 0.00 / 0.00 | 39.3 / 80.5 | 47 |
| rate_control cap | 0.14 / 0.67 | 0.00 / 0.00 | 39.3 / 81.0 | 48 |
| step 1 | 0.64 / 2.00 | 0.00 / 1.00 | 40.1 / 78.0 | 61 |
| tau_0 0.08 | 0.05 / 0.33 | 0.00 / 0.00 | 42.4 / 76.0 | 51 |
| tau_0 0.12 | 0.02 / 0.33 | 0.00 / 0.00 | 44.5 / 76.0 | 48 |
| tau_m 0.5 | 0.10 / 0.67 | 0.00 / 0.00 | 40.1 / 80.0 | 48 |
| tau_m 1 | 0.05 / 0.33 | 0.00 / 0.00 | 40.2 / 79.0 | 49 |
| x 20 | 0.48 / 1.67 | 0.00 / 0.67 | 58.5 / 89.0 | 28 |
| x 50 | 0.00 / 0.00 | 0.00 / 0.00 | 26.1 / 29.0 | 57 |
