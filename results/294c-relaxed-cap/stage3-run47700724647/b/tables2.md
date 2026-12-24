# 294c S2 tables (first reading)

S2a: commit b852fd46, 180 ceiling and probe cells at 200 paths, 48 target solves. S2b: commit b852fd46, 1392 runs of [0, 1000] paths by seeds [20261118, 20261119, 20261120], 52 schedules. Brief 294c.

## 1. The schedule that gives each target M2 (tau_0 solved; ratio and k_ln fixed by the shape)

| situation | tau_m | regime | shape (ratio, k_ln) | target M2 | status | tau_0 | M2 reached | largest M2 of the shape (tau_0 = 0.97 tau_m) |
|---|---:|---|---|---:|---|---:|---:|---:|
| a | 1.25 | redistribution of wealth | mid (0.25, 2) | 2 | not_converged | 0.0020 | 2.803 | 6.095 |
| a | 1.25 | redistribution of wealth | mid (0.25, 2) | 3 | converged | 0.0088 | 2.973 | 6.095 |
| a | 1.25 | redistribution of wealth | mid (0.25, 2) | 4 | converged | 0.0637 | 4.055 | 6.095 |
| a | 1.25 | redistribution of wealth | mid (0.25, 2) | 5 | converged | 0.2663 | 5.047 | 6.095 |
| a | 1.25 | redistribution of wealth | mild (0.5, 1) | 2 | not_converged | 0.0020 | 2.768 | 6.094 |
| a | 1.25 | redistribution of wealth | mild (0.5, 1) | 3 | converged | 0.2123 | 3.018 | 6.094 |
| a | 1.25 | redistribution of wealth | mild (0.5, 1) | 4 | converged | 0.4505 | 3.985 | 6.094 |
| a | 1.25 | redistribution of wealth | mild (0.5, 1) | 5 | converged | 0.7647 | 5.005 | 6.094 |
| a | 1.25 | redistribution of wealth | steep (0.25, 4) | 2 | not_converged | 0.0020 | 4.348 | 6.106 |
| a | 1.25 | redistribution of wealth | steep (0.25, 4) | 3 | not_converged | 0.0020 | 4.348 | 6.106 |
| a | 1.25 | redistribution of wealth | steep (0.25, 4) | 4 | not_converged | 0.0020 | 4.348 | 6.106 |
| a | 1.25 | redistribution of wealth | steep (0.25, 4) | 5 | converged | 0.0147 | 5.070 | 6.106 |
| a | 1.5 | redistribution of wealth | mid (0.25, 2) | 2 | not_converged | 0.0020 | 3.254 | 7.070 |
| a | 1.5 | redistribution of wealth | mid (0.25, 2) | 3 | not_converged | 0.0020 | 3.254 | 7.070 |
| a | 1.5 | redistribution of wealth | mid (0.25, 2) | 4 | converged | 0.0322 | 4.052 | 7.070 |
| a | 1.5 | redistribution of wealth | mid (0.25, 2) | 5 | converged | 0.1105 | 5.041 | 7.070 |
| a | 1.5 | redistribution of wealth | mild (0.5, 1) | 2 | not_converged | 0.0020 | 3.332 | 7.115 |
| a | 1.5 | redistribution of wealth | mild (0.5, 1) | 3 | not_converged | 0.0020 | 3.332 | 7.115 |
| a | 1.5 | redistribution of wealth | mild (0.5, 1) | 4 | converged | 0.3641 | 4.014 | 7.115 |
| a | 1.5 | redistribution of wealth | mild (0.5, 1) | 5 | converged | 0.6107 | 4.971 | 7.115 |
| a | 1.5 | redistribution of wealth | steep (0.25, 4) | 2 | not_converged | 0.0020 | 4.910 | 7.082 |
| a | 1.5 | redistribution of wealth | steep (0.25, 4) | 3 | not_converged | 0.0020 | 4.910 | 7.082 |
| a | 1.5 | redistribution of wealth | steep (0.25, 4) | 4 | not_converged | 0.0020 | 4.910 | 7.082 |
| a | 1.5 | redistribution of wealth | steep (0.25, 4) | 5 | converged | 0.0024 | 5.009 | 7.082 |
| b | 1.25 | redistribution of wealth | mid (0.25, 2) | 2 | not_converged | 0.0020 | 3.041 | 6.462 |
| b | 1.25 | redistribution of wealth | mid (0.25, 2) | 3 | converged | 0.0020 | 3.041 | 6.462 |
| b | 1.25 | redistribution of wealth | mid (0.25, 2) | 4 | converged | 0.0280 | 4.047 | 6.462 |
| b | 1.25 | redistribution of wealth | mid (0.25, 2) | 5 | converged | 0.1297 | 5.047 | 6.462 |
| b | 1.25 | redistribution of wealth | mild (0.5, 1) | 2 | not_converged | 0.0020 | 3.001 | 6.634 |
| b | 1.25 | redistribution of wealth | mild (0.5, 1) | 3 | converged | 0.0020 | 3.001 | 6.634 |
| b | 1.25 | redistribution of wealth | mild (0.5, 1) | 4 | converged | 0.3034 | 3.971 | 6.634 |
| b | 1.25 | redistribution of wealth | mild (0.5, 1) | 5 | converged | 0.5983 | 5.013 | 6.634 |
| b | 1.25 | redistribution of wealth | steep (0.25, 4) | 2 | not_converged | 0.0020 | 4.773 | 6.470 |
| b | 1.25 | redistribution of wealth | steep (0.25, 4) | 3 | not_converged | 0.0020 | 4.773 | 6.470 |
| b | 1.25 | redistribution of wealth | steep (0.25, 4) | 4 | not_converged | 0.0020 | 4.773 | 6.470 |
| b | 1.25 | redistribution of wealth | steep (0.25, 4) | 5 | converged | 0.0044 | 5.042 | 6.470 |
| b | 1.5 | redistribution of wealth | mid (0.25, 2) | 2 | not_converged | 0.0020 | 3.416 | 7.288 |
| b | 1.5 | redistribution of wealth | mid (0.25, 2) | 3 | not_converged | 0.0020 | 3.416 | 7.288 |
| b | 1.5 | redistribution of wealth | mid (0.25, 2) | 4 | converged | 0.0142 | 4.009 | 7.288 |
| b | 1.5 | redistribution of wealth | mid (0.25, 2) | 5 | converged | 0.0650 | 5.060 | 7.288 |
| b | 1.5 | redistribution of wealth | mild (0.5, 1) | 2 | not_converged | 0.0020 | 3.504 | 7.643 |
| b | 1.5 | redistribution of wealth | mild (0.5, 1) | 3 | not_converged | 0.0020 | 3.504 | 7.643 |
| b | 1.5 | redistribution of wealth | mild (0.5, 1) | 4 | converged | 0.2549 | 4.038 | 7.643 |
| b | 1.5 | redistribution of wealth | mild (0.5, 1) | 5 | converged | 0.4718 | 4.970 | 7.643 |
| b | 1.5 | redistribution of wealth | steep (0.25, 4) | 2 | not_converged | 0.0020 | 5.238 | 7.297 |
| b | 1.5 | redistribution of wealth | steep (0.25, 4) | 3 | not_converged | 0.0020 | 5.238 | 7.297 |
| b | 1.5 | redistribution of wealth | steep (0.25, 4) | 4 | not_converged | 0.0020 | 5.238 | 7.297 |
| b | 1.5 | redistribution of wealth | steep (0.25, 4) | 5 | not_converged | 0.0020 | 5.238 | 7.297 |

