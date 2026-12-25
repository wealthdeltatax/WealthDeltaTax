# 499c hand cases

`hand.py`, one Route C holder, GBP m; W_min 0.1500. End wealth is shares still held at the true price plus units held (plus any cash refunded, in the uncapped row).

## True 5 then 8, declared high for one year; verification 0%

| declared | uncapped cash | today, end-point | today, area | units, start entry | units, start low |
|---|---|---|---|---|---|
| 8 | 6.203 | 6.076 | 6.203 | 6.203 | 6.203 |
| 15 | 6.732 | 5.825 | 6.732 | 6.203 | 6.203 |
| 50 | 10.26 | 5.277 | 8 | 6.203 | 6.203 |
| 150 | 19.86 | 6.284 | 8 | 6.203 | 6.203 |

## True 5 then 8, declared high for one year; verification 5%

| declared | uncapped cash | today, end-point | today, area | units, start entry | units, start low |
|---|---|---|---|---|---|
| 8 | - | 6.076 | 6.203 | 6.203 | 6.203 |
| 15 | - | 5.864 | 6.717 | 6.203 | 6.203 |
| 50 | - | 5.526 | 7.996 | 6.203 | 6.203 |
| 150 | - | 6.89 | 8 | 6.203 | 6.203 |

## Real rises and falls, honestly declared

| true values | rule | end wealth | of which units | paid to fund | refunded | refund refused |
|---|---|---|---|---|---|---|
| 10, 100, 10 | today, end-point | 9.135 | 0 | 78.47 | 6.982 | 0 |
| 10, 100, 10 | today, area | 10 | 0 | 75.04 | 7.504 | 8.089 |
| 10, 100, 10 | units, start entry | 18.09 | 15.59 | 75.04 | 15.59 | 0 |
| 10, 100, 10 | units, start low | 18.09 | 15.59 | 75.04 | 15.59 | 0 |
| 10, 5, 10 | today, end-point | 6.597 | 0 | 3.403 | 0 | 2.736 |
| 10, 5, 10 | today, area | 6.878 | 0 | 3.122 | 0 | 3.122 |
| 10, 5, 10 | units, start entry | 6.878 | 0 | 3.122 | 0 | 3.122 |
| 10, 5, 10 | units, start low | 6.878 | 0 | 3.122 | 0 | 3.122 |
| 10, 100, 10, 100, 10 | today, end-point | 8.129 | 0 | 149.9 | 13.12 | 0 |
| 10, 100, 10, 100, 10 | today, area | 10 | 0 | 150.1 | 15.01 | 16.18 |
| 10, 100, 10, 100, 10 | units, start entry | 31.76 | 29.27 | 215.3 | 43.29 | 0 |
| 10, 100, 10, 100, 10 | units, start low | 31.76 | 29.27 | 215.3 | 43.29 | 0 |
| 10, 100, 2 | today, end-point | 2 | 0 | 78.47 | 1.569 | 0.6675 |
| 10, 100, 2 | today, area | 2 | 0 | 75.04 | 1.501 | 14.64 |
| 10, 100, 2 | units, start entry | 16.64 | 16.14 | 75.04 | 16.14 | 0 |
| 10, 100, 2 | units, start low | 16.64 | 16.14 | 75.04 | 16.14 | 0 |
| 10, 100, 0.15 | today, end-point | 0.0323 | 0 | 78.47 | 0 | 0 |
| 10, 100, 0.15 | today, area | 0.15 | 0 | 75.04 | 0.1126 | 16.06 |
| 10, 100, 0.15 | units, start entry | 16.21 | 16.17 | 75.04 | 16.17 | 0 |
| 10, 100, 0.15 | units, start low | 16.21 | 16.17 | 75.04 | 16.17 | 0 |

## Gain over honest declaration, today, end-point, verification 0% (entry 5; columns: declared over true in year 1)

Largest: 11.63 at 30 times the true value, true growth 4.

| true growth | 1.5 | 2 | 3 | 5 | 10 | 30 |
|---|---|---|---|---|---|---|
| 0.5 | 0 | 0 | 0 | 0 | 0 | -0.3485 |
| 0.8 | 0 | 0 | 0 | -0.264 | -0.7025 | -0.5914 |
| 1 | -0.07002 | -0.2002 | -0.466 | -0.8434 | -1.186 | -0.6401 |
| 1.25 | -0.1065 | -0.2547 | -0.5243 | -0.8582 | -1.038 | 0.1599 |
| 1.6 | -0.1356 | -0.2881 | -0.5307 | -0.7634 | -0.6569 | 1.626 |
| 2 | -0.1443 | -0.2811 | -0.4628 | -0.5424 | -0.0477 | 3.403 |
| 4 | 0.01878 | 0.1127 | 0.4512 | 1.436 | 4.483 | 11.63 |

