# 397c S2: the control authority of the tax schedule

Study: 397c S2, runs 49089673046 (part 0), 49103537959 (parts 1 to 4); cells in `cells.csv` (183 of 184 units written, two listed below). Settings are run 8's (288c): situations a and b, the unreactive council, N1, fund A2 s 6 cap off, horizon 300, every effect 0, x 10. Each cell pools three seeds (20261118 to 20261120) of 1,000 paths, 3,000 paths; a share near 15% has a standard error of about 0.65 points, so differences under about 1.5 points are not read. Nothing here chooses a schedule; the control map says what the schedule can move, not what it should be.

A **curve** is the logistic (tau_0, tau_m, k_ln, as run 8) or a curve by knots (flat; ramp from 0.04 at the threshold to 0.9 at 1,000 times it), at the threshold 75k, 150k (default) or 300k. **As built** is the curve as written; **matched** is the same curve scaled so that its wealth-tax equivalent M2 (% of wealth a year) is 1.0 or 1.5 (solved on 200 paths over 60 years; the cell's own M2 over 3,000 paths is within 1.6% of the target). A top effective rate above 1.0 (more than the whole gain) is run and labelled `redistribution` (the author, 2026-12-13); every other cell is `gains`. Failure is 382c's three axes: S4 the share of paths whose largest annual gap is 20% of GDP or more, P4 the share with 100 or more years in breach, R4 the share whose lowest runway from year 50 is under 5 years; `breach` is any year in breach. `x line` is the largest x of 5, 10, 20, 30, 40, 60 with at most 25% of 200 paths breaching (294c's 75% line; blank where not computed).

## Answer

**The control-authority table** (range over the cells of one axis, the other settings at the default; as built):

| axis (as built) | sit | M2 | relief y30 % GDP | six median | nine median | breach % | S4 % | P4 % | R4 % |
|---|---|---|---|---|---|---|---|---|---|
| tau_0 (0.04 to 0.12) | a | 1.48 to 1.96 | 0.96 to 1.04 | 96 to 102 | 222 to 230 | 5.3 to 14.6 | 2.3 to 5.5 | 2.3 to 8.4 | 5.4 to 14.6 |
| tau_0 (0.04 to 0.12) | b | 1.39 to 1.79 | 1.39 to 1.52 | 78 to 89 | 195 to 205 | 0.5 to 1.3 | 0.2 to 1.1 | 0.0 to 0.2 | 0.9 to 1.3 |
| tau_m (0.5 to 1.5) | a | 1.03 to 2.07 | 0.92 to 0.98 | 95 to 96 | 222 to 223 | 13.0 to 17.8 | 5.1 to 6.3 | 7.6 to 10.5 | 13.0 to 17.9 |
| tau_m (0.5 to 1.5) | b | 0.97 to 1.90 | 1.31 to 1.45 | 77 to 79 | 192 to 195 | 0.3 to 0.6 | 0.2 to 0.3 | 0.0 to 0.0 | 0.8 to 1.2 |
| k_ln (0.5 to 4) | a | 0.96 to 3.08 | 0.90 to 1.14 | 91 to 104 | 216 to 230 | 3.9 to 26.8 | 2.3 to 8.1 | 1.1 to 18.2 | 4.0 to 26.8 |
| k_ln (0.5 to 4) | b | 0.92 to 2.74 | 1.23 to 1.52 | 75 to 95 | 183 to 211 | 0.5 to 1.6 | 0.2 to 1.3 | 0.0 to 0.4 | 0.9 to 3.2 |
| threshold (75k to 300k) | a | 1.38 to 1.70 | 0.96 to 0.99 | 91 to 101 | 216 to 229 | 6.9 to 25.3 | 2.8 to 7.5 | 2.9 to 17.1 | 6.9 to 25.3 |
| threshold (75k to 300k) | b | 1.30 to 1.58 | 1.28 to 1.47 | 75 to 85 | 187 to 203 | 0.5 to 1.1 | 0.1 to 0.9 | 0.0 to 0.0 | 0.9 to 1.6 |
| family (flat 0.1 to 0.3, ramp) | a | 0.49 to 1.46 | 0.87 to 0.97 | 91 to 104 | 216 to 232 | 3.1 to 28.0 | 1.0 to 8.3 | 0.9 to 18.9 | 3.1 to 28.1 |
| family (flat 0.1 to 0.3, ramp) | b | 0.86 to 1.35 | 1.37 to 1.47 | 80 to 87 | 196 to 204 | 0.8 to 1.6 | 0.5 to 1.4 | 0.0 to 0.3 | 1.0 to 1.7 |

Plain reading, from the tables below. The values in the answer paragraph are read from them; none is a recommendation.

1. **In situation (a) the threshold and the take decide failure; in (b) nothing does.** In (b) every as-built cell has a breach share under 2% and every matched cell at most 1.6%; the schedule moves the replacement time (six 74 to 103, nine 183 to 217 years) but not failure. In (a) the breach share runs from 1.0% to 28% as built.
2. **At the same M2, the shape still moves failure in (a).** Matched at M2 1.0 the breach share is 8.2% (flat 0.21) to 34.8% (threshold 300k) with the default at 23.2%; at 1.5 it is 2.5% (flat) to 23.7% (300k) with the default at 14.1%. A flatter curve and a lower threshold put the same take on more, smaller payers (the share of households paying at year 30 is 67% at 75k, 54% at 150k, 35% at 300k) and fail less; a steeper or higher-threshold curve fails more at the same take. At one M2 the failure share spans 27 points (M2 1.0) and 21 points (M2 1.5) across the curves in (a), while the six median spans 89 to 100 and 91 to 105 years.
3. **The take itself:** as built, M2 runs from 0.49 to 3.64 and the breach share falls as M2 rises (e.g. 28.0% at flat 0.1, 3.1% at flat 0.3, (a)), but the relief at year 30 moves only 0.87 to 1.21% of GDP in (a). The six median rises with the take: 91 years at M2 0.5 to 1.0, 112 at 2.7 (a).
4. **Rates above 1.0 (redistribution)** change little at the same take: at M2 1.0 (a) tau_m 1.2 and 1.5 breach in 26.6% and 29.4% against 24.4% at tau_m 1.0; in (b) they are inside the noise. As built, tau_m 1.2 and 1.5 give M2 1.79 and 2.07 against 1.58 at tau_m 1.0 and a breach share of 13.4% and 13.0% against 14.1%. Where the rate passes 1.0 the effect is small beside the threshold and k_ln.
5. **The pace line** (294c): with the schedule as built the line sits at x 10 for most cells in (a) and at 10 to 20 in (b); the cells that fail more (threshold 300k, k_ln 0.5) drop to 5. At 3,000 paths a cell the grid above shows the x 10 figures; the line is read on 200 paths and is coarse (steps of 5 to 20).

## As built, one axis at a time (x 10, three seeds)

### Situation (a)

| sit | curve | top rate | regime | M2 | pay y30 % | relief y30 | six | nine | breach % | S4 % | P4 % | R4 % | x line | line breach % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | default | 0.90 | gains | 1.48 | 54 | 0.96 | 96 | 222 | 14.6 | 5.5 | 8.4 | 14.6 | 10 | 14.0 |
| a | tau0_0.06 | 0.90 | gains | 1.61 | 54 | 0.98 | 98 | 225 | 9.8 | 3.7 | 5.8 | 9.9 | 10 | 6.5 |
| a | tau0_0.08 | 0.90 | gains | 1.74 | 53 | 1.00 | 100 | 227 | 7.7 | 3.2 | 3.9 | 7.7 | 10 | 5.5 |
| a | tau0_0.12 | 0.90 | gains | 1.96 | 52 | 1.04 | 102 | 230 | 5.3 | 2.3 | 2.3 | 5.4 | 10 | 4.5 |
| a | taum_0.5 | 0.50 | gains | 1.03 | 54 | 0.92 | 95 | 222 | 17.8 | 6.3 | 10.5 | 17.9 | 10 | 16.5 |
| a | taum_0.7 | 0.70 | gains | 1.27 | 54 | 0.94 | 95 | 222 | 15.6 | 5.9 | 9.0 | 15.7 | 10 | 14.0 |
| a | taum_1 | 1.00 | gains | 1.58 | 54 | 0.97 | 96 | 222 | 14.1 | 5.5 | 8.0 | 14.4 | 10 | 13.5 |
| a | taum_1.2 | 1.20 | redis | 1.79 | 54 | 0.97 | 96 | 223 | 13.4 | 5.4 | 7.9 | 13.5 | 10 | 12.5 |
| a | taum_1.5 | 1.50 | redis | 2.07 | 54 | 0.98 | 96 | 223 | 13.0 | 5.1 | 7.6 | 13.0 | 10 | 12.5 |
| a | k_0.5 | 0.90 | gains | 0.96 | 54 | 0.90 | 91 | 216 | 26.8 | 8.1 | 18.2 | 26.8 | 5 | 1.0 |
| a | k_2 | 0.90 | gains | 2.23 | 53 | 1.04 | 101 | 228 | 6.9 | 3.1 | 3.4 | 7.0 | 10 | 6.0 |
| a | k_4 | 0.90 | gains | 3.08 | 52 | 1.14 | 104 | 230 | 3.9 | 2.3 | 1.1 | 4.0 | 10 | 4.0 |
| a | end_75k | 0.90 | gains | 1.70 | 67 | 0.99 | 101 | 229 | 6.9 | 2.8 | 2.9 | 6.9 | 10 | 4.0 |
| a | end_300k | 0.90 | gains | 1.38 | 35 | 0.97 | 91 | 216 | 25.3 | 7.5 | 17.1 | 25.3 | 5 | 1.5 |
| a | flat_0.1 | 0.10 | gains | 0.49 | 54 | 0.87 | 91 | 216 | 28.0 | 8.3 | 18.9 | 28.1 | - | - |
| a | flat_0.2 | 0.20 | gains | 0.98 | 51 | 0.92 | 99 | 228 | 9.0 | 3.1 | 4.4 | 9.1 | 10 | 6.5 |
| a | flat_0.3 | 0.30 | gains | 1.46 | 49 | 0.95 | 104 | 232 | 3.1 | 1.0 | 0.9 | 3.1 | - | - |
| a | ramp | 0.90 | gains | 1.45 | 54 | 0.97 | 98 | 225 | 10.1 | 3.8 | 5.7 | 10.2 | 10 | 7.0 |

### Situation (b)

| sit | curve | top rate | regime | M2 | pay y30 % | relief y30 | six | nine | breach % | S4 % | P4 % | R4 % | x line | line breach % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| b | default | 0.90 | gains | 1.39 | 62 | 1.39 | 78 | 195 | 0.5 | 0.2 | 0.0 | 0.9 | 10 | 0.5 |
| b | tau0_0.06 | 0.90 | gains | 1.50 | 62 | 1.45 | 81 | 199 | 0.9 | 0.6 | 0.0 | 1.2 | 10 | 1.5 |
| b | tau0_0.08 | 0.90 | gains | 1.60 | 62 | 1.48 | 84 | 202 | 1.3 | 1.1 | 0.0 | 1.3 | 10 | 1.5 |
| b | tau0_0.12 | 0.90 | gains | 1.79 | 62 | 1.52 | 89 | 205 | 1.3 | 1.0 | 0.2 | 1.3 | 20 | 18.0 |
| b | taum_0.5 | 0.50 | gains | 0.97 | 62 | 1.31 | 77 | 192 | 0.3 | 0.2 | 0.0 | 0.8 | 10 | 0.0 |
| b | taum_0.7 | 0.70 | gains | 1.20 | 62 | 1.36 | 78 | 194 | 0.5 | 0.2 | 0.0 | 0.8 | 10 | 0.5 |
| b | taum_1 | 1.00 | gains | 1.48 | 62 | 1.40 | 78 | 195 | 0.5 | 0.2 | 0.0 | 0.9 | 10 | 0.5 |
| b | taum_1.2 | 1.20 | redis | 1.66 | 62 | 1.42 | 79 | 195 | 0.5 | 0.3 | 0.0 | 1.0 | 10 | 0.5 |
| b | taum_1.5 | 1.50 | redis | 1.90 | 62 | 1.45 | 79 | 195 | 0.6 | 0.3 | 0.0 | 1.2 | 10 | 0.5 |
| b | k_0.5 | 0.90 | gains | 0.92 | 62 | 1.23 | 75 | 183 | 1.2 | 0.2 | 0.0 | 3.2 | 10 | 0.5 |
| b | k_2 | 0.90 | gains | 2.03 | 62 | 1.52 | 88 | 205 | 1.6 | 1.3 | 0.1 | 1.6 | 20 | 21.5 |
| b | k_4 | 0.90 | gains | 2.74 | 62 | 1.50 | 95 | 211 | 1.6 | 1.2 | 0.4 | 1.7 | 20 | 15.5 |
| b | end_75k | 0.90 | gains | 1.58 | 72 | 1.47 | 85 | 203 | 1.1 | 0.9 | 0.0 | 1.1 | 10 | 1.5 |
| b | end_300k | 0.90 | gains | 1.30 | 47 | 1.28 | 75 | 187 | 0.5 | 0.1 | 0.0 | 1.6 | 10 | 0.0 |
| b | flat_0.2 | 0.20 | gains | 0.86 | 62 | 1.37 | 80 | 196 | 1.0 | 0.7 | 0.0 | 1.1 | 10 | 0.5 |
| b | flat_0.3 | 0.30 | gains | 1.29 | 60 | 1.47 | 87 | 204 | 1.6 | 1.4 | 0.3 | 1.7 | - | - |
| b | ramp | 0.90 | gains | 1.35 | 62 | 1.44 | 81 | 200 | 0.8 | 0.5 | 0.0 | 1.0 | 10 | 1.5 |

## The cross (an orthogonal array of 16 runs, as built)

| sit | curve | top rate | regime | M2 | pay y30 % | relief y30 | six | nine | breach % | S4 % | P4 % | R4 % | x line | line breach % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | cross_00_t0_0.04_tm_0.5_k_0.5_e_75k | 0.50 | gains | 0.74 | 67 | 0.90 | 94 | 221 | 20.2 | 6.6 | 13.2 | 20.3 | - | - |
| a | cross_05_t0_0.06_tm_0.7_k_0.5_e_150k | 0.70 | gains | 0.92 | 54 | 0.92 | 93 | 220 | 19.7 | 6.9 | 12.5 | 19.7 | - | - |
| a | cross_09_t0_0.08_tm_0.7_k_4_e_300k | 0.70 | gains | 2.18 | 33 | 1.11 | 95 | 221 | 8.4 | 2.9 | 3.6 | 8.4 | - | - |
| a | cross_13_t0_0.12_tm_0.7_k_2_e_75k | 0.70 | gains | 2.68 | 65 | 1.09 | 112 | 238 | 1.0 | 0.4 | 0.2 | 1.1 | - | - |
| a | cross_02_t0_0.04_tm_0.9_k_2_e_300k | 0.90 | gains | 2.13 | 34 | 1.05 | 93 | 218 | 17.2 | 6.5 | 9.8 | 17.3 | - | - |
| a | cross_06_t0_0.06_tm_0.9_k_4_e_75k | 0.90 | gains | 3.64 | 64 | 1.21 | 111 | 238 | 1.1 | 0.7 | 0.2 | 1.2 | - | - |
| a | cross_10_t0_0.08_tm_0.9_k_0.5_e_150k | 0.90 | gains | 1.14 | 54 | 0.94 | 96 | 223 | 13.5 | 5.2 | 7.7 | 13.5 | - | - |
| a | cross_15_t0_0.12_tm_1_k_0.5_e_300k | 1.00 | gains | 1.32 | 33 | 1.01 | 94 | 219 | 16.9 | 6.4 | 9.1 | 16.9 | - | - |
| a | cross_03_t0_0.04_tm_1_k_4_e_150k | 1.00 | gains | 3.37 | 51 | 1.16 | 103 | 229 | 5.6 | 3.4 | 3.0 | 5.6 | - | - |
| a | cross_07_t0_0.06_tm_1_k_2_e_150k | 1.00 | gains | 2.56 | 53 | 1.08 | 102 | 229 | 6.3 | 3.6 | 3.4 | 6.4 | - | - |
| a | cross_11_t0_0.08_tm_1_k_1_e_75k | 1.00 | gains | 2.19 | 67 | 1.05 | 106 | 234 | 3.5 | 1.9 | 1.3 | 3.6 | - | - |
| a | cross_04_t0_0.06_tm_0.5_k_1_e_300k | 0.50 | gains | 1.02 | 34 | 0.95 | 92 | 217 | 22.9 | 6.9 | 14.5 | 22.9 | - | - |
| a | cross_08_t0_0.08_tm_0.5_k_2_e_150k | 0.50 | gains | 1.69 | 53 | 0.99 | 102 | 229 | 5.6 | 1.7 | 2.8 | 5.6 | - | - |
| a | cross_12_t0_0.12_tm_0.5_k_4_e_150k | 0.50 | gains | 2.13 | 50 | 1.05 | 104 | 231 | 2.4 | 0.8 | 0.7 | 2.4 | - | - |
| b | cross_00_t0_0.04_tm_0.5_k_0.5_e_75k | 0.50 | gains | 0.71 | 72 | 1.24 | 76 | 186 | 0.9 | 0.1 | 0.0 | 1.7 | - | - |
| b | cross_05_t0_0.06_tm_0.7_k_0.5_e_150k | 0.70 | gains | 0.87 | 62 | 1.28 | 76 | 187 | 0.5 | 0.2 | 0.0 | 1.3 | - | - |
| b | cross_09_t0_0.08_tm_0.7_k_4_e_300k | 0.70 | gains | 1.96 | 46 | 1.53 | 85 | 203 | 1.9 | 1.6 | 0.1 | 1.9 | - | - |
| b | cross_13_t0_0.12_tm_0.7_k_2_e_75k | 0.70 | gains | 2.40 | 71 | 1.41 | 103 | 217 | 1.0 | 0.8 | 0.2 | 1.0 | - | - |
| b | cross_02_t0_0.04_tm_0.9_k_2_e_300k | 0.90 | gains | 1.90 | 47 | 1.44 | 78 | 197 | 0.5 | 0.4 | 0.0 | 0.9 | - | - |
| b | cross_06_t0_0.06_tm_0.9_k_4_e_75k | 0.90 | gains | 3.22 | 71 | 1.52 | 102 | 216 | 1.2 | 0.8 | 0.4 | 1.3 | - | - |
| b | cross_10_t0_0.08_tm_0.9_k_0.5_e_150k | 0.90 | gains | 1.08 | 62 | 1.37 | 78 | 192 | 0.4 | 0.2 | 0.0 | 0.9 | - | - |
| b | cross_15_t0_0.12_tm_1_k_0.5_e_300k | 1.00 | gains | 1.22 | 47 | 1.38 | 77 | 192 | 0.5 | 0.3 | 0.0 | 0.8 | - | - |
| b | cross_03_t0_0.04_tm_1_k_4_e_150k | 1.00 | gains | 2.99 | 62 | 1.52 | 96 | 211 | 1.7 | 1.2 | 0.4 | 1.7 | - | - |
| b | cross_07_t0_0.06_tm_1_k_2_e_150k | 1.00 | gains | 2.31 | 62 | 1.52 | 91 | 208 | 1.5 | 1.2 | 0.2 | 1.5 | - | - |
| b | cross_11_t0_0.08_tm_1_k_1_e_75k | 1.00 | gains | 2.00 | 72 | 1.45 | 94 | 210 | 1.2 | 0.9 | 0.2 | 1.2 | - | - |
| b | cross_04_t0_0.06_tm_0.5_k_1_e_300k | 0.50 | gains | 0.96 | 47 | 1.27 | 76 | 189 | 0.3 | 0.1 | 0.0 | 1.2 | - | - |
| b | cross_08_t0_0.08_tm_0.5_k_2_e_150k | 0.50 | gains | 1.53 | 62 | 1.48 | 89 | 207 | 1.3 | 1.1 | 0.1 | 1.4 | - | - |
| b | cross_12_t0_0.12_tm_0.5_k_4_e_150k | 0.50 | gains | 1.89 | 62 | 1.50 | 95 | 210 | 1.6 | 1.2 | 0.3 | 1.6 | - | - |

## Matched to M2 1 (the same curve scaled)

| sit | curve | top rate | regime | M2 | pay y30 % | relief y30 | six | nine | breach % | S4 % | P4 % | R4 % | x line | line breach % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | flat_0.2 | 0.21 | gains | 1.02 | 51 | 0.92 | 100 | 228 | 8.2 | 2.5 | 4.1 | 8.3 | 10 | 6.0 |
| a | tau0_0.12 | 0.42 | gains | 1.01 | 54 | 0.92 | 96 | 223 | 14.7 | 5.8 | 8.3 | 14.8 | 10 | 14.5 |
| a | end_75k | 0.48 | gains | 1.01 | 67 | 0.92 | 96 | 223 | 15.1 | 5.4 | 9.1 | 15.3 | 10 | 14.0 |
| a | k_4 | 0.25 | gains | 1.01 | 54 | 0.91 | 97 | 223 | 15.6 | 5.6 | 8.9 | 15.7 | 10 | 14.0 |
| a | tau0_0.08 | 0.47 | gains | 1.01 | 54 | 0.92 | 95 | 222 | 17.5 | 6.5 | 10.4 | 17.6 | 10 | 16.0 |
| a | ramp | 0.59 | gains | 1.01 | 54 | 0.92 | 95 | 222 | 17.6 | 6.7 | 10.5 | 17.7 | 10 | 16.5 |
| a | taum_0.5 | 0.49 | gains | 1.01 | 54 | 0.92 | 94 | 221 | 18.3 | 6.7 | 10.9 | 18.4 | 10 | 16.5 |
| a | k_2 | 0.35 | gains | 1.01 | 54 | 0.91 | 95 | 221 | 18.8 | 5.9 | 11.5 | 18.9 | 10 | 17.0 |
| a | tau0_0.06 | 0.51 | gains | 1.01 | 54 | 0.91 | 94 | 220 | 19.9 | 6.9 | 12.4 | 19.9 | 10 | 18.5 |
| a | taum_0.7 | 0.53 | gains | 1.01 | 54 | 0.91 | 93 | 220 | 21.1 | 6.6 | 13.7 | 21.1 | 10 | 20.5 |
| a | default | 0.56 | gains | 1.01 | 54 | 0.90 | 93 | 218 | 23.2 | 6.9 | 15.4 | 23.3 | 10 | 23.0 |
| a | taum_1 | 0.57 | gains | 1.01 | 54 | 0.90 | 92 | 218 | 24.4 | 7.2 | 16.2 | 24.5 | 10 | 24.0 |
| a | k_0.5 | 0.96 | gains | 1.01 | 54 | 0.91 | 91 | 217 | 25.2 | 7.4 | 17.0 | 25.3 | 5 | 1.0 |
| a | taum_1.2 | 0.59 | gains | 1.01 | 55 | 0.90 | 91 | 217 | 26.6 | 8.0 | 17.7 | 26.6 | 5 | 1.0 |
| a | taum_1.5 | 0.61 | gains | 1.01 | 55 | 0.89 | 91 | 215 | 29.4 | 8.2 | 20.1 | 29.5 | 5 | 2.0 |
| a | end_300k | 0.60 | gains | 1.01 | 35 | 0.93 | 89 | 213 | 34.8 | 9.0 | 23.9 | 35.0 | 5 | 3.0 |
| b | tau0_0.06 | 0.54 | gains | 1.01 | 62 | 1.31 | 77 | 192 | 0.4 | 0.1 | 0.0 | 0.9 | 10 | 0.0 |
| b | taum_0.7 | 0.56 | gains | 1.01 | 62 | 1.29 | 77 | 190 | 0.4 | 0.1 | 0.0 | 0.9 | 10 | 0.0 |
| b | end_75k | 0.52 | gains | 1.01 | 72 | 1.33 | 78 | 194 | 0.4 | 0.2 | 0.0 | 0.7 | 10 | 0.5 |
| b | ramp | 0.63 | gains | 1.01 | 62 | 1.34 | 78 | 193 | 0.4 | 0.2 | 0.0 | 0.7 | 10 | 0.5 |
| b | tau0_0.08 | 0.51 | gains | 1.01 | 62 | 1.34 | 78 | 193 | 0.4 | 0.2 | 0.0 | 0.8 | 10 | 0.5 |
| b | taum_0.5 | 0.52 | gains | 1.01 | 62 | 1.33 | 78 | 193 | 0.4 | 0.2 | 0.0 | 0.8 | 10 | 0.5 |
| b | k_2 | 0.38 | gains | 1.01 | 62 | 1.32 | 78 | 197 | 0.5 | 0.4 | 0.0 | 0.8 | 10 | 0.5 |
| b | taum_1 | 0.60 | gains | 1.00 | 62 | 1.26 | 75 | 188 | 0.6 | 0.0 | 0.0 | 1.4 | 10 | 0.0 |
| b | tau0_0.12 | 0.45 | gains | 1.01 | 62 | 1.36 | 79 | 196 | 0.6 | 0.3 | 0.0 | 0.9 | 10 | 0.5 |
| b | taum_1.2 | 0.62 | gains | 1.00 | 62 | 1.25 | 75 | 186 | 0.7 | 0.0 | 0.0 | 1.8 | 10 | 0.5 |
| b | k_4 | 0.28 | gains | 1.01 | 62 | 1.36 | 81 | 202 | 1.0 | 0.8 | 0.0 | 1.0 | 10 | 0.5 |
| b | k_0.5 | 1.01 | redis | 1.00 | 62 | 1.26 | 75 | 184 | 1.0 | 0.1 | 0.0 | 2.2 | 10 | 0.5 |
| b | taum_1.5 | 0.64 | gains | 1.00 | 62 | 1.22 | 75 | 185 | 1.1 | 0.0 | 0.0 | 2.4 | 10 | 0.5 |
| b | end_300k | 0.63 | gains | 1.00 | 47 | 1.20 | 74 | 183 | 1.1 | 0.0 | 0.0 | 3.1 | 10 | 0.5 |
| b | flat_0.2 | 0.23 | gains | 1.01 | 61 | 1.41 | 82 | 200 | 1.3 | 1.1 | 0.0 | 1.3 | 10 | 1.0 |

## Matched to M2 1.5 (the same curve scaled)

| sit | curve | top rate | regime | M2 | pay y30 % | relief y30 | six | nine | breach % | S4 % | P4 % | R4 % | x line | line breach % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | flat_0.2 | 0.31 | gains | 1.52 | 48 | 0.95 | 105 | 232 | 2.5 | 0.8 | 0.8 | 2.6 | 10 | 2.5 |
| a | tau0_0.12 | 0.66 | gains | 1.51 | 53 | 0.98 | 100 | 227 | 7.7 | 3.1 | 3.9 | 7.7 | 10 | 5.0 |
| a | end_75k | 0.78 | gains | 1.51 | 67 | 0.97 | 100 | 228 | 8.8 | 3.5 | 4.4 | 8.8 | 10 | 6.5 |
| a | k_4 | 0.38 | gains | 1.51 | 54 | 0.96 | 100 | 227 | 8.9 | 3.4 | 4.6 | 8.9 | 10 | 7.0 |
| a | tau0_0.08 | 0.76 | gains | 1.51 | 53 | 0.98 | 99 | 226 | 9.4 | 3.7 | 5.1 | 9.5 | 10 | 6.0 |
| a | ramp | 0.94 | gains | 1.51 | 54 | 0.98 | 99 | 225 | 9.7 | 3.9 | 5.1 | 9.7 | 10 | 6.5 |
| a | taum_0.5 | 0.78 | gains | 1.51 | 54 | 0.97 | 98 | 225 | 10.0 | 3.8 | 5.7 | 10.0 | 10 | 6.5 |
| a | tau0_0.06 | 0.83 | gains | 1.51 | 54 | 0.97 | 98 | 225 | 10.6 | 4.0 | 6.3 | 10.8 | 10 | 7.5 |
| a | k_2 | 0.56 | gains | 1.51 | 54 | 0.96 | 98 | 224 | 11.6 | 4.3 | 6.5 | 11.6 | 10 | 11.5 |
| a | taum_0.7 | 0.86 | gains | 1.51 | 54 | 0.96 | 97 | 224 | 11.8 | 4.6 | 7.0 | 11.9 | 10 | 11.0 |
| a | default | 0.92 | gains | 1.51 | 54 | 0.96 | 96 | 222 | 14.1 | 5.6 | 8.1 | 14.1 | 10 | 13.5 |
| a | k_0.5 | 1.55 | redis | 1.50 | 54 | 0.95 | 95 | 223 | 14.9 | 5.7 | 8.5 | 15.0 | 10 | 14.5 |
| a | taum_1 | 0.95 | gains | 1.51 | 54 | 0.96 | 95 | 222 | 15.3 | 6.3 | 8.6 | 15.3 | 10 | 14.0 |
| a | taum_1.2 | 0.98 | gains | 1.51 | 54 | 0.95 | 95 | 221 | 17.0 | 6.3 | 10.0 | 17.1 | 10 | 16.0 |
| a | taum_1.5 | 1.01 | redis | 1.51 | 54 | 0.94 | 94 | 220 | 19.4 | 6.6 | 12.1 | 19.5 | 10 | 19.5 |
| a | end_300k | 0.99 | gains | 1.51 | 35 | 0.99 | 91 | 216 | 23.7 | 7.5 | 15.6 | 23.7 | 10 | 23.0 |
| b | k_0.5 | 1.75 | redis | 1.51 | 62 | 1.40 | 78 | 193 | 0.4 | 0.2 | 0.0 | 0.8 | 10 | 0.5 |
| b | taum_1.2 | 1.05 | redis | 1.50 | 62 | 1.39 | 78 | 193 | 0.4 | 0.2 | 0.0 | 0.9 | 10 | 0.5 |
| b | taum_1.5 | 1.09 | redis | 1.50 | 62 | 1.37 | 77 | 191 | 0.4 | 0.2 | 0.0 | 1.0 | 10 | 0.0 |
| b | end_300k | 1.08 | redis | 1.50 | 47 | 1.33 | 75 | 188 | 0.5 | 0.2 | 0.0 | 1.3 | 10 | 0.0 |
| b | taum_1 | 1.02 | redis | 1.50 | 62 | 1.40 | 79 | 195 | 0.5 | 0.3 | 0.0 | 1.0 | 10 | 0.5 |
| b | default | 1.00 | gains | 1.50 | 62 | 1.41 | 79 | 196 | 0.6 | 0.3 | 0.0 | 1.0 | 10 | 0.5 |
| b | taum_0.7 | 0.94 | gains | 1.51 | 62 | 1.44 | 80 | 198 | 0.8 | 0.5 | 0.0 | 1.1 | 10 | 0.5 |
| b | tau0_0.06 | 0.91 | gains | 1.51 | 62 | 1.45 | 81 | 199 | 0.9 | 0.6 | 0.0 | 1.1 | 10 | 1.5 |
| b | end_75k | 0.85 | gains | 1.51 | 72 | 1.46 | 84 | 202 | 1.1 | 0.9 | 0.0 | 1.2 | 10 | 1.5 |
| b | taum_0.5 | 0.86 | gains | 1.51 | 62 | 1.47 | 83 | 201 | 1.1 | 0.9 | 0.0 | 1.3 | 10 | 1.5 |
| b | ramp | 1.03 | redis | 1.51 | 62 | 1.46 | 83 | 202 | 1.2 | 1.0 | 0.0 | 1.3 | 10 | 1.5 |
| b | k_2 | 0.62 | gains | 1.51 | 62 | 1.45 | 84 | 202 | 1.2 | 1.1 | 0.0 | 1.4 | 10 | 1.5 |
| b | tau0_0.08 | 0.83 | gains | 1.51 | 62 | 1.47 | 83 | 201 | 1.3 | 1.0 | 0.0 | 1.3 | 10 | 1.5 |
| b | k_4 | 0.43 | gains | 1.51 | 62 | 1.45 | 89 | 207 | 1.3 | 1.1 | 0.1 | 1.3 | 20 | 23.5 |
| b | tau0_0.12 | 0.73 | gains | 1.51 | 62 | 1.47 | 85 | 203 | 1.4 | 1.1 | 0.0 | 1.4 | 20 | 25.0 |
| b | flat_0.2 | 0.35 | gains | 1.51 | 59 | 1.50 | 90 | 206 | 1.6 | 1.3 | 0.4 | 1.7 | 20 | 18.5 |

## Units not in the tables

- `matched|b|default|M2 1`: the secant on 200 paths did not reach the target in 8 steps (M2 0.9978 at the last step, 9 evaluations); the cell is written as `not_converged` and has no run.
- `asbuilt|b|flat_0.1`: the model's own closure check raised ('the account does not close', a relative tolerance of 1e-9; the gap was 1.3e-9 on a large balance) on a path of the 3,000. It is a numerical edge of the household account on a flat 0.1 rate, not a result; logged in `project/brief-suggestions.md`. The matched flat cell (0.2) and flat 0.2 and 0.3 as built ran.
- Part 0's one failed unit (matched b k_0.5 M2 1.0, a trial scale above 1) was redone in part 3 after the rule on rates above 1 changed; the cap check of the first plan no longer exists, so no cell is listed as a cap failure.
- The cross cells and the pace line cover the cells named in the plan; the line is blank elsewhere. `odd_rate_calls` is 0 in every cell (the multiplier was applied to every rate call).

## Limits

One schedule family (logistic and two knot curves), the unreactive council, N1, x 10 for the cells (the line is on 200 paths and a grid of x). M2 is the model's wealth-tax equivalent on the short window. The matched cells are scaled curves: a shape effect at one M2 is the comparison, and the take that a curve can reach under a top rate of 1.0 is not claimed beyond the cells run. No threshold, rate or curve is chosen.
