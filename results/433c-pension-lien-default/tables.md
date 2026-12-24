# 433c S1: why the assessed gain tax falls with the pension-gain lien on

Cells: situation a, x 10, productivity none, 1000 paths, seed 20261118, switch `pension_gain_lien` off and on, the payment threshold index gdp_pc and none (held in pounds). Billions of pounds a year, mean over paths, years 91 to 100 unless said. Smoke run: False.

**Early check (425c, off, gdp_pc, none):** assessed 699.1 (425c 699.1), charged to no route 294.0 (294.0), breach 22.7% (22.7).

## index gdp_pc: assessed 699.1 off, 625.1 on (-10.6%)

### 1. Where the drop is (all lines, the lines with no units on any route, the rest)

| group | assessed off | assessed on | change | refunds off | refunds on | positive delta off | on | effective rate off | on | wealth read by assess off | on | tax carried to the lien (on) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all lines | 699.1 | 625.1 | -10.6% | 204.6 | 192.4 | 3,197.1 | 3,109.3 | 0.219 | 0.201 | 85,639.9 | 81,532.8 | 225.3 |
| no units (unit-free) | 294.0 | 219.9 | -25.2% | 84.2 | 71.9 | 690.6 | 602.1 | 0.426 | 0.365 | 18,441.5 | 14,332.3 | 219.9 |
| units on a route | 405.1 | 405.2 | +0.0% | 120.4 | 120.5 | 2,506.5 | 2,507.2 | 0.162 | 0.162 | 67,198.3 | 67,200.5 | 5.5 |

### 2. The unit-free lines: the drop is a smaller base and a lower rate

assessed = effective rate x positive delta. The change in assessed splits exactly into the rate off times the change in delta (the base) and the delta on times the change in rate.

| | billions | share of the drop |
|---|---|---|
| change in assessed, unit-free lines | -74.1 | 100% |
| of which base: rate off x change in positive delta | -37.7 | 51% |
| of which rate: delta on x change in effective rate | -36.4 | 49% |
| the units-on-a-route lines, change in assessed | 0.1 | (not part of the drop) |

### 3. By wealth line, the unit-free group

| line | wealth off | wealth on | change | assessed off | on | change | effective rate off | on | carried to the lien |
|---|---|---|---|---|---|---|---|---|---|
| D4 | 17.5 | 17.1 | -1.8% | 0.1 | 0.1 | -0.6% | 0.171 | 0.170 | 0.1 |
| D5 | 170.2 | 152.2 | -10.6% | 2.1 | 1.8 | -10.3% | 0.303 | 0.282 | 1.8 |
| D6 | 179.1 | 158.8 | -11.4% | 2.3 | 2.1 | -10.7% | 0.330 | 0.306 | 2.1 |
| D7 | 569.1 | 478.9 | -15.8% | 7.7 | 6.2 | -18.8% | 0.369 | 0.329 | 6.2 |
| D8 | 1,799.3 | 1,452.1 | -19.3% | 26.7 | 20.9 | -21.7% | 0.398 | 0.348 | 20.9 |
| D9 | 6,311.1 | 4,990.0 | -20.9% | 93.7 | 70.7 | -24.6% | 0.397 | 0.340 | 70.7 |
| D10a | 7,133.6 | 5,511.7 | -22.7% | 113.0 | 83.6 | -26.0% | 0.423 | 0.361 | 83.6 |
| D10b | 2,261.8 | 1,571.5 | -30.5% | 48.4 | 34.4 | -28.9% | 0.569 | 0.490 | 34.4 |
| RL3 | 0.0 | 0.0 | -5.0% | 0.0 | 0.0 | -1.8% | 0.731 | 0.724 | 0.0 |

### 4. Over the years, the unit-free group (decades; wealth is the mean of the decade)

