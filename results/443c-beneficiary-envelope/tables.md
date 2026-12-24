## 0. What ran
| return | cell-seeds | ran | failed | seeds failed | shape, situation | reason |
|---|---|---|---|---|---|---|
| 4.74 | 864 | 810 | 54 | ['20261125', '20261201'] | [('proportional', 'a')] | ['ValueError("I1 fails: the book\'s family value is not the class total, '] |
| 3.5 | 864 | 810 | 54 | ['20261125', '20261201'] | [('proportional', 'a')] | ['ValueError("I1 fails: the book\'s family value is not the class total, '] |
| 5.5 | 864 | 810 | 54 | ['20261125', '20261201'] | [('proportional', 'a')] | ['ValueError("I1 fails: the book\'s family value is not the class total, '] |

The failed cell-seeds are the same at the three returns: True. Cells with no seed left: 0. Cells run on fewer than three seeds: 54 of 288 (the failed ones are the proportional shape, situation a, levels 8, 12 and 20%: each of those cells lost one seed, so rests on two).

## 1. The viable region (funding side)
Viable = breach (`gap_paths_pct`, unmet replacement) at most 1% and no unpaid refunds (cell mean over the seeds that ran); the looser line is breach at most 5%.
| return % | cells | viable y100 | breach <= 5 y100 | viable y300 | max breach y100 % | max breach y300 % | max unpaid y300 % |
|---|---|---|---|---|---|---|---|
| 3.5 | 288 | 100.0% | 100.0% | 83.3% | 0.03 | 6.97 | 0.00 |
| 4.74 | 288 | 100.0% | 100.0% | 100.0% | 0.00 | 0.73 | 0.00 |
| 5.5 | 288 | 100.0% | 100.0% | 100.0% | 0.00 | 0.03 | 0.00 |

Cells above 5% breach at year 300, return 3.5: 4 of 288; at 4.74: 0.
Highest breach at year 300, return 3.5: 6.97% at rho 1.0, L5, proportional, x 10, b; 6.27% at rho 1.0, L5, council_logistic, x 10, b; 5.90% at rho 1.0, L5, council_logistic, x 10, a; 5.10% at rho 1.0, L8, council_logistic, x 10, b; 4.97% at rho 0.8, L5, proportional, x 10, b

## 2. The retired part (the six and the nine), return 4.74, mean over cells
| sit | rho | six never % | six median yr | nine never % | nine median yr (of those done) | phi of the three at the end | D % GDP y100 p50 | receipts % GDP y100 p50 |
|---|---|---|---|---|---|---|---|---|
| a | 0.0 | 0.0 | 67 | 0.0 | 67 | 0.000 | 6.76 | 1.13 |
| a | 0.2 | 0.0 | 67 | 0.5 | 83 | 0.187 | 9.87 | 1.13 |
| a | 0.4 | 0.0 | 67 | 2.3 | 100 | 0.352 | 12.66 | 1.13 |
| a | 0.6 | 0.0 | 67 | 5.8 | 118 | 0.498 | 14.57 | 1.13 |
| a | 0.8 | 0.0 | 67 | 11.0 | 139 | 0.629 | 16.24 | 1.13 |
| a | 1.0 | 0.0 | 67 | 19.6 | 163 | 0.746 | 17.13 | 1.13 |
| b | 0.0 | 0.1 | 69 | 0.1 | 69 | 0.000 | 6.68 | 2.23 |
| b | 0.2 | 0.1 | 69 | 0.2 | 84 | 0.198 | 9.91 | 2.23 |
| b | 0.4 | 0.1 | 69 | 0.6 | 98 | 0.391 | 12.65 | 2.23 |
| b | 0.6 | 0.1 | 69 | 1.5 | 113 | 0.577 | 15.17 | 2.23 |
| b | 0.8 | 0.1 | 69 | 3.3 | 129 | 0.752 | 17.47 | 2.23 |
| b | 1.0 | 0.1 | 69 | 6.3 | 144 | 0.917 | 18.64 | 2.23 |

By pace (all rho, level 8%, council shape):
| sit | x | six never % | six median year | nine never % |
|---|---|---|---|---|
| a | 10 | 0.2 | 108 | 2.4 |
| a | 34 | 0.0 | 46 | 11.2 |
| a | 70 | 0.0 | 32 | 8.7 |
| b | 10 | 0.0 | 96 | 0.3 |
| b | 34 | 0.0 | 40 | 1.6 |
| b | 70 | 0.0 | 27 | 0.8 |

