# 286c tables (stage 1: 200 paths, one seed; provisional)

Run record: commit 320b221c, seed 20261118, paths [0, 200], 432 cells (0 with an error), wall 527 s. Brief 286c; the run id is in the job summary.

## 1. The neutral check and the credited-levy check

| check | x | stored (268c / 284c) | this run | passed |
|---|---:|---|---|---|
| neutral, situation a: political failure; fund failure | 23.7 | 0.236; 0.002 | 0.2360; 0.0020 | True |
| neutral, situation b: political failure; fund failure | 49.4 | 0.193; 0.0 | 0.1930; 0.0000 | True |
| credited levy, situation a: net mean, % of GDP | 23.7 | 0.144 | 0.1442 | True |

Paths 1000, commit 320b221c; checks that missed: none.

## 2. The rate: the multiplier lam of the schedule that gives each mean M2 (short window), per situation and ratio

| situation | ratio | target M2 | lam | achieved M2 | iterations | status |
|---|---:|---:|---:|---:|---:|---|
| a | 0.25 | 1.0 | 0.5318 | 1.002 | 3 | converged |
| a | 0.25 | 1.5 | 0.8402 | 1.505 | 3 | converged |
| a | 0.25 | 2.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| a | 0.25 | 3.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| a | 0.25 | 4.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| a | 0.25 | 5.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| a | 0.5 | 1.0 | 0.6345 | 1.006 | 2 | converged |
| a | 0.5 | 1.5 | 1.0107 | 1.498 | 2 | converged |
| a | 0.5 | 2.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| a | 0.5 | 3.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| a | 0.5 | 4.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| a | 0.5 | 5.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| a | 1.0 | 1.0 | 0.6812 | 0.997 | 2 | converged |
| a | 1.0 | 1.5 | 1.1087 | 1.499 | 3 | converged |
| a | 1.0 | 2.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| a | 1.0 | 3.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| a | 1.0 | 4.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| a | 1.0 | 5.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| b | 0.25 | 1.0 | 0.4115 | 1.006 | 3 | converged |
| b | 0.25 | 1.5 | 0.6508 | 1.502 | 4 | converged |
| b | 0.25 | 2.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| b | 0.25 | 3.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| b | 0.25 | 4.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| b | 0.25 | 5.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| b | 0.5 | 1.0 | 0.4839 | 1.007 | 3 | converged |
| b | 0.5 | 1.5 | 0.7943 | 1.514 | 3 | converged |
| b | 0.5 | 2.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| b | 0.5 | 3.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| b | 0.5 | 4.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| b | 0.5 | 5.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| b | 1.0 | 1.0 | 0.5308 | 1.007 | 3 | converged |
| b | 1.0 | 1.5 | 0.8966 | 1.509 | 3 | converged |
| b | 1.0 | 2.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| b | 1.0 | 3.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| b | 1.0 | 4.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |
| b | 1.0 | 5.0 |  |  | 0 | unbuildable (ValueError: I1 fails: the book's family value is not the cla) |

## 3. Success (share of paths with no political failure) by x, and the 75% boundary

Each row: one situation, ratio, levy, phase-two pace and rate. Columns: x, % of a tax's receipts a year.

### Situation a (1.1% growth, net financial and pension), ratio 0.5, credited levy

| phase two | target M2 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 60 | 100 | boundary x* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 1.000 | 0.920 | 0.455 | 0.225 | 0.105 | 0.090 | 0.035 | 0.025 | 0.030 | 11.8 |
| m0.5 | 1.5 | 1.000 | 0.970 | 0.645 | 0.325 | 0.200 | 0.170 | 0.065 | 0.015 | 0.015 | 13.4 |
| m1.0 | 1.0 | 1.000 | 0.885 | 0.400 | 0.205 | 0.085 | 0.055 | 0.040 | 0.035 | 0.055 | 11.4 |
| m1.0 | 1.5 | 1.000 | 0.965 | 0.570 | 0.285 | 0.180 | 0.145 | 0.060 | 0.030 | 0.060 | 12.7 |
| par | 1.0 | 1.000 | 0.945 | 0.770 | 0.575 | 0.485 | 0.445 | 0.330 | 0.210 | 0.100 | 15.5 |
| par | 1.5 | 1.000 | 0.990 | 0.890 | 0.725 | 0.620 | 0.600 | 0.475 | 0.340 | 0.125 | 19.2 |

### Situation a (1.1% growth, net financial and pension), ratio 0.5, constant levy

| phase two | target M2 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 60 | 100 | boundary x* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 1.000 | 0.995 | 0.750 | 0.390 | 0.270 | 0.240 | 0.095 | 0.015 | 0.035 | 15.0 |
| m0.5 | 1.5 | 1.000 | 0.995 | 0.840 | 0.560 | 0.400 | 0.330 | 0.175 | 0.065 | 0.010 | 16.6 |
| m1.0 | 1.0 | 1.000 | 0.985 | 0.695 | 0.375 | 0.240 | 0.215 | 0.090 | 0.050 | 0.080 | 14.1 |
| m1.0 | 1.5 | 1.000 | 0.995 | 0.800 | 0.525 | 0.325 | 0.290 | 0.160 | 0.065 | 0.065 | 15.9 |
| par | 1.0 | 1.000 | 1.000 | 0.990 | 0.935 | 0.845 | 0.790 | 0.625 | 0.445 | 0.195 | 32.4 |
| par | 1.5 | 1.000 | 1.000 | 0.995 | 0.975 | 0.930 | 0.895 | 0.750 | 0.555 | 0.295 | 40.0 |

### Situation a (1.1% growth, net financial and pension), ratio 0.25, credited levy

| phase two | target M2 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 60 | 100 | boundary x* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 1.000 | 0.965 | 0.535 | 0.245 | 0.160 | 0.105 | 0.030 | 0.015 | 0.015 | 12.5 |
| m0.5 | 1.5 | 1.000 | 0.985 | 0.745 | 0.375 | 0.260 | 0.230 | 0.095 | 0.020 | 0.005 | 14.9 |
| m1.0 | 1.0 | 1.000 | 0.945 | 0.470 | 0.225 | 0.115 | 0.090 | 0.040 | 0.025 | 0.050 | 12.1 |
| m1.0 | 1.5 | 1.000 | 0.975 | 0.695 | 0.345 | 0.235 | 0.215 | 0.070 | 0.030 | 0.035 | 14.0 |
| par | 1.0 | 1.000 | 0.985 | 0.850 | 0.670 | 0.565 | 0.525 | 0.410 | 0.255 | 0.115 | 17.8 |
| par | 1.5 | 1.000 | 0.990 | 0.965 | 0.840 | 0.720 | 0.680 | 0.555 | 0.385 | 0.150 | 23.8 |

### Situation a (1.1% growth, net financial and pension), ratio 1.0, credited levy

| phase two | target M2 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 60 | 100 | boundary x* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 1.000 | 0.800 | 0.325 | 0.170 | 0.065 | 0.065 | 0.010 | 0.020 | 0.050 | 10.5 |
| m0.5 | 1.5 | 1.000 | 0.895 | 0.480 | 0.250 | 0.115 | 0.090 | 0.035 | 0.015 | 0.010 | 11.7 |
| m1.0 | 1.0 | 1.000 | 0.750 | 0.300 | 0.145 | 0.060 | 0.055 | 0.010 | 0.080 | 0.055 | 10.0 |
| m1.0 | 1.5 | 1.000 | 0.865 | 0.420 | 0.220 | 0.100 | 0.085 | 0.035 | 0.020 | 0.085 | 11.3 |
| par | 1.0 | 1.000 | 0.870 | 0.615 | 0.435 | 0.345 | 0.315 | 0.205 | 0.145 | 0.055 | 12.4 |
| par | 1.5 | 1.000 | 0.940 | 0.745 | 0.580 | 0.495 | 0.445 | 0.350 | 0.215 | 0.105 | 14.9 |

### Situation b (2.1% growth, all four classes), ratio 0.5, credited levy

| phase two | target M2 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 60 | 100 | boundary x* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 1.000 | 1.000 | 0.965 | 0.650 | 0.545 | 0.510 | 0.375 | 0.335 | 0.435 | 18.4 |
| m0.5 | 1.5 | 1.000 | 1.000 | 0.985 | 0.775 | 0.600 | 0.565 | 0.400 | 0.305 | 0.345 | 20.7 |
| m1.0 | 1.0 | 1.000 | 1.000 | 0.930 | 0.610 | 0.490 | 0.440 | 0.420 | 0.445 | 0.485 | 17.8 |
| m1.0 | 1.5 | 1.000 | 1.000 | 0.955 | 0.705 | 0.560 | 0.560 | 0.370 | 0.385 | 0.425 | 19.1 |
| par | 1.0 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.990 | 0.910 | 0.665 | 86.1 |
| par | 1.5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.980 | 0.810 | above grid |

### Situation b (2.1% growth, all four classes), ratio 0.5, constant levy

| phase two | target M2 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 60 | 100 | boundary x* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 1.000 | 1.000 | 0.995 | 0.830 | 0.645 | 0.565 | 0.440 | 0.285 | 0.320 | 22.2 |
| m0.5 | 1.5 | 1.000 | 1.000 | 1.000 | 0.930 | 0.765 | 0.730 | 0.560 | 0.400 | 0.295 | 27.1 |
| m1.0 | 1.0 | 1.000 | 1.000 | 0.975 | 0.755 | 0.570 | 0.550 | 0.375 | 0.310 | 0.415 | 20.1 |
| m1.0 | 1.5 | 1.000 | 1.000 | 0.985 | 0.890 | 0.725 | 0.690 | 0.530 | 0.390 | 0.330 | 24.2 |
| par | 1.0 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.885 | above grid |
| par | 1.5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.930 | above grid |

### Situation b (2.1% growth, all four classes), ratio 0.25, credited levy

| phase two | target M2 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 60 | 100 | boundary x* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 1.000 | 1.000 | 0.975 | 0.715 | 0.610 | 0.540 | 0.380 | 0.340 | 0.370 | 19.3 |
| m0.5 | 1.5 | 1.000 | 1.000 | 0.980 | 0.810 | 0.635 | 0.595 | 0.460 | 0.300 | 0.240 | 21.7 |
| m1.0 | 1.0 | 1.000 | 1.000 | 0.950 | 0.660 | 0.530 | 0.510 | 0.390 | 0.385 | 0.415 | 18.4 |
| m1.0 | 1.5 | 1.000 | 1.000 | 0.965 | 0.770 | 0.595 | 0.570 | 0.425 | 0.300 | 0.345 | 20.6 |
| par | 1.0 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.960 | 0.745 | 99.1 |
| par | 1.5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.995 | 0.820 | above grid |

### Situation b (2.1% growth, all four classes), ratio 1.0, credited levy

| phase two | target M2 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 60 | 100 | boundary x* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 1.000 | 1.000 | 0.930 | 0.655 | 0.475 | 0.470 | 0.330 | 0.360 | 0.465 | 18.3 |
| m0.5 | 1.5 | 1.000 | 1.000 | 0.965 | 0.675 | 0.540 | 0.495 | 0.370 | 0.340 | 0.380 | 18.7 |
| m1.0 | 1.0 | 1.000 | 1.000 | 0.840 | 0.590 | 0.460 | 0.445 | 0.400 | 0.450 | 0.535 | 16.8 |
| m1.0 | 1.5 | 1.000 | 1.000 | 0.935 | 0.620 | 0.495 | 0.460 | 0.395 | 0.430 | 0.435 | 17.9 |
| par | 1.0 | 1.000 | 1.000 | 1.000 | 1.000 | 0.990 | 0.980 | 0.930 | 0.750 | 0.605 | 60.0 |
| par | 1.5 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.990 | 0.915 | 0.660 | 85.9 |

## 4. The curve: the fastest completion of the nine among cells with success at least 75% (provisional)

Years are from the first year of phase one. Never-share = share of all paths that never complete the nine in the 100 years. "none": no x of the grid reaches 75% (best success shown).

### Situation a, ratio 0.5, credited levy

| phase two | target M2 | lam | x | success (lo) | nine, median years | nine never | six, median years | six never | political | fund | phase two binds | M2 D8-9 | M2 D10 | M2b | median payer |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 0.634 | 10 | 0.920 (0.874) | 89 | 0.625 | 74 | 0.085 | 0.080 | 0.195 | 0.540 | 0.41 | 1.27 | 11.0 | 0.17 |
| m0.5 | 1.5 | 1.011 | 10 | 0.970 (0.936) | 90 | 0.660 | 75 | 0.100 | 0.030 | 0.180 | 0.560 | 0.65 | 1.90 | 16.2 | 0.28 |
| m1.0 | 1.0 | 0.634 | 10 | 0.885 (0.833) | 81 | 0.370 | 74 | 0.085 | 0.115 | 0.210 | 0.285 | 0.41 | 1.27 | 11.0 | 0.17 |
| m1.0 | 1.5 | 1.011 | 10 | 0.965 (0.930) | 82 | 0.370 | 75 | 0.100 | 0.035 | 0.185 | 0.270 | 0.65 | 1.90 | 16.2 | 0.28 |
| par | 1.0 | 0.634 | none | best 1.000 (passes_no_completion) |  |  |  |  |  |  |  |  |  |  |  |
| par | 1.5 | 1.011 | none | best 1.000 (passes_no_completion) |  |  |  |  |  |  |  |  |  |  |  |

### Situation a, ratio 0.5, constant levy

| phase two | target M2 | lam | x | success (lo) | nine, median years | nine never | six, median years | six never | political | fund | phase two binds | M2 D8-9 | M2 D10 | M2b | median payer |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 0.634 | 15 | 0.750 (0.686) | 68 | 0.160 | 54 | 0.000 | 0.250 | 0.000 | 0.160 | 0.41 | 1.26 | 10.7 | 0.17 |
| m0.5 | 1.5 | 1.011 | 15 | 0.840 (0.783) | 70 | 0.105 | 55 | 0.000 | 0.160 | 0.000 | 0.105 | 0.64 | 1.90 | 15.7 | 0.27 |
| m1.0 | 1.0 | 0.634 | 10 | 0.985 (0.957) | 82 | 0.295 | 74 | 0.040 | 0.015 | 0.000 | 0.255 | 0.41 | 1.26 | 10.7 | 0.17 |
| m1.0 | 1.5 | 1.011 | 15 | 0.800 (0.739) | 63 | 0.040 | 55 | 0.000 | 0.200 | 0.000 | 0.040 | 0.64 | 1.90 | 15.7 | 0.27 |
| par | 1.0 | 0.634 | none | best 1.000 (passes_no_completion) |  |  |  |  |  |  |  |  |  |  |  |
| par | 1.5 | 1.011 | none | best 1.000 (passes_no_completion) |  |  |  |  |  |  |  |  |  |  |  |

### Situation a, ratio 0.25, credited levy

| phase two | target M2 | lam | x | success (lo) | nine, median years | nine never | six, median years | six never | political | fund | phase two binds | M2 D8-9 | M2 D10 | M2b | median payer |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 0.532 | 10 | 0.965 (0.930) | 89 | 0.630 | 75 | 0.080 | 0.035 | 0.185 | 0.550 | 0.60 | 1.27 | 10.4 | 0.21 |
| m0.5 | 1.5 | 0.840 | 10 | 0.985 (0.957) | 90 | 0.675 | 76 | 0.110 | 0.015 | 0.175 | 0.565 | 0.93 | 1.93 | 15.2 | 0.33 |
| m1.0 | 1.0 | 0.532 | 10 | 0.945 (0.904) | 82 | 0.360 | 75 | 0.080 | 0.055 | 0.195 | 0.280 | 0.60 | 1.27 | 10.4 | 0.21 |
| m1.0 | 1.5 | 0.840 | 10 | 0.975 (0.943) | 83 | 0.395 | 76 | 0.110 | 0.025 | 0.175 | 0.285 | 0.93 | 1.93 | 15.2 | 0.33 |
| par | 1.0 | 0.532 | none | best 1.000 (passes_no_completion) |  |  |  |  |  |  |  |  |  |  |  |
| par | 1.5 | 0.840 | none | best 1.000 (passes_no_completion) |  |  |  |  |  |  |  |  |  |  |  |

### Situation a, ratio 1.0, credited levy

| phase two | target M2 | lam | x | success (lo) | nine, median years | nine never | six, median years | six never | political | fund | phase two binds | M2 D8-9 | M2 D10 | M2b | median payer |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 0.681 | 10 | 0.800 (0.739) | 88 | 0.620 | 72 | 0.145 | 0.200 | 0.260 | 0.475 | 0.24 | 1.19 | 13.6 | 0.15 |
| m0.5 | 1.5 | 1.109 | 10 | 0.895 (0.845) | 88 | 0.620 | 73 | 0.110 | 0.105 | 0.225 | 0.510 | 0.39 | 1.80 | 20.3 | 0.24 |
| m1.0 | 1.0 | 0.681 | 10 | 0.750 (0.686) | 80 | 0.420 | 72 | 0.145 | 0.250 | 0.295 | 0.275 | 0.24 | 1.19 | 13.6 | 0.15 |
| m1.0 | 1.5 | 1.109 | 10 | 0.865 (0.811) | 81 | 0.360 | 73 | 0.110 | 0.135 | 0.240 | 0.250 | 0.39 | 1.80 | 20.3 | 0.24 |
| par | 1.0 | 0.681 | none | best 1.000 (passes_no_completion) |  |  |  |  |  |  |  |  |  |  |  |
| par | 1.5 | 1.109 | none | best 1.000 (passes_no_completion) |  |  |  |  |  |  |  |  |  |  |  |

### Situation b, ratio 0.5, credited levy

| phase two | target M2 | lam | x | success (lo) | nine, median years | nine never | six, median years | six never | political | fund | phase two binds | M2 D8-9 | M2 D10 | M2b | median payer |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 0.484 | 15 | 0.965 (0.930) | 61 | 0.015 | 46 | 0.000 | 0.035 | 0.030 | 0.015 | 0.45 | 1.29 | 11.6 | 0.21 |
| m0.5 | 1.5 | 0.794 | 20 | 0.775 (0.712) | 45 | 0.005 | 34 | 0.000 | 0.225 | 0.075 | 0.005 | 0.73 | 1.96 | 17.1 | 0.35 |
| m1.0 | 1.0 | 0.484 | 15 | 0.930 (0.886) | 54 | 0.005 | 46 | 0.000 | 0.070 | 0.030 | 0.005 | 0.45 | 1.29 | 11.6 | 0.21 |
| m1.0 | 1.5 | 0.794 | 15 | 0.955 (0.917) | 53 | 0.000 | 46 | 0.000 | 0.045 | 0.040 | 0.000 | 0.73 | 1.96 | 17.1 | 0.35 |
| par | 1.0 | 0.484 | none | best 1.000 (passes_no_completion) |  |  |  |  |  |  |  |  |  |  |  |
| par | 1.5 | 0.794 | 100 | 0.810 (0.750) | 72 | 0.430 | 11 | 0.000 | 0.190 | 0.030 | 0.430 | 0.73 | 1.96 | 17.1 | 0.35 |

### Situation b, ratio 0.5, constant levy

| phase two | target M2 | lam | x | success (lo) | nine, median years | nine never | six, median years | six never | political | fund | phase two binds | M2 D8-9 | M2 D10 | M2b | median payer |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 0.484 | 20 | 0.830 (0.772) | 44 | 0.005 | 34 | 0.000 | 0.170 | 0.000 | 0.005 | 0.45 | 1.29 | 11.5 | 0.22 |
| m0.5 | 1.5 | 0.794 | 25 | 0.765 (0.702) | 36 | 0.000 | 28 | 0.000 | 0.235 | 0.000 | 0.000 | 0.73 | 1.97 | 16.9 | 0.35 |
| m1.0 | 1.0 | 0.484 | 20 | 0.755 (0.691) | 39 | 0.000 | 34 | 0.000 | 0.245 | 0.000 | 0.000 | 0.45 | 1.29 | 11.5 | 0.22 |
| m1.0 | 1.5 | 0.794 | 20 | 0.890 (0.839) | 39 | 0.000 | 34 | 0.000 | 0.110 | 0.000 | 0.000 | 0.73 | 1.97 | 16.9 | 0.35 |
| par | 1.0 | 0.484 | 100 | 0.885 (0.833) | 72 | 0.340 | 11 | 0.000 | 0.115 | 0.000 | 0.340 | 0.45 | 1.29 | 11.5 | 0.22 |
| par | 1.5 | 0.794 | 100 | 0.930 (0.886) | 72 | 0.175 | 11 | 0.000 | 0.070 | 0.000 | 0.175 | 0.73 | 1.97 | 16.9 | 0.35 |

### Situation b, ratio 0.25, credited levy

| phase two | target M2 | lam | x | success (lo) | nine, median years | nine never | six, median years | six never | political | fund | phase two binds | M2 D8-9 | M2 D10 | M2b | median payer |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 0.411 | 15 | 0.975 (0.943) | 61 | 0.015 | 47 | 0.000 | 0.025 | 0.035 | 0.015 | 0.65 | 1.28 | 12.5 | 0.27 |
| m0.5 | 1.5 | 0.651 | 20 | 0.810 (0.750) | 45 | 0.010 | 34 | 0.000 | 0.190 | 0.050 | 0.010 | 1.00 | 1.93 | 17.9 | 0.42 |
| m1.0 | 1.0 | 0.411 | 15 | 0.950 (0.910) | 54 | 0.005 | 47 | 0.000 | 0.050 | 0.035 | 0.005 | 0.65 | 1.28 | 12.5 | 0.27 |
| m1.0 | 1.5 | 0.651 | 20 | 0.770 (0.707) | 39 | 0.005 | 34 | 0.000 | 0.230 | 0.085 | 0.005 | 1.00 | 1.93 | 17.9 | 0.42 |
| par | 1.0 | 0.411 | none | best 1.000 (passes_no_completion) |  |  |  |  |  |  |  |  |  |  |  |
| par | 1.5 | 0.651 | 100 | 0.820 (0.761) | 73 | 0.340 | 11 | 0.000 | 0.180 | 0.050 | 0.340 | 1.00 | 1.93 | 17.9 | 0.42 |

### Situation b, ratio 1.0, credited levy

| phase two | target M2 | lam | x | success (lo) | nine, median years | nine never | six, median years | six never | political | fund | phase two binds | M2 D8-9 | M2 D10 | M2b | median payer |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| m0.5 | 1.0 | 0.531 | 15 | 0.930 (0.886) | 61 | 0.040 | 46 | 0.000 | 0.070 | 0.025 | 0.040 | 0.28 | 1.24 | 12.4 | 0.17 |
| m0.5 | 1.5 | 0.897 | 15 | 0.965 (0.930) | 60 | 0.015 | 46 | 0.000 | 0.035 | 0.025 | 0.015 | 0.46 | 1.90 | 18.5 | 0.28 |
| m1.0 | 1.0 | 0.531 | 15 | 0.840 (0.783) | 54 | 0.010 | 46 | 0.000 | 0.160 | 0.025 | 0.010 | 0.28 | 1.24 | 12.4 | 0.17 |
| m1.0 | 1.5 | 0.897 | 15 | 0.935 (0.892) | 53 | 0.005 | 46 | 0.000 | 0.065 | 0.025 | 0.005 | 0.46 | 1.90 | 18.5 | 0.28 |
| par | 1.0 | 0.531 | none | best 1.000 (passes_no_completion) |  |  |  |  |  |  |  |  |  |  |  |
| par | 1.5 | 0.897 | none | best 1.000 (passes_no_completion) |  |  |  |  |  |  |  |  |  |  |  |

## 5. The reading line: the lowest rate at which the nine complete within 50, 75 and 100 years in 75% of paths, with success at least 75% (provisional)

| situation | ratio | levy | phase two | within 50 | within 75 | within 100 |
|---|---:|---|---|---|---|---|
| a | 0.5 | credited | par | none on the grid | none on the grid | none on the grid |
| a | 0.5 | credited | m0.5 | none on the grid | none on the grid | none on the grid |
| a | 0.5 | credited | m1.0 | none on the grid | none on the grid | none on the grid |
| a | 0.5 | constant | par | none on the grid | none on the grid | none on the grid |
| a | 0.5 | constant | m0.5 | none on the grid | none on the grid | M2 1.0 (x 15; D8-9 0.4, D10 1.3, median payer 0.17) |
| a | 0.5 | constant | m1.0 | none on the grid | M2 1.5 (x 15; D8-9 0.6, D10 1.9, median payer 0.27) | M2 1.5 (x 15; D8-9 0.6, D10 1.9, median payer 0.27) |
| a | 0.25 | credited | par | none on the grid | none on the grid | none on the grid |
| a | 0.25 | credited | m0.5 | none on the grid | none on the grid | none on the grid |
| a | 0.25 | credited | m1.0 | none on the grid | none on the grid | none on the grid |
| a | 1.0 | credited | par | none on the grid | none on the grid | none on the grid |
| a | 1.0 | credited | m0.5 | none on the grid | none on the grid | none on the grid |
| a | 1.0 | credited | m1.0 | none on the grid | none on the grid | none on the grid |
| b | 0.5 | credited | par | none on the grid | none on the grid | none on the grid |
| b | 0.5 | credited | m0.5 | M2 1.5 (x 20; D8-9 0.7, D10 2.0, median payer 0.35) | M2 1.0 (x 15; D8-9 0.5, D10 1.3, median payer 0.21) | M2 1.0 (x 15; D8-9 0.5, D10 1.3, median payer 0.21) |
| b | 0.5 | credited | m1.0 | none on the grid | M2 1.0 (x 15; D8-9 0.5, D10 1.3, median payer 0.21) | M2 1.0 (x 15; D8-9 0.5, D10 1.3, median payer 0.21) |
| b | 0.5 | constant | par | none on the grid | none on the grid | M2 1.5 (x 100; D8-9 0.7, D10 2.0, median payer 0.35) |
| b | 0.5 | constant | m0.5 | M2 1.0 (x 20; D8-9 0.5, D10 1.3, median payer 0.22) | M2 1.0 (x 20; D8-9 0.5, D10 1.3, median payer 0.22) | M2 1.0 (x 20; D8-9 0.5, D10 1.3, median payer 0.22) |
| b | 0.5 | constant | m1.0 | M2 1.0 (x 20; D8-9 0.5, D10 1.3, median payer 0.22) | M2 1.0 (x 20; D8-9 0.5, D10 1.3, median payer 0.22) | M2 1.0 (x 20; D8-9 0.5, D10 1.3, median payer 0.22) |
| b | 0.25 | credited | par | none on the grid | none on the grid | none on the grid |
| b | 0.25 | credited | m0.5 | M2 1.5 (x 20; D8-9 1.0, D10 1.9, median payer 0.42) | M2 1.0 (x 15; D8-9 0.6, D10 1.3, median payer 0.27) | M2 1.0 (x 15; D8-9 0.6, D10 1.3, median payer 0.27) |
| b | 0.25 | credited | m1.0 | M2 1.5 (x 20; D8-9 1.0, D10 1.9, median payer 0.42) | M2 1.0 (x 15; D8-9 0.6, D10 1.3, median payer 0.27) | M2 1.0 (x 15; D8-9 0.6, D10 1.3, median payer 0.27) |
| b | 1.0 | credited | par | none on the grid | none on the grid | none on the grid |
| b | 1.0 | credited | m0.5 | none on the grid | M2 1.0 (x 15; D8-9 0.3, D10 1.2, median payer 0.17) | M2 1.0 (x 15; D8-9 0.3, D10 1.2, median payer 0.17) |
| b | 1.0 | credited | m1.0 | none on the grid | M2 1.0 (x 15; D8-9 0.3, D10 1.2, median payer 0.17) | M2 1.0 (x 15; D8-9 0.3, D10 1.2, median payer 0.17) |

Rate points with no buildable schedule (not run): a|0.5|2.0, a|0.5|3.0, a|0.5|4.0, a|0.5|5.0, a|0.25|2.0, a|0.25|3.0, a|0.25|4.0, a|0.25|5.0, a|1.0|2.0, a|1.0|3.0, a|1.0|4.0, a|1.0|5.0, b|0.5|2.0, b|0.5|3.0, b|0.5|4.0, b|0.5|5.0, b|0.25|2.0, b|0.25|3.0, b|0.25|4.0, b|0.25|5.0, b|1.0|2.0, b|1.0|3.0, b|1.0|4.0, b|1.0|5.0.