| years | wealth off | wealth on | gap (on - off) | tax carried in the decade (on) | carried since year 1 (on) | assessed off | on | change |
|---|---|---|---|---|---|---|---|---|
| 1 to 10 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | +nan% |
| 11 to 20 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | +nan% |
| 21 to 30 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | +nan% |
| 31 to 40 | 10.2 | 9.9 | -0.3 | 0.2 | 1.8 | 0.2 | 0.2 | -2.2% |
| 41 to 50 | 102.2 | 94.4 | -7.8 | 1.6 | 17.4 | 1.7 | 1.6 | -6.0% |
| 51 to 60 | 391.4 | 349.5 | -41.9 | 6.1 | 78.6 | 6.7 | 6.1 | -8.6% |
| 61 to 70 | 1,426.6 | 1,230.6 | -196.0 | 26.3 | 341.7 | 30.4 | 26.3 | -13.5% |
| 71 to 80 | 4,183.5 | 3,509.4 | -674.1 | 61.2 | 953.3 | 71.9 | 61.2 | -14.9% |
| 81 to 90 | 9,673.1 | 7,891.1 | -1,782.0 | 128.4 | 2,237.6 | 157.3 | 128.4 | -18.4% |
| 91 to 100 | 18,441.5 | 14,332.3 | -4,109.2 | 219.9 | 4,436.2 | 294.0 | 219.9 | -25.2% |
| 101 to 110 | 31,275.6 | 22,866.2 | -8,409.4 | 387.9 | 8,315.1 | 555.9 | 387.9 | -30.2% |
| 111 to 120 | 50,707.0 | 34,563.5 | -16,143.5 | 548.1 | 13,796.5 | 900.8 | 548.1 | -39.1% |
| 121 to 130 | 76,692.5 | 48,992.0 | -27,700.4 | 727.0 | 21,066.3 | 1,344.4 | 727.0 | -45.9% |
| 131 to 140 | 112,161.3 | 67,347.2 | -44,814.1 | 1,001.2 | 31,078.5 | 1,974.9 | 1,001.2 | -49.3% |
| 141 to 150 | 163,059.5 | 91,771.7 | -71,287.8 | 1,410.1 | 45,179.2 | 3,133.3 | 1,410.1 | -55.0% |
| 151 to 160 | 230,891.8 | 120,710.0 | -110,181.8 | 1,795.8 | 63,137.6 | 4,519.8 | 1,795.8 | -60.3% |
| 161 to 170 | 318,810.4 | 154,283.9 | -164,526.5 | 2,224.4 | 85,381.2 | 6,061.4 | 2,224.4 | -63.3% |
| 171 to 180 | 442,725.0 | 196,650.6 | -246,074.4 | 3,139.3 | 116,773.9 | 10,069.8 | 3,139.3 | -68.8% |
| 181 to 190 | 607,831.5 | 246,312.7 | -361,518.8 | 3,582.6 | 152,599.8 | 13,106.1 | 3,582.6 | -72.7% |
| 191 to 200 | 826,965.4 | 305,157.8 | -521,807.6 | 4,475.6 | 197,356.1 | 18,132.8 | 4,475.6 | -75.3% |
| 201 to 210 | 1,123,383.2 | 379,782.6 | -743,600.6 | 5,957.5 | 256,931.3 | 27,436.1 | 5,957.5 | -78.3% |
| 211 to 220 | 1,516,721.2 | 465,203.4 | -1,051,517.8 | 6,908.5 | 326,016.8 | 37,019.7 | 6,908.5 | -81.3% |
| 221 to 230 | 1,990,436.0 | 554,273.8 | -1,436,162.1 | 7,786.2 | 403,878.6 | 46,944.6 | 7,786.2 | -83.4% |
| 231 to 240 | 2,681,998.8 | 677,663.8 | -2,004,335.0 | 9,903.8 | 502,916.4 | 69,868.9 | 9,903.8 | -85.8% |
| 241 to 250 | 3,505,985.8 | 805,458.6 | -2,700,527.2 | 10,877.3 | 611,688.9 | 85,070.6 | 10,877.3 | -87.2% |
| 251 to 260 | 4,542,671.0 | 950,280.8 | -3,592,390.2 | 13,308.9 | 744,777.4 | 116,896.5 | 13,308.9 | -88.6% |
| 261 to 270 | 5,980,002.0 | 1,123,977.6 | -4,856,024.4 | 15,337.4 | 898,151.4 | 158,164.9 | 15,337.4 | -90.3% |
| 271 to 280 | 7,926,120.0 | 1,347,298.2 | -6,578,821.8 | 18,754.2 | 1,085,693.8 | 210,629.5 | 18,754.2 | -91.1% |
| 281 to 290 | 10,198,744.2 | 1,590,076.3 | -8,608,667.8 | 22,085.7 | 1,306,551.2 | 278,900.7 | 22,085.7 | -92.1% |
| 291 to 300 | 13,687,911.5 | 1,904,975.6 | -11,782,935.9 | 26,245.2 | 1,569,003.3 | 385,213.9 | 26,245.2 | -93.2% |