## 3. The combined-funding condition `T + (r - g) L >= D` (share of paths covered), return 4.74, mean over cells
Year 100, by level and rho:
| level | rho 0.0 | rho 0.2 | rho 0.4 | rho 0.6 | rho 0.8 | rho 1.0 |
|---|---|---|---|---|---|---|
| 5% | 78 | 75 | 72 | 70 | 68 | 67 |
| 8% | 80 | 77 | 74 | 71 | 69 | 68 |
| 12% | 80 | 78 | 76 | 75 | 74 | 73 |
| 20% (cap lifted) | 80 | 78 | 76 | 74 | 73 | 72 |

Year 300, by level and rho:
| level | rho 0.0 | rho 0.2 | rho 0.4 | rho 0.6 | rho 0.8 | rho 1.0 |
|---|---|---|---|---|---|---|
| 5% | 81 | 81 | 81 | 82 | 82 | 83 |
| 8% | 81 | 80 | 79 | 79 | 79 | 78 |
| 12% | 81 | 80 | 79 | 78 | 77 | 77 |
| 20% (cap lifted) | 81 | 80 | 79 | 78 | 77 | 76 |

Fund at year 100, % GDP, p50, by return and rho (mean over cells), and the share covered:
| return | rho 0.0 | rho 0.2 | rho 0.4 | rho 0.6 | rho 0.8 | rho 1.0 | covered y100 % | covered y300 % |
|---|---|---|---|---|---|---|---|---|
| 3.5 | 1275 | 1101 | 1002 | 953 | 929 | 918 | 62 | 73 |
| 4.74 | 3461 | 3141 | 2919 | 2776 | 2685 | 2629 | 74 | 79 |
| 5.5 | 6465 | 6003 | 5683 | 5463 | 5311 | 5209 | 82 | 85 |

## 4. The block (adults, individual unit, smoothed yearly bill, refunds counted), % of adults
Level 5%, situation a, mean over shapes and paces, by year and rho:
| year | rho 0.0 | rho 0.2 | rho 0.4 | rho 0.6 | rho 0.8 | rho 1.0 |
|---|---|---|---|---|---|---|
| year 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| year 10 | 4.5 | 4.5 | 4.5 | 4.5 | 4.5 | 4.5 |
| year 30 | 50.8 | 52.1 | 52.5 | 52.7 | 52.7 | 52.7 |
| year 50 | 65.6 | 68.9 | 70.4 | 71.1 | 71.4 | 71.5 |
| year 100 | 77.6 | 81.9 | 83.7 | 84.8 | 85.4 | 85.8 |

Level 8%, situation a, mean over shapes and paces, by year and rho:
| year | rho 0.0 | rho 0.2 | rho 0.4 | rho 0.6 | rho 0.8 | rho 1.0 |
|---|---|---|---|---|---|---|
| year 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| year 10 | 4.6 | 4.6 | 4.6 | 4.6 | 4.6 | 4.6 |
| year 30 | 38.2 | 39.1 | 39.5 | 39.6 | 39.6 | 39.6 |
| year 50 | 59.0 | 62.2 | 63.5 | 64.1 | 64.4 | 64.5 |
| year 100 | 74.4 | 77.6 | 79.3 | 80.4 | 81.3 | 81.9 |

Level 12%, situation a, mean over shapes and paces, by year and rho:
| year | rho 0.0 | rho 0.2 | rho 0.4 | rho 0.6 | rho 0.8 | rho 1.0 |
|---|---|---|---|---|---|---|
| year 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| year 10 | 5.1 | 5.1 | 5.1 | 5.1 | 5.1 | 5.1 |
| year 30 | 24.3 | 24.7 | 24.7 | 24.8 | 24.8 | 24.8 |
| year 50 | 56.6 | 57.5 | 57.9 | 58.1 | 58.2 | 58.2 |
| year 100 | 85.5 | 86.8 | 87.5 | 88.0 | 88.3 | 88.6 |

Level 20% (cap lifted), situation a, mean over shapes and paces, by year and rho:
| year | rho 0.0 | rho 0.2 | rho 0.4 | rho 0.6 | rho 0.8 | rho 1.0 |
|---|---|---|---|---|---|---|
| year 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| year 10 | 8.9 | 8.9 | 8.9 | 8.9 | 8.9 | 8.9 |
| year 30 | 32.5 | 33.2 | 33.3 | 33.4 | 33.4 | 33.4 |
| year 50 | 63.6 | 65.1 | 65.6 | 65.9 | 66.0 | 66.1 |
| year 100 | 86.5 | 88.2 | 89.1 | 89.6 | 90.0 | 90.2 |