## 2. The ceiling per tau_m (S2a search: tau_0 0.2 to the flat limit, ratio 0.25 to 0.15, k_ln 4 to 16) and the arithmetic bound

Bound = tau_m x 4.3% a year. "edge": the maximum sits on an edge of the searched box (flat limit, ratio 0.15, k_ln 16), so it is a lower bound on the true ceiling of that direction.

| situation | tau_m | regime | ceiling M2 | M2 init | shape | share of bound | edge | D10 M2 | median payer | D10 wealth/GDP 30 yr % |
|---|---:|---|---:|---:|---|---:|---|---:|---:|---:|
| a | 1.25 | redistribution of wealth | 6.138 | 6.187 | tau_0 1.1875, ratio 0.2, k_ln 16 | 1.14 | flat, k_ln 16 | 5.86 | 3.98 | -59.6 |
| a | 1.5 | redistribution of wealth | 7.103 | 6.850 | tau_0 1.425, ratio 0.2, k_ln 16 | 1.10 | flat, k_ln 16 | 6.76 | 4.45 | -66.6 |
| b | 1.25 | redistribution of wealth | 6.474 | 7.200 | tau_0 1.1875, ratio 0.25, k_ln 16 | 1.20 | flat, k_ln 16 | 6.12 | 4.21 | -42.3 |
| b | 1.5 | redistribution of wealth | 7.303 | 7.744 | tau_0 1.425, ratio 0.25, k_ln 16 | 1.13 | flat, k_ln 16 | 6.90 | 4.18 | -50.1 |