## Gain over honest declaration, today, area, verification 0% (entry 5; columns: declared over true in year 1)

Largest: 10.49 at 30 times the true value, true growth 4.

| true growth | 1.5 | 2 | 3 | 5 | 10 | 30 |
|---|---|---|---|---|---|---|
| 0.5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1.25 | 0.1784 | 0.4569 | 0.7144 | 0.7144 | 0.7144 | 0.7144 |
| 1.6 | 0.2652 | 0.6235 | 1.418 | 1.797 | 1.797 | 1.797 |
| 2 | 0.3568 | 0.802 | 1.766 | 3.122 | 3.122 | 3.122 |
| 4 | 0.778 | 1.642 | 3.447 | 7.116 | 10.49 | 10.49 |

## Gain over honest declaration, units, start entry, verification 0% (entry 5; columns: declared over true in year 1)

Largest: 0 at 1.5 times the true value, true growth 1.6.

| true growth | 1.5 | 2 | 3 | 5 | 10 | 30 |
|---|---|---|---|---|---|---|
| 0.5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1.25 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1.6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 |

## Gain over honest declaration, units, start low, verification 0% (entry 5; columns: declared over true in year 1)

Largest: 0 at 1.5 times the true value, true growth 1.6.

| true growth | 1.5 | 2 | 3 | 5 | 10 | 30 |
|---|---|---|---|---|---|---|
| 0.5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1.25 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1.6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 |

## Gain over honest declaration, today, end-point, verification 5% (entry 5; columns: declared over true in year 1)

Largest: 11.32 at 30 times the true value, true growth 4.

| true growth | 1.5 | 2 | 3 | 5 | 10 | 30 |
|---|---|---|---|---|---|---|
| 0.5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.8 | 0 | 0 | 0 | -0.1016 | -0.3992 | 0 |
| 1 | -0.05417 | -0.1554 | -0.3603 | -0.6349 | -0.8001 | 0 |
| 1.25 | -0.08899 | -0.2079 | -0.4175 | -0.651 | -0.6535 | 0.7038 |
| 1.6 | -0.1172 | -0.2411 | -0.4265 | -0.5639 | -0.2842 | 1.827 |
| 2 | -0.126 | -0.2361 | -0.365 | -0.3567 | 0.3021 | 3.248 |
| 4 | 0.02659 | 0.1324 | 0.4933 | 1.514 | 4.627 | 11.32 |

## Gain over honest declaration, today, area, verification 5% (entry 5; columns: declared over true in year 1)

Largest: 10.49 at 30 times the true value, true growth 4.

| true growth | 1.5 | 2 | 3 | 5 | 10 | 30 |
|---|---|---|---|---|---|---|
| 0.5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1.25 | 0.1741 | 0.4469 | 0.6915 | 0.7144 | 0.7144 | 0.7144 |
| 1.6 | 0.2567 | 0.6055 | 1.378 | 1.747 | 1.797 | 1.797 |
| 2 | 0.3437 | 0.7751 | 1.709 | 2.961 | 3.122 | 3.122 |
| 4 | 0.7434 | 1.572 | 3.302 | 6.81 | 10.13 | 10.49 |

## Gain over honest declaration, units, start entry, verification 5% (entry 5; columns: declared over true in year 1)

Largest: 0 at 30 times the true value, true growth 4.

| true growth | 1.5 | 2 | 3 | 5 | 10 | 30 |
|---|---|---|---|---|---|---|
| 0.5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1.25 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1.6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 |

## Gain over honest declaration, units, start low, verification 5% (entry 5; columns: declared over true in year 1)

Largest: 0 at 30 times the true value, true growth 4.

| true growth | 1.5 | 2 | 3 | 5 | 10 | 30 |
|---|---|---|---|---|---|---|
| 0.5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1.25 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1.6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 |

## Spikes after a fall or a year later

| rule | true values | declared over true | honest | spiked | gain |
|---|---|---|---|---|---|
| units, start entry | 10, 5, 8, 8 | 1, 6.25, 1 | 6.203 | 8 | 1.797 |
| units, start entry | 10, 5, 5, 8 | 10, 1, 1 | 6.203 | 6.203 | 0 |
| units, start entry | 5, 8, 8, 8 | 1, 6.25, 1 | 6.203 | 6.203 | 0 |
| units, start low | 10, 5, 8, 8 | 1, 6.25, 1 | 6.203 | 6.203 | 0 |
| units, start low | 10, 5, 5, 8 | 10, 1, 1 | 6.203 | 6.203 | 0 |
| units, start low | 5, 8, 8, 8 | 1, 6.25, 1 | 6.203 | 6.203 | 0 |