Year 100 by shape and situation (levels 5 to 20, mean over paces), by rho:
| shape | sit | rho 0.0 | rho 0.2 | rho 0.4 | rho 0.6 | rho 0.8 | rho 1.0 |
|---|---|---|---|---|---|---|---|
| proportional | a | 79.4 | 81.9 | 83.2 | 84.0 | 84.5 | 84.9 |
| proportional | b | 54.5 | 59.7 | 62.6 | 64.4 | 65.7 | 66.6 |
| council_logistic | a | 82.5 | 85.3 | 86.6 | 87.4 | 88.0 | 88.4 |
| council_logistic | b | 57.6 | 64.0 | 67.6 | 70.1 | 71.8 | 73.0 |

Year 100 at rho 1, situation a, by level:
| shape | 5% | 8% | 12% | 20% (cap lifted) |
|---|---|---|---|---|
| proportional | 85.0 | 79.1 | 86.5 | 89.1 |
| council_logistic | 86.6 | 84.8 | 90.7 | 91.3 |

Adults against households (G1), mean over cells, year 30 / 100: adults 35.3 / 74.7; households 35.3 / 74.7.

## 5. The four time measures (line 0.5; council shape, level 8%, situation a), by pace and rho
x = 10:
| rho | reached % | first p10 | first p50 | first p90 | stay p50 | never stays % | share of years below | longest spell below p50 |
|---|---|---|---|---|---|---|---|---|
| 0.0 | 100 | 22 | 36 | 58 | 65 | 16 | 0.54 | 8 |
| 0.2 | 100 | 22 | 36 | 58 | 66 | 14 | 0.53 | 8 |
| 0.4 | 100 | 22 | 36 | 58 | 66 | 14 | 0.53 | 8 |
| 0.6 | 100 | 22 | 36 | 58 | 66 | 14 | 0.53 | 8 |
| 0.8 | 100 | 22 | 36 | 58 | 66 | 14 | 0.53 | 8 |
| 1.0 | 100 | 22 | 36 | 58 | 66 | 14 | 0.53 | 8 |

x = 34:
| rho | reached % | first p10 | first p50 | first p90 | stay p50 | never stays % | share of years below | longest spell below p50 |
|---|---|---|---|---|---|---|---|---|
| 0.0 | 100 | 13 | 20 | 43 | 37 | 10 | 0.29 | 3 |
| 0.2 | 100 | 13 | 20 | 43 | 32 | 5 | 0.28 | 2 |
| 0.4 | 100 | 13 | 20 | 43 | 32 | 3 | 0.27 | 1 |
| 0.6 | 100 | 13 | 20 | 43 | 32 | 2 | 0.27 | 1 |
| 0.8 | 100 | 13 | 20 | 43 | 32 | 1 | 0.27 | 1 |
| 1.0 | 100 | 13 | 20 | 43 | 32 | 1 | 0.27 | 1 |

x = 70:
| rho | reached % | first p10 | first p50 | first p90 | stay p50 | never stays % | share of years below | longest spell below p50 |
|---|---|---|---|---|---|---|---|---|
| 0.0 | 100 | 11 | 14 | 30 | 26 | 10 | 0.21 | 2 |
| 0.2 | 100 | 11 | 14 | 29 | 20 | 5 | 0.19 | 0 |
| 0.4 | 100 | 11 | 14 | 29 | 19 | 3 | 0.18 | 0 |
| 0.6 | 100 | 11 | 14 | 29 | 19 | 2 | 0.18 | 0 |
| 0.8 | 100 | 11 | 14 | 29 | 19 | 2 | 0.18 | 0 |
| 1.0 | 100 | 11 | 14 | 29 | 19 | 1 | 0.18 | 0 |