## 3. Where the top rate above 100% of the gain stops running, and the state at the I1 failure

| situation | shape | tau_m | ran | M2 | political failure x 10 | first line to fail: year, line, family value, class total, year's tax, lien |
|---|---|---:|---|---:|---:|---|
| a | central (tau_0 0.04, ratio 0.5, k_ln 1) | 1.15 | yes | 1.744 | 0.000 |  |
| a | central (tau_0 0.04, ratio 0.5, k_ln 1) | 1.2 | yes | 1.794 | 0.000 |  |
| a | central (tau_0 0.04, ratio 0.5, k_ln 1) | 1.25 | yes | 1.844 | 0.000 |  |
| a | central (tau_0 0.04, ratio 0.5, k_ln 1) | 1.3 | yes | 1.893 | 0.000 |  |
| a | central (tau_0 0.04, ratio 0.5, k_ln 1) | 1.4 | yes | 1.989 | 0.000 |  |
| a | central (tau_0 0.04, ratio 0.5, k_ln 1) | 1.5 | yes | 2.085 | 0.000 |  |
| a | mild (tau_0 0.04, ratio 0.5, k_ln 0.5) | 1.15 | yes | 1.142 | 0.005 |  |
| a | mild (tau_0 0.04, ratio 0.5, k_ln 0.5) | 1.2 | yes | 1.179 | 0.005 |  |
| a | mild (tau_0 0.04, ratio 0.5, k_ln 0.5) | 1.25 | yes | 1.216 | 0.005 |  |
| a | mild (tau_0 0.04, ratio 0.5, k_ln 0.5) | 1.3 | yes | 1.253 | 0.005 |  |
| a | mild (tau_0 0.04, ratio 0.5, k_ln 0.5) | 1.4 | yes | 1.328 | 0.000 |  |
| a | mild (tau_0 0.04, ratio 0.5, k_ln 0.5) | 1.5 | yes | 1.401 | 0.000 |  |
| a | steep (tau_0 0.2, ratio 0.25, k_ln 4) | 1.15 | yes | 5.244 | 0.000 |  |
| a | steep (tau_0 0.2, ratio 0.25, k_ln 4) | 1.2 | yes | 5.437 | 0.000 |  |
| a | steep (tau_0 0.2, ratio 0.25, k_ln 4) | 1.25 | yes | 5.629 | 0.000 |  |
| a | steep (tau_0 0.2, ratio 0.25, k_ln 4) | 1.3 | yes | 5.797 | 0.000 |  |
| a | steep (tau_0 0.2, ratio 0.25, k_ln 4) | 1.4 | yes | 6.122 | 0.000 |  |
| a | steep (tau_0 0.2, ratio 0.25, k_ln 4) | 1.5 | yes | 6.434 | 0.000 |  |
| b | central (tau_0 0.04, ratio 0.5, k_ln 1) | 1.15 | yes | 2.074 | 0.000 |  |
| b | central (tau_0 0.04, ratio 0.5, k_ln 1) | 1.2 | yes | 2.122 | 0.000 |  |
| b | central (tau_0 0.04, ratio 0.5, k_ln 1) | 1.25 | yes | 2.168 | 0.000 |  |
| b | central (tau_0 0.04, ratio 0.5, k_ln 1) | 1.3 | yes | 2.213 | 0.000 |  |
| b | central (tau_0 0.04, ratio 0.5, k_ln 1) | 1.4 | yes | 2.298 | 0.000 |  |
| b | central (tau_0 0.04, ratio 0.5, k_ln 1) | 1.5 | yes | 2.380 | 0.000 |  |
| b | mild (tau_0 0.04, ratio 0.5, k_ln 0.5) | 1.15 | yes | 1.357 | 0.000 |  |
| b | mild (tau_0 0.04, ratio 0.5, k_ln 0.5) | 1.2 | yes | 1.392 | 0.000 |  |
| b | mild (tau_0 0.04, ratio 0.5, k_ln 0.5) | 1.25 | yes | 1.426 | 0.000 |  |
| b | mild (tau_0 0.04, ratio 0.5, k_ln 0.5) | 1.3 | yes | 1.459 | 0.000 |  |
| b | mild (tau_0 0.04, ratio 0.5, k_ln 0.5) | 1.4 | yes | 1.524 | 0.000 |  |
| b | mild (tau_0 0.04, ratio 0.5, k_ln 0.5) | 1.5 | yes | 1.585 | 0.000 |  |
| b | steep (tau_0 0.2, ratio 0.25, k_ln 4) | 1.15 | yes | 5.629 | 0.000 |  |
| b | steep (tau_0 0.2, ratio 0.25, k_ln 4) | 1.2 | yes | 5.785 | 0.000 |  |
| b | steep (tau_0 0.2, ratio 0.25, k_ln 4) | 1.25 | yes | 5.929 | 0.000 |  |
| b | steep (tau_0 0.2, ratio 0.25, k_ln 4) | 1.3 | yes | 6.062 | 0.000 |  |
| b | steep (tau_0 0.2, ratio 0.25, k_ln 4) | 1.4 | yes | 6.305 | 0.000 |  |
| b | steep (tau_0 0.2, ratio 0.25, k_ln 4) | 1.5 | yes | 6.525 | 0.000 |  |

