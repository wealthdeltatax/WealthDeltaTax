# 285c stage 1: neutral check and wiring

Neutral check: the `constant` case against 268c's stored first-1,000-path council figures at its x_used (seed 20261118, scenario none). Differences: **0**.

| sit | x | political failures (this run / 268c) | fund failures (this run / 268c) | differences |
|---|---|---|---|---|
| a | 23.7 | 236 / 236 | 2 / 2 | 0 |
| b | 49.4 | 193 / 193 | 0 / 0 | 0 |

Wiring (central case, 20 paths, x 5): M1b = 0.7 x gross: True; credit + net = gross: True; gross mean 0.1997% of GDP, net mean 0.1398%; zero share of path-years 0.280.

# 285c stage 1: the 75% boundary of each case (seeds [20261118, 20261125, 20261201, 20261202, 20261203], 200 paths each, pooled; scenario none; 9 search rounds, 11.9 min)

x is 268c's pace (one tax at a time, a step of x% of that tax's original receipts a year). `x*` is the linear crossing of the 75% line; the three x nearest it are the stage 2 points. Ranges are low and high values of 283r (OA-20261205-07), not P10 and P90.

## Situation a

| case | status | x* | x used | nearest x | lowest x run | success at lowest x run |
|---|---|---|---|---|---|---|
| constant 2.82% of GDP (268c, today's default) | solved | 23.30 | 23.3 | 22.0, 23.0, 25 | 20.0 | 83.5% |
| credited, central (tau 4%, MC 84.1%, s_in 30%) | solved | 16.69 | 16.6 | 15, 16.4, 17.0 | 10.0 | 99.1% |
| credited, tau 15% (legacy RATES Balanced) | solved | 16.97 | 16.9 | 15, 17.0, 17.1 | 10.0 | 99.2% |
| credited, MC_0/GDP_0 63.6% | solved | 16.57 | 16.5 | 15, 16.3, 16.9 | 10.0 | 99.1% |
| credited, MC_0/GDP_0 175.3% | solved | 16.61 | 16.6 | 15, 16.4, 16.7 | 10.0 | 99.1% |
| credited, s_in 41.2% (smaller net) | solved | 16.67 | 16.6 | 15, 16.4, 17.0 | 10.0 | 99.1% |
| credited, s_in 11.6% (larger net) | solved | 16.80 | 16.7 | 15, 16.4, 17.1 | 10.0 | 99.1% |
| low corner (tau 4%, MC 63.6%, s_in 41.2%: smallest net levy) | solved | 16.56 | 16.5 | 15, 16.3, 16.9 | 10.0 | 99.0% |
| high corner (tau 15%, MC 175.3%, s_in 11.6%: largest net levy) | solved | 19.51 | 19.5 | 18.6, 19.2, 20 | 10.0 | 99.7% |
| no levy | solved | 16.94 | 16.9 | 15, 16.1, 16.6 | 10.0 | 98.7% |

## Situation b

| case | status | x* | x used | nearest x | lowest x run | success at lowest x run |
|---|---|---|---|---|---|---|
| constant 2.82% of GDP (268c, today's default) | solved | 48.92 | 48.9 | 40, 48.0, 50.8 | 40.0 | 84.8% |
| credited, central (tau 4%, MC 84.1%, s_in 30%) | solved | 36.41 | 36.4 | 36.6, 36.8, 40 | 10.0 | 100.0% |
| credited, tau 15% (legacy RATES Balanced) | solved | 38.50 | 38.5 | 30, 38.5, 40 | 10.0 | 100.0% |
| credited, MC_0/GDP_0 63.6% | solved | 36.27 | 36.2 | 36.5, 36.8, 40 | 10.0 | 100.0% |
| credited, MC_0/GDP_0 175.3% | solved | 37.41 | 37.4 | 37.6, 37.8, 40 | 10.0 | 100.0% |
| credited, s_in 41.2% (smaller net) | solved | 36.32 | 36.3 | 36.5, 36.7, 40 | 10.0 | 100.0% |
| credited, s_in 11.6% (larger net) | solved | 36.57 | 36.5 | 36.8, 37.1, 40 | 10.0 | 100.0% |
| low corner (tau 4%, MC 63.6%, s_in 41.2%: smallest net levy) | solved | 36.17 | 36.1 | 36.4, 36.7, 40 | 10.0 | 100.0% |
| high corner (tau 15%, MC 175.3%, s_in 11.6%: largest net levy) | solved | 41.50 | 41.5 | 40, 41.3, 41.5 | 10.0 | 100.0% |
| no levy | solved | 35.77 | 35.7 | 35.9, 36.4, 40 | 10.0 | 100.0% |

## Success curves (pooled, with Wilson 95% interval)

**constant 2.82% of GDP (268c, today's default), situation a**: x 20: 83.5% (81.1 to 85.7), fund failure 0.0%; x 22: 81.3% (78.8 to 83.6), fund failure 0.0%; x 23: 77.3% (74.6 to 79.8), fund failure 0.0%; x 25: 62.0% (59.0 to 65.0), fund failure 0.8%

**constant 2.82% of GDP (268c, today's default), situation b**: x 40: 84.8% (82.4 to 86.9), fund failure 0.0%; x 48: 79.4% (76.8 to 81.8), fund failure 0.0%; x 50.8: 66.0% (63.0 to 68.9), fund failure 0.0%; x 60: 60.3% (57.2 to 63.3), fund failure 0.0%

**credited, central (tau 4%, MC 84.1%, s_in 30%), situation a**: x 10: 99.1% (98.3 to 99.5), fund failure 21.5%; x 15: 83.1% (80.7 to 85.3), fund failure 30.4%; x 16.4: 79.5% (76.9 to 81.9), fund failure 32.3%; x 17: 70.2% (67.3 to 73.0), fund failure 39.8%; x 20: 53.7% (50.6 to 56.8), fund failure 52.6%

**credited, central (tau 4%, MC 84.1%, s_in 30%), situation b**: x 10: 100.0% (99.6 to 100.0), fund failure 3.1%; x 15: 100.0% (99.6 to 100.0), fund failure 3.1%; x 20: 99.8% (99.3 to 99.9), fund failure 3.2%; x 25: 95.2% (93.7 to 96.4), fund failure 3.6%; x 30: 88.7% (86.6 to 90.5), fund failure 5.0%; x 36.6: 74.6% (71.8 to 77.2), fund failure 11.7%; x 36.8: 74.5% (71.7 to 77.1), fund failure 11.7%; x 40: 68.5% (65.6 to 71.3), fund failure 15.0%

**credited, tau 15% (legacy RATES Balanced), situation a**: x 10: 99.2% (98.4 to 99.6), fund failure 20.9%; x 15: 87.0% (84.8 to 88.9), fund failure 27.4%; x 17: 74.8% (72.0 to 77.4), fund failure 35.8%; x 17.1: 74.6% (71.8 to 77.2), fund failure 35.9%; x 20: 58.3% (55.2 to 61.3), fund failure 48.4%

**credited, tau 15% (legacy RATES Balanced), situation b**: x 10: 100.0% (99.6 to 100.0), fund failure 3.0%; x 15: 100.0% (99.6 to 100.0), fund failure 3.0%; x 20: 99.8% (99.3 to 99.9), fund failure 3.1%; x 25: 95.6% (94.1 to 96.7), fund failure 3.4%; x 30: 91.1% (89.2 to 92.7), fund failure 4.7%; x 38.5: 75.0% (72.2 to 77.6), fund failure 11.7%; x 40: 72.1% (69.2 to 74.8), fund failure 13.6%

**credited, MC_0/GDP_0 63.6%, situation a**: x 10: 99.1% (98.3 to 99.5), fund failure 21.6%; x 15: 82.9% (80.4 to 85.1), fund failure 30.5%; x 16.3: 78.9% (76.3 to 81.3), fund failure 32.3%; x 16.9: 70.1% (67.2 to 72.9), fund failure 39.9%; x 20: 53.6% (50.5 to 56.7), fund failure 52.9%

**credited, MC_0/GDP_0 63.6%, situation b**: x 10: 100.0% (99.6 to 100.0), fund failure 3.1%; x 15: 100.0% (99.6 to 100.0), fund failure 3.1%; x 20: 99.8% (99.3 to 99.9), fund failure 3.2%; x 25: 94.8% (93.2 to 96.0), fund failure 3.7%; x 30: 88.6% (86.5 to 90.4), fund failure 5.2%; x 36.5: 74.5% (71.7 to 77.1), fund failure 11.5%; x 36.8: 74.3% (71.5 to 76.9), fund failure 11.7%; x 40: 68.5% (65.6 to 71.3), fund failure 15.2%

**credited, MC_0/GDP_0 175.3%, situation a**: x 10: 99.1% (98.3 to 99.5), fund failure 21.4%; x 15: 85.0% (82.7 to 87.1), fund failure 29.0%; x 16.4: 81.3% (78.8 to 83.6), fund failure 31.0%; x 16.7: 72.5% (69.7 to 75.2), fund failure 37.8%; x 20: 55.3% (52.2 to 58.4), fund failure 51.4%

**credited, MC_0/GDP_0 175.3%, situation b**: x 10: 100.0% (99.6 to 100.0), fund failure 3.1%; x 15: 100.0% (99.6 to 100.0), fund failure 3.1%; x 20: 99.8% (99.3 to 99.9), fund failure 3.2%; x 25: 95.4% (93.9 to 96.5), fund failure 3.6%; x 30: 90.3% (88.3 to 92.0), fund failure 4.8%; x 37.6: 74.6% (71.8 to 77.2), fund failure 12.2%; x 37.8: 74.5% (71.7 to 77.1), fund failure 12.3%; x 40: 70.6% (67.7 to 73.3), fund failure 14.1%

**credited, s_in 41.2% (smaller net), situation a**: x 10: 99.1% (98.3 to 99.5), fund failure 21.6%; x 15: 83.0% (80.5 to 85.2), fund failure 30.4%; x 16.4: 78.9% (76.3 to 81.3), fund failure 32.3%; x 17: 70.1% (67.2 to 72.9), fund failure 40.0%; x 20: 53.7% (50.6 to 56.8), fund failure 52.8%

**credited, s_in 41.2% (smaller net), situation b**: x 10: 100.0% (99.6 to 100.0), fund failure 3.1%; x 15: 100.0% (99.6 to 100.0), fund failure 3.1%; x 20: 99.8% (99.3 to 99.9), fund failure 3.2%; x 25: 94.9% (93.4 to 96.1), fund failure 3.6%; x 30: 88.8% (86.7 to 90.6), fund failure 5.2%; x 36.5: 74.6% (71.8 to 77.2), fund failure 11.7%; x 36.7: 74.5% (71.7 to 77.1), fund failure 11.7%; x 40: 68.2% (65.2 to 71.0), fund failure 15.1%

**credited, s_in 11.6% (larger net), situation a**: x 10: 99.1% (98.3 to 99.5), fund failure 21.5%; x 15: 83.6% (81.2 to 85.8), fund failure 30.0%; x 16.4: 80.3% (77.7 to 82.6), fund failure 31.8%; x 17.1: 71.0% (68.1 to 73.7), fund failure 39.8%; x 20: 53.9% (50.8 to 57.0), fund failure 52.5%

**credited, s_in 11.6% (larger net), situation b**: x 10: 100.0% (99.6 to 100.0), fund failure 3.1%; x 15: 100.0% (99.6 to 100.0), fund failure 3.1%; x 20: 99.8% (99.3 to 99.9), fund failure 3.2%; x 25: 95.2% (93.7 to 96.4), fund failure 3.5%; x 30: 89.2% (87.1 to 91.0), fund failure 4.9%; x 36.8: 74.5% (71.7 to 77.1), fund failure 12.2%; x 37.1: 74.4% (71.6 to 77.0), fund failure 12.2%; x 40: 69.1% (66.2 to 71.9), fund failure 15.0%

**low corner (tau 4%, MC 63.6%, s_in 41.2%: smallest net levy), situation a**: x 10: 99.0% (98.2 to 99.5), fund failure 21.6%; x 15: 82.6% (80.1 to 84.8), fund failure 30.5%; x 16.3: 78.8% (76.2 to 81.2), fund failure 32.3%; x 16.9: 70.0% (67.1 to 72.8), fund failure 40.3%; x 20: 53.4% (50.3 to 56.5), fund failure 53.4%

**low corner (tau 4%, MC 63.6%, s_in 41.2%: smallest net levy), situation b**: x 10: 100.0% (99.6 to 100.0), fund failure 3.1%; x 15: 100.0% (99.6 to 100.0), fund failure 3.1%; x 20: 99.8% (99.3 to 99.9), fund failure 3.2%; x 25: 94.8% (93.2 to 96.0), fund failure 3.7%; x 30: 88.7% (86.6 to 90.5), fund failure 5.2%; x 36.4: 74.5% (71.7 to 77.1), fund failure 11.5%; x 36.7: 74.3% (71.5 to 76.9), fund failure 11.7%; x 40: 68.4% (65.5 to 71.2), fund failure 15.4%

**high corner (tau 15%, MC 175.3%, s_in 11.6%: largest net levy), situation a**: x 10: 99.7% (99.1 to 99.9), fund failure 20.2%; x 15: 93.3% (91.6 to 94.7), fund failure 23.1%; x 18.6: 79.9% (77.3 to 82.3), fund failure 31.7%; x 19.2: 79.4% (76.8 to 81.8), fund failure 31.9%; x 20: 67.9% (64.9 to 70.7), fund failure 40.3%

**high corner (tau 15%, MC 175.3%, s_in 11.6%: largest net levy), situation b**: x 10: 100.0% (99.6 to 100.0), fund failure 3.0%; x 15: 100.0% (99.6 to 100.0), fund failure 3.0%; x 20: 99.9% (99.4 to 100.0), fund failure 3.0%; x 25: 96.7% (95.4 to 97.6), fund failure 3.2%; x 30: 93.3% (91.6 to 94.7), fund failure 3.9%; x 40: 76.7% (74.0 to 79.2), fund failure 11.2%; x 41.3: 75.2% (72.4 to 77.8), fund failure 11.6%; x 41.5: 75.0% (72.2 to 77.6), fund failure 11.7%; x 60: 51.1% (48.0 to 54.2), fund failure 27.4%

**no levy, situation a**: x 10: 98.7% (97.8 to 99.2), fund failure 21.6%; x 15: 81.6% (79.1 to 83.9), fund failure 31.4%; x 16.1: 78.1% (75.4 to 80.6), fund failure 33.4%; x 16.6: 77.6% (74.9 to 80.1), fund failure 33.5%; x 20: 51.4% (48.3 to 54.5), fund failure 54.0%

**no levy, situation b**: x 10: 100.0% (99.6 to 100.0), fund failure 3.1%; x 15: 100.0% (99.6 to 100.0), fund failure 3.1%; x 20: 99.8% (99.3 to 99.9), fund failure 3.2%; x 25: 94.3% (92.7 to 95.6), fund failure 3.9%; x 30: 88.6% (86.5 to 90.4), fund failure 5.3%; x 35.9: 74.7% (71.9 to 77.3), fund failure 11.7%; x 36.4: 73.9% (71.1 to 76.5), fund failure 11.9%; x 40: 67.4% (64.4 to 70.2), fund failure 15.7%