Lines 0.3 / 0.4 / 0.5: first-year p50 and the share of paths that never stay (all cells, mean):
| sit | rho | line 0.3 | line 0.4 | line 0.5 |
|---|---|---|---|---|
| a | 0.0 | 17 / 2% | 19 / 6% | 22 / 12% |
| a | 0.2 | 17 / 2% | 19 / 4% | 22 / 9% |
| a | 0.4 | 17 / 2% | 19 / 4% | 22 / 8% |
| a | 0.6 | 17 / 2% | 19 / 3% | 22 / 7% |
| a | 0.8 | 17 / 2% | 19 / 3% | 22 / 7% |
| a | 1.0 | 17 / 2% | 19 / 3% | 22 / 6% |
| b | 0.0 | 27 / 14% | 30 / 29% | 39 / 51% |
| b | 0.2 | 27 / 11% | 30 / 20% | 39 / 34% |
| b | 0.4 | 27 / 9% | 30 / 17% | 39 / 28% |
| b | 0.6 | 27 / 9% | 30 / 16% | 39 / 25% |
| b | 0.8 | 27 / 9% | 30 / 15% | 39 / 24% |
| b | 1.0 | 27 / 9% | 30 / 14% | 39 / 23% |

Median first year of line 0.5 by pace and shape (rho >= 0.2, levels 5, 8, 12):
| shape | x | a | b |
|---|---|---|---|
| proportional | 10 | 21 | 67 |
| proportional | 34 | 20 | 36 |
| proportional | 70 | 19 | 28 |
| council_logistic | 10 | 38 | 59 |
| council_logistic | 34 | 23 | 29 |
| council_logistic | 70 | 14 | 14 |

## 6. Benefit size and the materiality cut (year 100, mean over cells), share of adults who gain more than the cut, %
| rho | cut 0 | 100 | 250 | 500 | 1000 | 2500 | gain p50, pounds an adult | p90 |
|---|---|---|---|---|---|---|---|---|
| 0.0 | 68.5 | 66.6 | 63.9 | 59.9 | 52.4 | 20.3 | 1683 | 3098 |
| 0.2 | 72.7 | 71.0 | 68.4 | 64.9 | 58.6 | 37.5 | 2465 | 6049 |
| 0.4 | 75.0 | 73.3 | 70.9 | 67.5 | 61.7 | 44.7 | 3152 | 8690 |
| 0.6 | 76.5 | 74.8 | 72.5 | 69.2 | 63.6 | 50.2 | 3774 | 11028 |
| 0.8 | 77.5 | 75.9 | 73.5 | 70.3 | 64.8 | 52.2 | 4321 | 13162 |
| 1.0 | 78.2 | 76.6 | 74.2 | 71.1 | 65.7 | 53.5 | 4782 | 14901 |

Line 0.5 first year at each cut, p50 (share of paths that reach it):
| rho | cut 0 | 100 | 250 | 500 | 1000 | 2500 |
|---|---|---|---|---|---|---|
| 0.0 | 31 (97%) | 37 (95%) | 41 (92%) | 45 (89%) | 50 (81%) | 66 (29%) |
| 0.2 | 31 (97%) | 37 (95%) | 41 (92%) | 45 (89%) | 49 (82%) | 57 (65%) |
| 0.4 | 31 (97%) | 37 (95%) | 41 (92%) | 45 (89%) | 49 (82%) | 56 (66%) |
| 0.6 | 31 (97%) | 37 (95%) | 41 (92%) | 45 (89%) | 49 (82%) | 56 (67%) |
| 0.8 | 31 (97%) | 37 (95%) | 41 (92%) | 45 (89%) | 49 (82%) | 56 (67%) |
| 1.0 | 31 (97%) | 37 (95%) | 41 (92%) | 45 (89%) | 49 (82%) | 56 (67%) |

## 7. The refunds-floored block (G12) against the headline
| rho | floored y1 | headline y1 | floored y10 | headline y10 | largest gap (points) | years that differ | floored first p50 | headline first p50 | paths whose first year differs % |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0.0 | 0.0 | 1.3 | 3.8 | 3.2 | 19.0 | 35 | 31 | 13 |
| 0.2 | 0.0 | 0.0 | 1.3 | 3.8 | 3.2 | 19.0 | 35 | 31 | 13 |
| 0.4 | 0.0 | 0.0 | 1.3 | 3.8 | 3.2 | 19.0 | 35 | 31 | 13 |
| 0.6 | 0.0 | 0.0 | 1.3 | 3.8 | 3.2 | 19.0 | 35 | 31 | 13 |
| 0.8 | 0.0 | 0.0 | 1.3 | 3.8 | 3.2 | 19.0 | 35 | 31 | 13 |
| 1.0 | 0.0 | 0.0 | 1.3 | 3.8 | 3.2 | 19.0 | 35 | 31 | 13 |