The gap in wealth read by assess is what the lien nets from the pension: `carry` sets `book.pen = book.pen - ex` and the next assessment takes the netted pension as the basis. The carried column accumulates the tax before settlements; the lien is paid down at deaths, so the gap grows by less than the cumulated tax.

### 5. No double count, no lost line

- Tax assessed less carried, unit-free lines, on: 0.0 (zero means every pound assessed on a unit-free line is carried once to the lien).
- Refunds assessed (the negative part of the assessment), all lines: 204.6 off, 192.4 on; unit-free 84.2 off, 71.9 on. A basis that was not netted would show a refund on the lien in the on cell.
- Lines holding units on a route: assessed 405.1 off, 405.2 on (their tax is not touched by the switch).

### 6. Reconciliation: the wealth gap against the ledger and the tax carried, by wealth line (all lines)

Billions of pounds. Gap = wealth read by assess, on minus off, mean of years 91 to 100. Netted at the open = the kernel part PK of the lien at the close of the year before, mean of years 90 to 99 (what the assessment nets from the pension). Ledger = PL. Cumulated to year 100: carried = the pension taken off by `carry`; new, accrued, settled (of which drawn from the pension), written off are the ledger flows. Check = new + accrued - settled - written off - balance at year 100 (must be 0). Remainder = gap + netted at the open (zero if the gap were only the netting); after draws = remainder + the pension drawn at settlement, cumulated to each year of the band and averaged (the same timing as the gap; undiscounted, so a lower bound on the effect of the draws on a growing pension).

| line | gap | netted at the open (PK) | ledger PL at the open | PL at year 100 | carried since year 1 | ledger new | accrued | settled | of which drawn from the pension | written off | check | remainder | remainder after draws (timing of the gap) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D2 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.1 | 0.1 |
| D3 | 0.3 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.3 | 0.3 |
| D4 | 0.1 | 0.5 | 0.5 | 1.2 | 1.2 | 1.2 | 0.1 | 0.1 | 0.1 | 0.0 | 0.0 | 0.6 | 0.6 |
| D5 | -17.6 | 15.8 | 15.8 | 27.6 | 28.7 | 28.7 | 5.0 | 6.1 | 6.1 | 0.0 | -0.0 | -1.7 | 1.9 |
| D6 | -20.0 | 18.4 | 18.4 | 31.3 | 32.4 | 32.4 | 5.7 | 6.8 | 6.8 | 0.0 | -0.0 | -1.6 | 2.3 |
| D7 | -89.6 | 65.2 | 65.2 | 96.4 | 115.3 | 115.3 | 23.1 | 41.9 | 41.9 | 0.0 | 0.0 | -24.4 | 1.8 |
| D8 | -347.2 | 238.2 | 238.2 | 332.8 | 410.6 | 410.6 | 84.5 | 162.2 | 162.2 | 0.0 | 0.0 | -109.0 | -3.9 |
| D9 | -1,321.1 | 867.9 | 867.9 | 1,157.8 | 1,471.5 | 1,471.5 | 316.0 | 629.7 | 629.6 | 0.0 | -0.0 | -453.2 | -33.6 |
| D10a | -1,621.9 | 1,054.7 | 1,054.7 | 1,387.3 | 1,786.0 | 1,786.0 | 389.2 | 787.9 | 787.8 | 0.0 | 0.0 | -567.2 | -36.2 |
| D10b | -690.2 | 462.3 | 462.3 | 586.9 | 759.9 | 759.9 | 170.2 | 343.2 | 343.2 | 0.0 | 0.0 | -227.9 | -2.0 |
| RL3 | -0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| all lines | -4,107.1 | 2,723.0 | 2,723.0 | 3,621.3 | 4,605.4 | 4,605.4 | 993.8 | 1,977.8 | 1,977.7 | 0.0 | 0.0 | -1,384.1 | -68.6 |

Reading: the gap should track the lien netted at the open (the code carries the real pension whole and takes PK off it, PL and PK at the same deferral rate). What is left is the remainder; the last column removes the part of it that is the pension drawn at settlement (the state collects up to the pension, so the pension is smaller for good in the on cell while PK is cleared).

## threshold held in pounds: assessed 1,278.2 off, 1,012.7 on (-20.8%)

