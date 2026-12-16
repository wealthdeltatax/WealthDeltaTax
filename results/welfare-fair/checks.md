# 429c S1 checks (commit 9a589b0e; g11, the model level, gamma 2, 20,000 paths, seed 101)

## Stored cells against the re-derivation

| stored cell | system | price | stored rate | re-derived rate | stored CEW bp | re-derived | difference bp |
|---|---|---|---|---|---|---|---|
| 259c, theta 0 | flat | 0.000 | 0.16404123 | 0.16404123 | -899.9951 | -899.9951 | 1.4e-07 |
| 259c, theta 0 | incCF | 0.000 | 0.14959074 | 0.14959074 | -1022.3809 | -1022.3809 | 1.4e-07 |
| 259c, theta 0 | cgt0 | 0.000 | 0.17129574 | 0.17129574 | -766.6939 | -766.6939 | 1.1e-07 |
| 259c, theta 0 | cgt3 | 0.000 | 0.17672616 | 0.17672616 | -819.8356 | -819.8356 | -8.4e-08 |
| 259c, theta 0 | stock | 0.000 | 0.00514889 | 0.00514889 | -1410.5951 | -1410.5951 | 3.6e-06 |
| 259c, theta 0 | cons | 0.000 | 0.10378544 | 0.10378544 | -1037.8544 | -1037.8544 | -1.9e-07 |
| 281c, theta 0 | up3 | 0.000 | 0.58055645 | 0.58055645 | -962.0903 | -962.0903 | -3.4e-08 |
| 271c, one price 0.5 | flat | 0.500 | 0.29597550 | 0.29597550 | -1627.1540 | -1627.1540 | -1.2e-07 |
| 271c, one price 0.5 | incCF | 0.500 | 0.24354797 | 0.24354797 | -1629.9974 | -1629.9974 | 8.8e-08 |
| 271c, one price 0.5 | cgt0 | 0.500 | 0.30154157 | 0.30154157 | -1372.1127 | -1372.1127 | -1.2e-07 |
| 271c, one price 0.5 | stock | 0.500 | 0.00613011 | 0.00613011 | -1656.6612 | -1656.6612 | -6.4e-06 |
| 271c, one price 0.5 | cons | 0.500 | 0.14182806 | 0.14182806 | -1418.2806 | -1418.2806 | 5.2e-08 |
| 281c, per-system 0.5 | incCF | 0.443 | 0.22954713 | 0.22954713 | -1541.1357 | -1541.1357 | 4.2e-08 |
| 281c, per-system 0.5 | stock | 0.179 | 0.00548194 | 0.00548194 | -1494.8918 | -1494.8918 | 7.0e-06 |
| 281c, per-system 0.5 | cons | 0.324 | 0.12692632 | 0.12692632 | -1269.2632 | -1269.2632 | 1.4e-07 |

CGT with the death uplift and nothing realised: largest receipt at a 99% rate 0.0e+00 (raises nothing).

## CGT basis after a partial realisation: earlier rule against cash reinvestment

| system | theta | rate, earlier | rate, cash | CEW bp, earlier | CEW bp, cash | change bp |
|---|---|---|---|---|---|---|
| cgt3 | 0 | 17.67% | 16.82% | -819.8 | -821.0 | -1.2 |
| cgt3 | 0.5 | 32.08% | 29.22% | -1439.4 | -1436.2 | +3.2 |
| cgt10 | 0 | 17.84% | 16.26% | -910.8 | -907.5 | +3.3 |
| cgt10 | 0.5 | 32.03% | 27.29% | -1521.2 | -1514.5 | +6.7 |
| up3 | 0 | 58.06% | 51.15% | -962.1 | -961.4 | +0.7 |
| up3 | 0.5 | 103.84% (above 99%: out of reach in 281c) | 82.84% | -1571.1 | -1562.9 | +8.2 |
| up10 | 0 | 27.41% | 24.10% | -990.2 | -984.9 | +5.3 |
| up10 | 0.5 | 48.16% | 38.81% | -1585.5 | -1578.0 | +7.5 |

## Adding up at the market price: value of receipts plus value of terminal wealth (must be 1)

| system | beta ratio (281c) | one measure for all | a measure per system (281c) |
|---|---|---|---|
| flat | 1.000 | 0.9993 | 0.9993 |
| incCF | 0.886 | 0.9993 | 1.0713 |
| cgt0 | 1.058 | 0.9992 | 0.9627 |
| stock | 0.359 | 0.9992 | 1.4625 |
| cons | 0.647 | 0.9992 | 1.2500 |