## 4. The pace and the political line at the solved schedules (scenario none; 1,000 paths by 3 seeds)

Cells: pooled success by x. 75% line: the first x at which pooled success falls under 0.75 (interpolated; "above" if none of the run x does, "below" if the smallest x already does). Nine = median years to replace the nine among paths that finish; never = share of paths that never finish.

| situation | tau_m | shape | target M2 | M2 | x 5 | x 10 | x 20 | x 40 | x 80 | 75% line x | nine median yr (x 10) | nine never (x 10) | six median yr (x 10) | fund fail (x 10) | M2 D10 | median payer | D10 30 yr % | payer-years wealth falls |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| a | 1.25 | ceiling | ceiling | 6.14 | 1.000 | 1.000 | 0.977 | 0.837 | 0.738 | 75.1 | 88 | 0.79 | 82 | 0.005 | 5.99 | 4.00 | -61.8 | 19.00 |
| a | 1.25 | mid | 2 | 2.80 | 1.000 | 0.997 | 0.655 | 0.212 | 0.108 | 17.2 | 84 | 0.64 | 75 | 0.000 | 3.34 | 0.06 | -24.4 | 0.90 |
| a | 1.25 | mid | 3 | 2.97 | 1.000 | 1.000 | 0.840 | 0.423 | 0.256 | 24.3 | 85 | 0.69 | 78 | 0.000 | 3.78 | 0.25 | -42.4 | 1.99 |
| a | 1.25 | mid | 4 | 4.06 | 1.000 | 1.000 | 0.964 | 0.757 | 0.619 | 42.2 | 88 | 0.78 | 82 | 0.001 | 4.98 | 1.02 | -57.0 | 3.19 |
| a | 1.25 | mid | 5 | 5.05 | 1.000 | 1.000 | 0.973 | 0.808 | 0.693 | 60.1 | 88 | 0.79 | 83 | 0.004 | 5.69 | 2.06 | -59.6 | 4.03 |
| a | 1.25 | mild | 2 | 2.77 | 1.000 | 0.951 | 0.182 | 0.019 | 0.006 | 12.6 | 81 | 0.61 | 72 | 0.000 | 3.00 | 0.01 | 15.5 | 0.13 |
| a | 1.25 | mild | 3 | 3.02 | 1.000 | 1.000 | 0.921 | 0.584 | 0.394 | 30.2 | 86 | 0.73 | 79 | 0.000 | 3.78 | 1.20 | -45.4 | 3.36 |
| a | 1.25 | mild | 4 | 3.99 | 1.000 | 1.000 | 0.959 | 0.733 | 0.574 | 38.5 | 87 | 0.76 | 80 | 0.001 | 4.65 | 2.05 | -54.2 | 3.51 |
| a | 1.25 | mild | 5 | 5.01 | 1.000 | 1.000 | 0.966 | 0.768 | 0.632 | 45.3 | 87 | 0.77 | 81 | 0.002 | 5.40 | 3.00 | -57.3 | 4.30 |
| a | 1.25 | steep | 2 | 4.35 | 1.000 | 1.000 | 0.931 | 0.655 | 0.503 | 33.1 | 87 | 0.75 | 80 | 0.001 | 5.26 | 0.36 | -57.9 | 2.44 |
| a | 1.25 | steep | 3 | 4.35 | 1.000 | 1.000 | 0.931 | 0.655 | 0.503 | 33.1 | 87 | 0.75 | 80 | 0.001 | 5.26 | 0.36 | -57.9 | 2.44 |
| a | 1.25 | steep | 4 | 4.35 | 1.000 | 1.000 | 0.931 | 0.655 | 0.503 | 33.1 | 87 | 0.75 | 80 | 0.001 | 5.26 | 0.36 | -57.9 | 2.44 |
| a | 1.25 | steep | 5 | 5.07 | 1.000 | 1.000 | 0.962 | 0.767 | 0.640 | 45.3 | 88 | 0.78 | 82 | 0.003 | 5.79 | 0.95 | -60.5 | 3.36 |
| a | 1.5 | ceiling | ceiling | 7.10 | 1.000 | 1.000 | 0.981 | 0.854 | 0.758 | above | 88 | 0.79 | 82 | 0.007 | 6.91 | 4.53 | -68.6 | 59.52 |
| a | 1.5 | mid | 2 | 3.25 | 1.000 | 0.998 | 0.661 | 0.222 | 0.114 | 17.4 | 84 | 0.64 | 75 | 0.000 | 3.86 | 0.06 | -27.0 | 0.92 |
| a | 1.5 | mid | 3 | 3.25 | 1.000 | 0.998 | 0.661 | 0.222 | 0.114 | 17.4 | 84 | 0.64 | 75 | 0.000 | 3.86 | 0.06 | -27.0 | 0.92 |
| a | 1.5 | mid | 4 | 4.05 | 1.000 | 1.000 | 0.952 | 0.714 | 0.562 | 36.9 | 87 | 0.77 | 81 | 0.001 | 5.17 | 0.70 | -59.4 | 3.62 |
| a | 1.5 | mid | 5 | 5.04 | 1.000 | 1.000 | 0.972 | 0.803 | 0.683 | 57.6 | 88 | 0.79 | 82 | 0.004 | 6.15 | 1.39 | -63.4 | 4.45 |
| a | 1.5 | mild | 2 | 3.33 | 1.000 | 0.953 | 0.185 | 0.018 | 0.006 | 12.6 | 81 | 0.61 | 72 | 0.000 | 3.60 | 0.01 | 15.1 | 0.13 |
| a | 1.5 | mild | 3 | 3.33 | 1.000 | 0.953 | 0.185 | 0.018 | 0.006 | 12.6 | 81 | 0.61 | 72 | 0.000 | 3.60 | 0.01 | 15.1 | 0.13 |
| a | 1.5 | mild | 4 | 4.01 | 1.000 | 1.000 | 0.953 | 0.715 | 0.561 | 37.0 | 87 | 0.75 | 80 | 0.001 | 4.91 | 1.83 | -57.4 | 4.32 |
| a | 1.5 | mild | 5 | 4.97 | 1.000 | 1.000 | 0.960 | 0.762 | 0.630 | 43.6 | 87 | 0.76 | 81 | 0.002 | 5.75 | 2.52 | -61.0 | 5.23 |
| a | 1.5 | steep | 2 | 4.91 | 1.000 | 1.000 | 0.935 | 0.683 | 0.540 | 34.7 | 87 | 0.76 | 81 | 0.002 | 6.02 | 0.36 | -62.7 | 3.20 |
| a | 1.5 | steep | 3 | 4.91 | 1.000 | 1.000 | 0.935 | 0.683 | 0.540 | 34.7 | 87 | 0.76 | 81 | 0.002 | 6.02 | 0.36 | -62.7 | 3.20 |
| a | 1.5 | steep | 4 | 4.91 | 1.000 | 1.000 | 0.935 | 0.683 | 0.540 | 34.7 | 87 | 0.76 | 81 | 0.002 | 6.02 | 0.36 | -62.7 | 3.20 |
| a | 1.5 | steep | 5 | 5.01 | 1.000 | 1.000 | 0.942 | 0.698 | 0.554 | 35.7 | 87 | 0.76 | 81 | 0.002 | 6.12 | 0.40 | -63.2 | 3.31 |
| b | 1.25 | ceiling | ceiling | 6.47 | 1.000 | 1.000 | 0.959 | 0.802 | 0.721 | 65.7 | 83 | 0.58 | 74 | 0.001 | 6.20 | 4.15 | -45.7 | 11.74 |
| b | 1.25 | mid | 2 | 3.04 | 1.000 | 1.000 | 0.956 | 0.710 | 0.553 | 36.7 | 75 | 0.50 | 65 | 0.000 | 3.86 | 0.15 | 8.3 | 1.01 |
| b | 1.25 | mid | 3 | 3.04 | 1.000 | 1.000 | 0.956 | 0.710 | 0.553 | 36.7 | 75 | 0.50 | 65 | 0.000 | 3.86 | 0.15 | 8.3 | 1.01 |
| b | 1.25 | mid | 4 | 4.05 | 1.000 | 1.000 | 0.955 | 0.756 | 0.635 | 42.1 | 81 | 0.54 | 70 | 0.000 | 5.14 | 1.11 | -38.0 | 2.61 |
| b | 1.25 | mid | 5 | 5.05 | 1.000 | 1.000 | 0.961 | 0.793 | 0.704 | 59.3 | 83 | 0.58 | 73 | 0.000 | 5.90 | 2.12 | -41.9 | 3.34 |
| b | 1.25 | mild | 2 | 3.00 | 1.000 | 0.997 | 0.567 | 0.165 | 0.058 | 15.7 | 74 | 0.50 | 64 | 0.000 | 3.33 | 0.02 | 102.7 | 0.09 |
| b | 1.25 | mild | 3 | 3.00 | 1.000 | 0.997 | 0.567 | 0.165 | 0.058 | 15.7 | 74 | 0.50 | 64 | 0.000 | 3.33 | 0.02 | 102.7 | 0.09 |
| b | 1.25 | mild | 4 | 3.97 | 1.000 | 1.000 | 0.957 | 0.762 | 0.646 | 44.0 | 81 | 0.54 | 71 | 0.000 | 4.82 | 2.15 | -33.0 | 3.31 |
| b | 1.25 | mild | 5 | 5.01 | 1.000 | 1.000 | 0.961 | 0.790 | 0.690 | 56.1 | 83 | 0.57 | 73 | 0.000 | 5.56 | 2.99 | -39.6 | 3.46 |
| b | 1.25 | steep | 2 | 4.77 | 1.000 | 1.000 | 0.954 | 0.760 | 0.644 | 43.4 | 81 | 0.54 | 71 | 0.000 | 5.82 | 0.86 | -42.1 | 2.35 |
| b | 1.25 | steep | 3 | 4.77 | 1.000 | 1.000 | 0.954 | 0.760 | 0.644 | 43.4 | 81 | 0.54 | 71 | 0.000 | 5.82 | 0.86 | -42.1 | 2.35 |
| b | 1.25 | steep | 4 | 4.77 | 1.000 | 1.000 | 0.954 | 0.760 | 0.644 | 43.4 | 81 | 0.54 | 71 | 0.000 | 5.82 | 0.86 | -42.1 | 2.35 |
| b | 1.25 | steep | 5 | 5.04 | 1.000 | 1.000 | 0.954 | 0.772 | 0.670 | 48.5 | 82 | 0.55 | 72 | 0.000 | 6.00 | 1.16 | -43.0 | 2.62 |
| b | 1.5 | ceiling | ceiling | 7.30 | 1.000 | 1.000 | 0.959 | 0.803 | 0.719 | 65.3 | 83 | 0.57 | 74 | 0.001 | 7.02 | 4.13 | -52.2 | 26.74 |
| b | 1.5 | mid | 2 | 3.42 | 1.000 | 1.000 | 0.956 | 0.707 | 0.549 | 36.6 | 75 | 0.50 | 65 | 0.000 | 4.33 | 0.15 | 4.1 | 1.03 |
| b | 1.5 | mid | 3 | 3.42 | 1.000 | 1.000 | 0.956 | 0.707 | 0.549 | 36.6 | 75 | 0.50 | 65 | 0.000 | 4.33 | 0.15 | 4.1 | 1.03 |
| b | 1.5 | mid | 4 | 4.01 | 1.000 | 1.000 | 0.954 | 0.738 | 0.607 | 38.9 | 79 | 0.52 | 69 | 0.000 | 5.30 | 0.74 | -37.9 | 2.67 |
| b | 1.5 | mid | 5 | 5.06 | 1.000 | 1.000 | 0.960 | 0.789 | 0.694 | 56.5 | 82 | 0.57 | 73 | 0.000 | 6.36 | 1.65 | -46.0 | 3.59 |
| b | 1.5 | mild | 2 | 3.50 | 1.000 | 0.997 | 0.569 | 0.165 | 0.058 | 15.8 | 74 | 0.50 | 64 | 0.000 | 3.87 | 0.02 | 102.1 | 0.09 |
| b | 1.5 | mild | 3 | 3.50 | 1.000 | 0.997 | 0.569 | 0.165 | 0.058 | 15.8 | 74 | 0.50 | 64 | 0.000 | 3.87 | 0.02 | 102.1 | 0.09 |
| b | 1.5 | mild | 4 | 4.04 | 1.000 | 1.000 | 0.958 | 0.756 | 0.636 | 41.9 | 81 | 0.54 | 71 | 0.000 | 5.11 | 1.96 | -36.4 | 3.29 |
| b | 1.5 | mild | 5 | 4.97 | 1.000 | 1.000 | 0.963 | 0.794 | 0.693 | 57.3 | 83 | 0.56 | 73 | 0.000 | 5.91 | 2.73 | -43.5 | 3.73 |
| b | 1.5 | steep | 2 | 5.24 | 1.000 | 1.000 | 0.954 | 0.764 | 0.657 | 45.4 | 81 | 0.54 | 71 | 0.000 | 6.55 | 0.87 | -47.4 | 2.95 |
| b | 1.5 | steep | 3 | 5.24 | 1.000 | 1.000 | 0.954 | 0.764 | 0.657 | 45.4 | 81 | 0.54 | 71 | 0.000 | 6.55 | 0.87 | -47.4 | 2.95 |
| b | 1.5 | steep | 4 | 5.24 | 1.000 | 1.000 | 0.954 | 0.764 | 0.657 | 45.4 | 81 | 0.54 | 71 | 0.000 | 6.55 | 0.87 | -47.4 | 2.95 |
| b | 1.5 | steep | 5 | 5.24 | 1.000 | 1.000 | 0.954 | 0.764 | 0.657 | 45.4 | 81 | 0.54 | 71 | 0.000 | 6.55 | 0.87 | -47.4 | 2.95 |