## 8. The open-loop map: where the block is below 0.5, and which direction moves it up
Cells with the block under 0.5 at year 30, or line 0.5 not reached on every path: 219 of 288. Under 0.5 at year 100: 23. Line 0.5 never reached on any path: 0. Under 0.5 at year 1: 288 (the first year has no relief yet).

Cells (any rho) under 0.5 at year 100, by (level, shape, x, situation): 12% proportional x 10 b: 6 rho values, block 23.3 to 23.3; 12% proportional x 34 b: 1 rho values, block 48.6 to 48.6; 5% council_logistic x 10 b: 1 rho values, block 44.8 to 44.8; 5% council_logistic x 34 b: 1 rho values, block 44.9 to 44.9; 5% council_logistic x 70 b: 1 rho values, block 44.9 to 44.9; 5% proportional x 10 b: 1 rho values, block 49.5 to 49.5; 8% council_logistic x 10 b: 6 rho values, block 46.1 to 48.9; 8% proportional x 10 b: 6 rho values, block 41.1 to 42.6

| rho | level | shape | x | sit | block y10 | y30 | y100 | reached 0.5 % | first p50 |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 12% | proportional | 10 | b | 0.7 | 1.7 | 23.3 | 30 | 78 |
| 0.2 | 12% | proportional | 10 | b | 0.7 | 1.7 | 23.3 | 30 | 78 |
| 0.4 | 12% | proportional | 10 | b | 0.7 | 1.7 | 23.3 | 30 | 78 |
| 0.6 | 12% | proportional | 10 | b | 0.7 | 1.7 | 23.3 | 30 | 78 |
| 0.8 | 12% | proportional | 10 | b | 0.7 | 1.7 | 23.3 | 30 | 78 |
| 1.0 | 12% | proportional | 10 | b | 0.7 | 1.7 | 23.3 | 30 | 78 |
| 0.0 | 20% (cap lifted) | proportional | 10 | b | 1.0 | 1.7 | 61.2 | 72 | 77 |
| 0.2 | 20% (cap lifted) | proportional | 10 | b | 1.0 | 1.7 | 61.2 | 72 | 77 |
| 0.4 | 20% (cap lifted) | proportional | 10 | b | 1.0 | 1.7 | 61.2 | 72 | 77 |
| 0.6 | 20% (cap lifted) | proportional | 10 | b | 1.0 | 1.7 | 61.2 | 72 | 77 |
| 0.8 | 20% (cap lifted) | proportional | 10 | b | 1.0 | 1.7 | 61.2 | 72 | 77 |
| 1.0 | 20% (cap lifted) | proportional | 10 | b | 1.0 | 1.7 | 61.2 | 72 | 77 |
| 0.0 | 20% (cap lifted) | proportional | 10 | a | 7.7 | 5.1 | 78.6 | 99 | 20 |
| 0.2 | 20% (cap lifted) | proportional | 10 | a | 7.7 | 5.1 | 78.6 | 99 | 20 |
| 0.4 | 20% (cap lifted) | proportional | 10 | a | 7.7 | 5.1 | 78.6 | 99 | 20 |
| 0.6 | 20% (cap lifted) | proportional | 10 | a | 7.7 | 5.1 | 78.6 | 99 | 20 |
| 0.8 | 20% (cap lifted) | proportional | 10 | a | 7.7 | 5.1 | 78.6 | 99 | 20 |
| 1.0 | 20% (cap lifted) | proportional | 10 | a | 7.7 | 5.1 | 78.6 | 99 | 20 |
| 0.0 | 12% | council_logistic | 10 | b | 0.2 | 6.3 | 57.0 | 89 | 62 |
| 0.2 | 12% | council_logistic | 10 | b | 0.2 | 6.3 | 57.0 | 89 | 62 |
| 0.4 | 12% | council_logistic | 10 | b | 0.2 | 6.3 | 57.0 | 89 | 62 |
| 0.6 | 12% | council_logistic | 10 | b | 0.2 | 6.3 | 57.0 | 89 | 62 |
| 0.8 | 12% | council_logistic | 10 | b | 0.2 | 6.3 | 57.0 | 89 | 62 |
| 1.0 | 12% | council_logistic | 10 | b | 0.2 | 6.3 | 57.0 | 89 | 62 |
| 0.0 | 12% | council_logistic | 10 | a | 2.0 | 6.7 | 83.8 | 100 | 48 |