### 1. Where the drop is (all lines, the lines with no units on any route, the rest)

| group | assessed off | assessed on | change | refunds off | refunds on | positive delta off | on | effective rate off | on | wealth read by assess off | on | tax carried to the lien (on) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all lines | 1,278.2 | 1,012.7 | -20.8% | 410.7 | 362.9 | 2,797.6 | 2,521.5 | 0.457 | 0.402 | 73,562.8 | 61,336.6 | 554.2 |
| no units (unit-free) | 810.5 | 544.0 | -32.9% | 257.6 | 209.5 | 1,291.9 | 1,012.3 | 0.627 | 0.537 | 33,887.1 | 21,635.4 | 544.0 |
| units on a route | 467.7 | 468.8 | +0.2% | 153.1 | 153.4 | 1,505.8 | 1,509.2 | 0.311 | 0.311 | 39,675.8 | 39,701.2 | 10.2 |

### 2. The unit-free lines: the drop is a smaller base and a lower rate

assessed = effective rate x positive delta. The change in assessed splits exactly into the rate off times the change in delta (the base) and the delta on times the change in rate.

| | billions | share of the drop |
|---|---|---|
| change in assessed, unit-free lines | -266.6 | 100% |
| of which base: rate off x change in positive delta | -175.4 | 66% |
| of which rate: delta on x change in effective rate | -91.1 | 34% |
| the units-on-a-route lines, change in assessed | 1.0 | (not part of the drop) |

### 3. By wealth line, the unit-free group

| line | wealth off | wealth on | change | assessed off | on | change | effective rate off | on | carried to the lien |
|---|---|---|---|---|---|---|---|---|---|
| D3 | 15.0 | 14.3 | -4.5% | 0.1 | 0.1 | -0.6% | 0.312 | 0.306 | 0.1 |
| D4 | 113.0 | 98.4 | -12.9% | 1.8 | 1.6 | -9.7% | 0.444 | 0.413 | 1.6 |
| D5 | 603.7 | 480.2 | -20.5% | 11.1 | 9.0 | -18.9% | 0.504 | 0.450 | 9.0 |
| D6 | 634.2 | 498.0 | -21.5% | 12.2 | 9.8 | -19.5% | 0.531 | 0.476 | 9.8 |
| D7 | 1,650.4 | 1,235.6 | -25.1% | 34.7 | 27.0 | -22.3% | 0.562 | 0.498 | 27.0 |
| D8 | 4,603.3 | 3,241.7 | -29.6% | 102.4 | 75.1 | -26.6% | 0.589 | 0.515 | 75.1 |
| D9 | 10,815.5 | 6,865.1 | -36.5% | 254.4 | 168.2 | -33.9% | 0.617 | 0.525 | 168.2 |
| D10a | 12,033.3 | 7,394.4 | -38.6% | 295.3 | 192.0 | -35.0% | 0.639 | 0.544 | 192.0 |
| D10b | 3,418.6 | 1,807.6 | -47.1% | 98.5 | 61.1 | -37.9% | 0.744 | 0.652 | 61.1 |
| RL3 | 0.1 | 0.1 | -6.5% | 0.0 | 0.0 | -1.4% | 0.812 | 0.808 | 0.0 |
| RL2 | 0.0 | 0.0 | -5.8% | 0.0 | 0.0 | +1.3% | 0.876 | 0.878 | 0.0 |

### 4. Over the years, the unit-free group (decades; wealth is the mean of the decade)

