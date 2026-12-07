# 306c tables

Commit c3788f70, seeds [20261118, 20261125, 20261201], 200 paths each (pooled: 600 per cell), horizon 300 years, 198 runs (0 errors). x_used {'a': 23.7, 'b': 49.4}.
Neutral check (base cell, 100 years, first 1,000 paths against 268c's stored counts): {"a": {"political": 236, "fund": 2, "stored": [236, 2], "same": true}, "b": {"political": 193, "fund": 0, "stored": [193, 0], "same": true}}

Years are from the start year (the fill year is year 1 of the schedule) unless "calendar". never = not complete within the horizon. P90 includes the never paths.

## 1. The base cell and its finished-by shares (calendar year; six / nine)

| sit | by 25 | by 30 | by 40 | by 50 | by 100 | by 200 | by 300 | never in 300 |
|---|---|---|---|---|---|---|---|---|
| a | 0.0% / 0.0% | 0.0% / 0.0% | 30.8% / 0.0% | 72.0% / 0.0% | 100.0% / 53.0% | 100.0% / 72.8% | 100.0% / 80.5% | 0.0% / 19.5% |
| b | 2.7% / 0.0% | 97.5% / 0.0% | 100.0% / 0.0% | 100.0% / 76.2% | 100.0% / 97.2% | 100.0% / 100.0% | 100.0% / 100.0% | 0.0% / 0.0% |

## 2. Cause split of the paths that never finish, and the time of those that do, by history

Never-finishing paths by cause: A the relief never reaches the revenue to replace; B the fund is drawn down (political failure or unpaid refund or cost); C the pace rule is paused or the council holds (256c) in half the years or more (pause years plus hold years, so an upper bound); D other (still climbing). Finishing paths: clean (no failure, paused under 10% of the years), failure (a political or fund failure on the path), paused (paused 10% or more).

| sit | cell | target | paths | never | A | B | C | D | finish clean: n, median / P90 | finish with failure: n, median / P90 | finish paused: n, median / P90 |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|
| a | base  | six | 600 | 0 | 0 | 0 | 0 | 0 | 84, 34 / 42 | 302, 42 / 56 | 214, 40 / 53 |
| a | base  | nine | 600 | 117 | 115 | 2 | 0 | 0 | 84, 81 / 89 | 185, 99 / 266 | 214, 88 / 104 |
| a | x 10 | six | 600 | 0 | 0 | 0 | 0 | 0 | 114, 69 / 80 | 39, 87 / 100 | 447, 78 / 96 |
| a | x 10 | nine | 600 | 26 | 25 | 1 | 0 | 0 | 114, 178 / 187 | 13, 215 / 271 | 447, 197 / 218 |
| a | levy 0 | six | 600 | 2 | 2 | 0 | 0 | 0 | 45, 34 / 41 | 481, 41 / 58 | 72, 36 / 48 |
| a | levy 0 | nine | 600 | 217 | 215 | 2 | 0 | 0 | 45, 81 / 88 | 266, 157 / 277 | 72, 85 / 98 |
| b | base  | six | 600 | 0 | 0 | 0 | 0 | 0 | 297, 21 / 23 | 154, 21 / 23 | 149, 21 / 22 |
| b | base  | nine | 600 | 0 | 0 | 0 | 0 | 0 | 297, 42 / 48 | 154, 43 / 96 | 149, 43 / 54 |
| b | x 10 | six | 600 | 0 | 0 | 0 | 0 | 0 | 404, 65 / 71 | 0,  | 196, 65 / 75 |
| b | x 10 | nine | 600 | 0 | 0 | 0 | 0 | 0 | 404, 173 / 184 | 0,  | 196, 185 / 198 |
| b | levy 0 | six | 600 | 0 | 0 | 0 | 0 | 0 | 199, 21 / 23 | 310, 21 / 23 | 91, 21 / 23 |
| b | levy 0 | nine | 600 | 0 | 0 | 0 | 0 | 0 | 199, 42 / 60 | 310, 53 / 104 | 91, 43 / 76 |

## 3. The completion condition against the draws (base cell and every cell, pooled by situation)

Condition tested: a target (six or nine) can be replaced only if the relief R = M1a + M1b + M1c, as a decade mean, reaches the revenue to replace (the target taxes as a share of GDP). Paths with the best decade mean under the target that nevertheless finish would break it.

| sit | target | paths with best decade R at or over the target | of them finish | paths with it under the target | of them finish | mean payer wealth over GDP growth, % a year: finish / never | GDP growth, % a year |
|---|---|---:|---:|---:|---:|---|---|
| a | six | 19797 | 19796 | 3 | 0 | 1.56 / 0.19 | 1.57 |
| a | nine | 15852 | 15819 | 3948 | 396 | 1.69 / 0.97 | 1.57 |
| b | six | 19800 | 19800 | 0 | 0 | 2.36 /  | 1.57 |
| b | nine | 19786 | 19786 | 14 | 7 | 2.36 / 1.13 | 1.57 |

## 3b. The pace floor: six taxes one at a time at x percent of a tax a year need 6 x ceil(100 / x) years from the start (ascending order, no pause, no hold)

| sit | cell | x | floor (years) | six finished | share finishing at the floor | median excess over the floor | median excess, clean paths only |
|---|---|---:|---:|---:|---:|---:|---:|
| a | base  | 23.7 | 30 | 100.0% | 0.0% | 10 |  |
| a | x 10 | 10 | 60 | 100.0% | 0.0% | 16 | 4 |
| a | x 20 | 20 | 30 | 100.0% | 0.0% | 11 |  |
| a | x 40 | 40 | 18 | 100.0% | 0.0% | 5 |  |
| a | x 80 | 80 | 12 | 100.0% | 0.0% | 5 |  |
| a | levy 0 | 23.7 | 30 | 99.7% | 0.0% | 10 |  |
| a | levy 3 | 23.7 | 30 | 100.0% | 0.0% | 10 |  |
| b | base  | 49.4 | 18 | 100.0% | 0.0% | 3 | 4 |
| b | x 10 | 10 | 60 | 100.0% | 0.0% | 5 | 4 |
| b | x 20 | 20 | 30 | 100.0% | 0.0% | 4 | 4 |
| b | x 40 | 40 | 18 | 100.0% | 0.0% | 3 | 4 |
| b | x 80 | 80 | 12 | 100.0% | 0.0% | 4 | 4 |
| b | levy 0 | 49.4 | 18 | 100.0% | 0.0% | 3 | 3 |
| b | levy 3 | 49.4 | 18 | 100.0% | 0.0% | 3 | 3 |

## 4. The levers, one at a time (six and nine replaced; both situations; 300 years)

| sit | lever | setting | six: median / P90 / never | nine: median / P90 / never | political failure | fund failure | six within 25 y | six by calendar year 25 |
|---|---|---|---|---|---:|---:|---:|---:|
| a | base | base | 40 / 54 / 0.0% | 93 / never / 19.5% | 50.3% | 8.8% | 0.0% | 0.0% |
| a | x | 10 | 76 / 95 / 0.0% | 194 / 222 / 4.3% | 6.5% | 0.7% | 0.0% | 0.0% |
| a | x | 20 | 41 / 55 / 0.0% | 103 / never / 19.2% | 44.7% | 6.8% | 0.0% | 0.0% |
| a | x | 40 | 23 / 37 / 0.0% | 134 / never / 29.2% | 81.8% | 19.5% | 60.3% | 1.7% |
| a | x | 80 | 17 / 30 / 0.0% | 188 / never / 27.8% | 93.5% | 24.7% | 82.7% | 66.7% |
| a | levy | 0 | 40 / 56 / 0.3% | 229 / never / 36.2% | 76.5% | 80.3% | 0.0% | 0.0% |
| a | levy | 1 | 40 / 55 / 0.0% | 118 / never / 29.7% | 67.7% | 72.7% | 0.0% | 0.0% |
| a | levy | 2 | 40 / 55 / 0.0% | 97 / never / 24.2% | 58.7% | 65.8% | 0.0% | 0.0% |
| a | levy | 3 | 40 / 55 / 0.0% | 94 / never / 18.8% | 49.5% | 59.3% | 0.0% | 0.0% |
| a | ceil | 1.0 | 50 / 65 / 0.0% | 100 / 119 / 4.7% | 15.7% | 0.5% | 0.0% | 0.0% |
| a | ceil | 1.25 | 51 / 64 / 0.0% | 101 / 118 / 3.7% | 13.0% | 0.5% | 0.0% | 0.0% |
| a | ceil | 1.5 | 51 / 63 / 0.0% | 101 / 118 / 3.3% | 12.0% | 0.8% | 0.0% | 0.0% |
| a | thr | end 75k | 42 / 57 / 0.0% | 94 / never / 16.0% | 39.5% | 2.2% | 0.0% | 0.0% |
| a | thr | end 300k | 37 / 52 / 0.0% | 103 / never / 20.8% | 59.8% | 18.8% | 0.0% | 0.0% |
| a | thr | end 600k | 37 / 61 / 0.0% | 150 / never / 13.0% | 66.0% | 23.3% | 0.0% | 0.0% |
| a | thr | w10m_n100 | 45 / 64 / 0.0% | 124 / never / 24.3% | 63.8% | 19.0% | 0.0% | 0.0% |
| a | thr | w1m_n20 | 34 / 45 / 0.0% | 97 / never / 27.3% | 64.0% | 12.0% | 0.0% | 0.0% |
| a | ret | -1.0 | 44 / 62 / 0.3% | never / never / 56.3% | 85.5% | 28.8% | 0.0% | 0.0% |
| a | ret | 1.0 | 35 / 48 / 0.0% | 85 / 119 / 2.2% | 17.3% | 2.0% | 0.0% | 0.0% |
| a | cost | 0.0 | 40 / 54 / 0.0% | 93 / never / 17.2% | 43.3% | 7.0% | 0.0% | 0.0% |
| a | cost | 40.0 | 40 / 54 / 0.0% | 95 / never / 22.3% | 57.3% | 9.8% | 0.0% | 0.0% |
| b | base | base | 21 / 23 / 0.0% | 42 / 76 / 0.0% | 25.7% | 0.0% | 97.7% | 2.7% |
| b | x | 10 | 65 / 73 / 0.0% | 176 / 191 / 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| b | x | 20 | 34 / 37 / 0.0% | 87 / 96 / 0.0% | 0.5% | 0.0% | 0.0% | 0.0% |
| b | x | 40 | 21 / 23 / 0.0% | 47 / 69 / 0.0% | 20.0% | 0.0% | 97.7% | 2.7% |
| b | x | 80 | 16 / 17 / 0.0% | 30 / 83 / 0.0% | 53.5% | 0.0% | 99.8% | 98.2% |
| b | levy | 0 | 21 / 23 / 0.0% | 43 / 95 / 0.0% | 49.2% | 35.2% | 97.7% | 1.2% |
| b | levy | 1 | 21 / 23 / 0.0% | 43 / 90 / 0.0% | 40.0% | 27.0% | 97.7% | 2.7% |
| b | levy | 2 | 21 / 23 / 0.0% | 43 / 84 / 0.0% | 32.5% | 20.5% | 97.5% | 4.5% |
| b | levy | 3 | 21 / 23 / 0.0% | 43 / 78 / 0.0% | 26.5% | 15.7% | 97.3% | 9.0% |
| b | ceil | 1.0 | 27 / 38 / 0.0% | 50 / 63 / 0.3% | 32.3% | 0.5% | 44.2% | 7.8% |
| b | ceil | 1.25 | 27 / 38 / 0.0% | 50 / 63 / 0.2% | 30.0% | 0.5% | 39.5% | 9.8% |
| b | ceil | 1.5 | 27 / 38 / 0.0% | 50 / 62 / 0.0% | 29.5% | 0.5% | 42.7% | 13.5% |
| b | thr | end 75k | 21 / 23 / 0.0% | 43 / 51 / 0.0% | 34.7% | 0.2% | 94.2% | 2.8% |
| b | thr | end 300k | 21 / 22 / 0.0% | 43 / 88 / 0.0% | 30.8% | 0.0% | 98.7% | 3.2% |
| b | thr | end 600k | 21 / 22 / 0.0% | 51 / 92 / 0.0% | 43.8% | 0.0% | 98.8% | 3.5% |
| b | thr | w10m_n100 | 21 / 25 / 0.0% | 76 / 85 / 0.0% | 65.0% | 0.0% | 90.8% | 11.8% |
| b | thr | w1m_n20 | 21 / 23 / 0.0% | 43 / 73 / 0.0% | 20.7% | 0.0% | 99.7% | 2.0% |
| b | ret | -1.0 | 21 / 23 / 0.0% | 44 / 103 / 0.0% | 59.3% | 0.0% | 96.5% | 0.8% |
| b | ret | 1.0 | 21 / 22 / 0.0% | 42 / 47 / 0.0% | 7.7% | 0.0% | 98.5% | 3.8% |
| b | cost | 0.0 | 21 / 23 / 0.0% | 42 / 73 / 0.0% | 21.8% | 0.0% | 97.7% | 3.0% |
| b | cost | 40.0 | 21 / 23 / 0.0% | 43 / 80 / 0.0% | 30.0% | 0.0% | 97.8% | 2.3% |

## 5. Years saved of the median six against the base, strongest setting of each lever, per unit

| sit | lever | strongest setting | six median | years saved | unit and years saved per unit |
|---|---|---|---|---:|---|
| a | x | 80 | 17 | 23 | per +10 points of pace: 4.1 |
| a | levy | 0 | 40 | 0 | per +1% of GDP net levy (base: constant 2.82): -0.0 |
| a | ceil | 1.0 | 50 | -10 |  |
| a | thr | w1m_n20 | 34 | 6 |  |
| a | ret | 1.0 | 35 | 5 | per +1 point of return: 5.0 |
| a | cost | 0.0 | 40 | 0 | per -10 bp of running cost: 0.0 |
| b | x | 80 | 16 | 5 | per +10 points of pace: 1.6 |
| b | levy | 0 | 21 | 0 | per +1% of GDP net levy (base: constant 2.82): -0.0 |
| b | ceil | 1.0 | 27 | -6 |  |
| b | thr | end 75k | 21 | 0 |  |
| b | ret | -1.0 | 21 | 0 | per +1 point of return: -0.0 |
| b | cost | 0.0 | 21 | 0 | per -10 bp of running cost: 0.0 |

## 6. The question: all six replaced in under 25 years in 90% of paths

Share of paths that finish the six within 25 years of the start year, and by calendar year 25, in every cell; the nine likewise; cells at 90% or more are marked. The closest cells first.

| sit | cell | six within 25 y | six by calendar 25 | nine within 25 y | political failure | fund failure | six median / P90 |
|---|---|---:|---:|---:|---:|---:|---|
| a | combo x100|base|const | 93.0% ** | 85.5% | 19.0% | 97.7% | 25.3% | 11 / 22 |
| a | combo x100|base|N3 | 92.7% ** | 84.3% | 23.2% | 96.3% | 97.0% | 12 / 23 |
| a | x 80 | 82.7% | 66.7% | 0.0% | 93.5% | 24.7% | 17 / 30 |
| a | combo x80|base|const | 82.7% | 66.7% | 0.0% | 93.5% | 24.7% | 17 / 30 |
| a | combo x80|base|N3 | 80.7% | 62.0% | 0.0% | 91.8% | 93.0% | 17 / 31 |
| a | x 40 | 60.3% | 1.7% | 0.0% | 81.8% | 19.5% | 23 / 37 |
| a | combo x40|base|const | 60.3% | 1.7% | 0.0% | 81.8% | 19.5% | 23 / 37 |
| a | combo x40|base|N3 | 58.5% | 7.2% | 0.0% | 79.5% | 82.7% | 24 / 38 |
| a | combo x100|ceil1.25|const | 52.5% | 29.0% | 11.8% | 61.5% | 0.5% | 25 / 37 |
| a | combo x100|ceil1.25|N3 | 52.5% | 28.8% | 11.7% | 61.2% | 69.3% | 25 / 37 |
| a | combo x80|ceil1.25|N3 | 30.2% | 11.8% | 0.0% | 47.7% | 57.7% | 30 / 42 |
| a | combo x80|ceil1.25|const | 29.8% | 12.0% | 0.0% | 48.7% | 0.5% | 30 / 42 |
| b | combo x80|base|N3 | 100.0% ** | 97.0% ** | 0.0% | 53.5% | 34.8% | 16 / 18 |
| b | combo x100|base|const | 100.0% ** | 100.0% ** | 53.2% | 70.5% | 0.3% | 11 / 12 |
| b | combo x100|base|N3 | 100.0% ** | 100.0% ** | 55.3% | 69.7% | 49.5% | 11 / 13 |
| b | x 80 | 99.8% ** | 98.2% ** | 0.0% | 53.5% | 0.0% | 16 / 17 |
| b | combo x80|base|const | 99.8% ** | 98.2% ** | 0.0% | 53.5% | 0.0% | 16 / 17 |
| b | thr w1m_n20 | 99.7% ** | 2.0% | 0.0% | 20.7% | 0.0% | 21 / 23 |
| b | thr end 600k | 98.8% ** | 3.5% | 0.0% | 43.8% | 0.0% | 21 / 22 |
| b | thr end 300k | 98.7% ** | 3.2% | 0.0% | 30.8% | 0.0% | 21 / 22 |
| b | ret 1.0 | 98.5% ** | 3.8% | 0.0% | 7.7% | 0.0% | 21 / 22 |
| b | cost 40.0 | 97.8% ** | 2.3% | 0.0% | 30.0% | 0.0% | 21 / 23 |
| b | base  | 97.7% ** | 2.7% | 0.0% | 25.7% | 0.0% | 21 / 23 |
| b | x 40 | 97.7% ** | 2.7% | 0.0% | 20.0% | 0.0% | 21 / 23 |

## 7. The combination grid (x x schedule x levy)

| sit | lever | setting | six: median / P90 / never | nine: median / P90 / never | political failure | fund failure | six within 25 y | six by calendar year 25 |
|---|---|---|---|---|---:|---:|---:|---:|
| a | combo | x40|base|const | 23 / 37 / 0.0% | 134 / never / 29.2% | 81.8% | 19.5% | 60.3% | 1.7% |
| a | combo | x40|base|N3 | 24 / 38 / 0.0% | 103 / never / 26.8% | 79.5% | 82.7% | 58.5% | 7.2% |
| a | combo | x40|ceil1.25|const | 36 / 49 / 0.0% | 65 / 83 / 3.7% | 30.8% | 0.5% | 11.8% | 2.7% |
| a | combo | x40|ceil1.25|N3 | 36 / 49 / 0.0% | 65 / 83 / 3.8% | 31.3% | 44.2% | 11.7% | 2.7% |
| a | combo | x80|base|const | 17 / 30 / 0.0% | 188 / never / 27.8% | 93.5% | 24.7% | 82.7% | 66.7% |
| a | combo | x80|base|N3 | 17 / 31 / 0.0% | 144 / never / 25.0% | 91.8% | 93.0% | 80.7% | 62.0% |
| a | combo | x80|ceil1.25|const | 30 / 42 / 0.0% | 46 / 60 / 2.0% | 48.7% | 0.5% | 29.8% | 12.0% |
| a | combo | x80|ceil1.25|N3 | 30 / 42 / 0.0% | 46 / 60 / 2.0% | 47.7% | 57.7% | 30.2% | 11.8% |
| a | combo | x100|base|const | 11 / 22 / 0.0% | 218 / never / 29.2% | 97.7% | 25.3% | 93.0% | 85.5% |
| a | combo | x100|base|N3 | 12 / 23 / 0.0% | 183 / never / 25.8% | 96.3% | 97.0% | 92.7% | 84.3% |
| a | combo | x100|ceil1.25|const | 25 / 37 / 0.0% | 36 / 49 / 0.8% | 61.5% | 0.5% | 52.5% | 29.0% |
| a | combo | x100|ceil1.25|N3 | 25 / 37 / 0.0% | 36 / 49 / 1.3% | 61.2% | 69.3% | 52.5% | 28.8% |
| b | combo | x40|base|const | 21 / 23 / 0.0% | 47 / 69 / 0.0% | 20.0% | 0.0% | 97.7% | 2.7% |
| b | combo | x40|base|N3 | 21 / 23 / 0.0% | 47 / 76 / 0.0% | 21.3% | 12.2% | 97.3% | 9.0% |
| b | combo | x40|ceil1.25|const | 27 / 38 / 0.0% | 55 / 67 / 0.2% | 27.7% | 0.5% | 39.5% | 9.8% |
| b | combo | x40|ceil1.25|N3 | 28 / 38 / 0.0% | 55 / 67 / 0.2% | 28.5% | 32.3% | 40.0% | 9.7% |
| b | combo | x80|base|const | 16 / 17 / 0.0% | 30 / 83 / 0.0% | 53.5% | 0.0% | 99.8% | 98.2% |
| b | combo | x80|base|N3 | 16 / 18 / 0.0% | 30 / 79 / 0.0% | 53.5% | 34.8% | 100.0% | 97.0% |
| b | combo | x80|ceil1.25|const | 22 / 33 / 0.0% | 36 / 47 / 0.2% | 42.2% | 0.5% | 67.7% | 41.7% |
| b | combo | x80|ceil1.25|N3 | 22 / 33 / 0.0% | 36 / 47 / 0.2% | 42.5% | 45.3% | 67.7% | 41.2% |
| b | combo | x100|base|const | 11 / 12 / 0.0% | 23 / 89 / 0.0% | 70.5% | 0.3% | 100.0% | 100.0% |
| b | combo | x100|base|N3 | 11 / 13 / 0.0% | 23 / 87 / 0.0% | 69.7% | 49.5% | 100.0% | 100.0% |
| b | combo | x100|ceil1.25|const | 17 / 28 / 0.0% | 27 / 38 / 0.0% | 53.5% | 0.5% | 84.8% | 66.0% |
| b | combo | x100|ceil1.25|N3 | 17 / 28 / 0.0% | 28 / 38 / 0.0% | 53.3% | 56.2% | 84.7% | 66.0% |