### The ceilings under the adversary scenarios (pooled success by x)

| situation | tau_m | scenario | x 10 | x 20 | x 40 |
|---|---:|---|---:|---:|---:|
| a | 1.25 | A1 | 1.000 | 0.990 | 0.629 |
| a | 1.25 | A2 | 1.000 | 0.998 | 0.798 |
| a | 1.25 | A3 | 1.000 | 0.946 | 0.322 |
| a | 1.25 | A4 | 1.000 | 0.996 | 0.787 |
| a | 1.5 | A1 | 1.000 | 0.987 | 0.616 |
| a | 1.5 | A2 | 1.000 | 0.998 | 0.821 |
| a | 1.5 | A3 | 1.000 | 0.947 | 0.270 |
| a | 1.5 | A4 | 1.000 | 0.996 | 0.805 |
| b | 1.25 | A1 | 1.000 | 0.996 | 0.674 |
| b | 1.25 | A2 | 1.000 | 0.981 | 0.736 |
| b | 1.25 | A3 | 1.000 | 0.984 | 0.520 |
| b | 1.25 | A4 | 1.000 | 0.982 | 0.734 |
| b | 1.5 | A1 | 1.000 | 0.993 | 0.649 |
| b | 1.5 | A2 | 1.000 | 0.983 | 0.735 |
| b | 1.5 | A3 | 1.000 | 0.977 | 0.464 |
| b | 1.5 | A4 | 1.000 | 0.983 | 0.730 |