| years | wealth off | wealth on | gap (on - off) | tax carried in the decade (on) | carried since year 1 (on) | assessed off | on | change |
|---|---|---|---|---|---|---|---|---|
| 1 to 10 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | +nan% |
| 11 to 20 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | +nan% |
| 21 to 30 | 1.4 | 1.3 | -0.0 | 0.0 | 0.2 | 0.0 | 0.0 | -0.6% |
| 31 to 40 | 31.0 | 29.0 | -2.0 | 0.7 | 7.7 | 0.8 | 0.7 | -5.2% |
| 41 to 50 | 223.6 | 199.0 | -24.5 | 4.5 | 53.1 | 4.9 | 4.5 | -7.5% |
| 51 to 60 | 1,058.3 | 920.2 | -138.1 | 21.8 | 270.6 | 24.0 | 21.8 | -9.5% |
| 61 to 70 | 3,811.1 | 3,139.7 | -671.4 | 85.6 | 1,126.5 | 99.5 | 85.6 | -13.9% |
| 71 to 80 | 9,895.0 | 7,637.5 | -2,257.4 | 198.4 | 3,110.2 | 239.7 | 198.4 | -17.3% |
| 81 to 90 | 19,793.1 | 14,031.8 | -5,761.3 | 366.3 | 6,773.3 | 481.1 | 366.3 | -23.9% |
| 91 to 100 | 33,887.1 | 21,635.4 | -12,251.7 | 544.0 | 12,212.8 | 810.5 | 544.0 | -32.9% |
| 101 to 110 | 52,585.0 | 29,478.4 | -23,106.6 | 849.4 | 20,707.3 | 1,430.9 | 849.4 | -40.6% |
| 111 to 120 | 78,432.5 | 37,535.0 | -40,897.5 | 1,068.3 | 31,390.5 | 2,166.5 | 1,068.3 | -50.7% |
| 121 to 130 | 110,564.2 | 44,817.5 | -65,746.6 | 1,273.5 | 44,125.3 | 3,093.6 | 1,273.5 | -58.8% |
| 131 to 140 | 152,178.5 | 51,448.7 | -100,729.8 | 1,550.6 | 59,631.3 | 4,412.3 | 1,550.6 | -64.9% |
| 141 to 150 | 210,088.5 | 58,319.6 | -151,768.9 | 1,862.2 | 78,253.3 | 6,532.1 | 1,862.2 | -71.5% |
| 151 to 160 | 284,892.1 | 63,482.2 | -221,409.9 | 2,019.5 | 98,448.1 | 8,903.6 | 2,019.5 | -77.3% |
| 161 to 170 | 380,130.2 | 66,838.1 | -313,292.1 | 2,190.7 | 120,355.5 | 11,654.6 | 2,190.7 | -81.2% |
| 171 to 180 | 511,293.4 | 69,239.6 | -442,053.8 | 2,528.9 | 145,644.0 | 17,596.7 | 2,528.9 | -85.6% |
| 181 to 190 | 682,530.1 | 69,543.5 | -612,986.6 | 2,501.9 | 170,662.9 | 22,280.0 | 2,501.9 | -88.8% |
| 191 to 200 | 908,256.4 | 68,184.1 | -840,072.3 | 2,560.1 | 196,264.3 | 29,776.9 | 2,560.1 | -91.4% |
| 201 to 210 | 1,211,707.3 | 67,000.8 | -1,144,706.5 | 2,834.3 | 224,607.5 | 42,719.7 | 2,834.3 | -93.4% |
| 211 to 220 | 1,610,415.1 | 65,988.1 | -1,544,427.0 | 2,755.9 | 252,166.6 | 55,413.3 | 2,755.9 | -95.0% |
| 221 to 230 | 2,090,731.1 | 63,600.1 | -2,027,131.0 | 2,680.3 | 278,970.0 | 69,794.7 | 2,680.3 | -96.2% |
| 231 to 240 | 2,792,961.7 | 64,430.4 | -2,728,531.3 | 2,932.0 | 308,290.5 | 98,778.8 | 2,932.0 | -97.0% |
| 241 to 250 | 3,626,519.9 | 66,865.0 | -3,559,654.8 | 2,945.2 | 337,742.5 | 118,641.2 | 2,945.2 | -97.5% |
| 251 to 260 | 4,672,189.7 | 70,184.5 | -4,602,005.2 | 3,363.4 | 371,376.5 | 158,757.0 | 3,363.4 | -97.9% |
| 261 to 270 | 6,121,922.8 | 74,029.8 | -6,047,893.0 | 3,474.0 | 406,116.0 | 208,647.0 | 3,474.0 | -98.3% |
| 271 to 280 | 8,082,092.2 | 79,418.5 | -8,002,673.7 | 3,996.3 | 446,079.5 | 273,573.7 | 3,996.3 | -98.5% |
| 281 to 290 | 10,371,730.5 | 84,060.7 | -10,287,669.8 | 4,368.8 | 489,767.5 | 354,884.9 | 4,368.8 | -98.8% |
| 291 to 300 | 13,869,540.0 | 90,029.8 | -13,779,510.2 | 4,637.1 | 536,138.3 | 476,485.4 | 4,637.1 | -99.0% |