One step on each axis, all else held: mean change in the block (points), the share of cells where it falls, the range:
| step | measure | mean change | cells where it falls | min | max | n |
|---|---|---|---|---|---|---|
| rho + 0.2 | block_y10 | 0.0 | 0% | 0.0 | 0.0 | 240 |
| rho + 0.2 | block_y30 | 0.4 | 0% | 0.0 | 9.8 | 240 |
| rho + 0.2 | block_y100 | 1.9 | 0% | 0.0 | 11.4 | 240 |
| rate level up one (5, 8, 12, 20%) | block_y10 | 1.6 | 6% | -0.3 | 26.3 | 216 |
| rate level up one (5, 8, 12, 20%) | block_y30 | -7.3 | 69% | -25.1 | 18.7 | 216 |
| rate level up one (5, 8, 12, 20%) | block_y100 | 4.1 | 35% | -19.3 | 38.7 | 216 |
| pace x up one (10, 34, 70) | block_y10 | 1.9 | 0% | 0.0 | 27.9 | 192 |
| pace x up one (10, 34, 70) | block_y30 | 19.3 | 0% | 7.6 | 33.4 | 192 |
| pace x up one (10, 34, 70) | block_y100 | 9.0 | 11% | -2.0 | 39.0 | 192 |
| situation a to b | block_y30 | -4.0 | 85% | -9.4 | 4.9 | 144 |
| situation a to b | block_y100 | -19.9 | 99% | -49.8 | 0.8 | 144 |
| proportional to council shape | block_y30 | 15.7 | 4% | -1.1 | 31.8 | 144 |
| proportional to council shape | block_y100 | 4.2 | 33% | -17.1 | 33.7 | 144 |

Rate against rho jointly (council shape, x 34, situation a), block at year 30 / year 100, %:
| level | rho 0.0 | rho 0.2 | rho 0.4 | rho 0.6 | rho 0.8 | rho 1.0 |
|---|---|---|---|---|---|---|
| 5% | 63 / 80 | 64 / 85 | 64 / 88 | 64 / 90 | 64 / 91 | 64 / 91 |
| 8% | 47 / 79 | 47 / 84 | 47 / 87 | 47 / 88 | 47 / 90 | 47 / 90 |
| 12% | 30 / 90 | 30 / 91 | 30 / 92 | 30 / 93 | 30 / 94 | 30 / 94 |
| 20% (cap lifted) | 49 / 88 | 49 / 91 | 49 / 92 | 49 / 93 | 49 / 94 | 49 / 95 |

## 9. Numbers for scoring the predictions
P1 (block_y100): rho steps with a fall of more than 10 points: 0 of 240 (0.0%); any fall: 0 (0.0%).
P1 (block_y30): rho steps with a fall of more than 10 points: 0 of 240 (0.0%); any fall: 0 (0.0%).
P2: rho 1, 12% proportional, year 100: a x 10 73.1, a x 70 93.6, b x 10 23.3, b x 70 75.5, a x 34 92.7, b x 34 62.3. At 5%: 52.2 to 91.9. 20% minus 12% at rho 1: 9.8 points mean.
P3: lowest block at year 100 over all cells 23.3%; at year 30 1.7%.
P4: first year of line 0.5 (p50), situation a, rho >= 0.4, levels 5 to 12, by x:
| x | min | mean | max |
|---|---|---|---|
| 10 | 20 | 29 | 48 |
| 34 | 16 | 22 | 32 |
| 70 | 13 | 16 | 19 |

P5: spread of the median first year over rho 0.2 to 1 at a fixed (level, shape, x, situation): mean 0.0 years; share of cells under 10 years 100%.
P6: stay minus first (p50 years) and the share of paths that never stay, rho >= 0.4, levels 8 and 12:
| sit | stay - first | never stays % mean | max |
|---|---|---|---|
| a | 25.9 | 8.5 | 36.5 |
| b | 22.1 | 33.0 | 91.7 |

P9: situation b minus a at year 100: mean -19.88 points, range -49.8 to 0.8; first year of line 0.5 a / b (rho >= 0.2): 22 / 39.
P10: the block at year 100 minus the block at each cut (points), mean and maximum over cells:
| cut | mean | max |
|---|---|---|
| 100 | 1.7 | 20.6 |
| 250 | 4.2 | 40.5 |
| 500 | 7.6 | 52.4 |
| 1000 | 13.6 | 58.6 |
| 2500 | 31.7 | 78.3 |

P11: |headline - floored| at year 100, rho > 0: mean 0.011, max 0.50 points. The largest gap in any year (cell mean) 3.16 points; at rho 0 3.16. See section 7 for the first year.