The gap in wealth read by assess is what the lien nets from the pension: `carry` sets `book.pen = book.pen - ex` and the next assessment takes the netted pension as the basis. The carried column accumulates the tax before settlements; the lien is paid down at deaths, so the gap grows by less than the cumulated tax.

### 5. No double count, no lost line

- Tax assessed less carried, unit-free lines, on: 0.0 (zero means every pound assessed on a unit-free line is carried once to the lien).
- Refunds assessed (the negative part of the assessment), all lines: 410.7 off, 362.9 on; unit-free 257.6 off, 209.5 on. A basis that was not netted would show a refund on the lien in the on cell.
- Lines holding units on a route: assessed 467.7 off, 468.8 on (their tax is not touched by the switch).

### 6. Reconciliation: the wealth gap against the ledger and the tax carried, by wealth line (all lines)

Billions of pounds. Gap = wealth read by assess, on minus off, mean of years 91 to 100. Netted at the open = the kernel part PK of the lien at the close of the year before, mean of years 90 to 99 (what the assessment nets from the pension). Ledger = PL. Cumulated to year 100: carried = the pension taken off by `carry`; new, accrued, settled (of which drawn from the pension), written off are the ledger flows. Check = new + accrued - settled - written off - balance at year 100 (must be 0). Remainder = gap + netted at the open (zero if the gap were only the netting); after draws = remainder + the pension drawn at settlement, cumulated to each year of the band and averaged (the same timing as the gap; undiscounted, so a lower bound on the effect of the draws on a growing pension).

| line | gap | netted at the open (PK) | ledger PL at the open | PL at year 100 | carried since year 1 | ledger new | accrued | settled | of which drawn from the pension | written off | check | remainder | remainder after draws (timing of the gap) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| D2 | 0.4 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.4 | 0.4 |
| D3 | 0.4 | 0.9 | 0.9 | 2.0 | 2.0 | 2.0 | 0.2 | 0.2 | 0.2 | 0.0 | 0.0 | 1.3 | 1.4 |
| D4 | -13.5 | 14.4 | 14.4 | 25.0 | 25.1 | 25.1 | 4.3 | 4.4 | 4.4 | 0.0 | -0.0 | 0.9 | 3.3 |
| D5 | -121.5 | 95.6 | 95.6 | 143.7 | 162.6 | 162.6 | 31.8 | 50.7 | 50.7 | 0.0 | -0.0 | -25.9 | 5.8 |
| D6 | -133.8 | 104.7 | 104.7 | 157.2 | 178.1 | 178.1 | 35.2 | 56.1 | 56.1 | 0.0 | 0.0 | -29.0 | 6.4 |
| D7 | -413.3 | 298.2 | 298.2 | 431.8 | 511.9 | 511.9 | 102.0 | 182.1 | 182.1 | 0.0 | -0.0 | -115.1 | 3.5 |
| D8 | -1,360.0 | 928.4 | 928.4 | 1,243.8 | 1,542.9 | 1,542.9 | 329.7 | 628.8 | 628.8 | 0.0 | -0.0 | -431.6 | -19.4 |
| D9 | -3,942.1 | 2,293.5 | 2,293.5 | 2,794.9 | 3,969.8 | 3,969.8 | 918.7 | 2,093.6 | 2,093.3 | 0.0 | -0.0 | -1,648.6 | -194.9 |
| D10a | -4,631.6 | 2,652.1 | 2,652.1 | 3,201.3 | 4,618.8 | 4,618.8 | 1,083.0 | 2,500.5 | 2,500.2 | 0.0 | -0.0 | -1,979.5 | -228.8 |
| D10b | -1,611.3 | 900.6 | 900.6 | 1,035.7 | 1,566.3 | 1,566.3 | 379.6 | 910.1 | 910.0 | 0.1 | 0.0 | -710.7 | -71.5 |
| RL3 | -0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | -0.0 | 0.0 | 0.0 |
| all lines | -12,226.2 | 7,288.5 | 7,288.5 | 9,035.5 | 12,577.6 | 12,577.6 | 2,884.5 | 6,426.5 | 6,425.7 | 0.1 | -0.0 | -4,937.7 | -493.8 |

Reading: the gap should track the lien netted at the open (the code carries the real pension whole and takes PK off it, PL and PK at the same deferral rate). What is left is the remainder; the last column removes the part of it that is the pension drawn at settlement (the state collects up to the pension, so the pension is smaller for good in the on cell while PK is cleared).

