# 510c hand cases

`hand.py`. **What the holder ends with, GBP m**: shares at the true price, plus units, plus what was spent or given. Higher is better for the holder. Tax in shares; W_min 0.1500.

| case | end-point: today's refunds | end-point: units, cap at receipt | end-point: units, lower, sold after 3y | end-point: units, lower, never sold | area: today's refunds | area: units, cap at receipt | area: units, lower, sold after 3y | area: units, lower, never sold | today: CGT on sale | comparator: 1% a year on wealth |
|---|---|---|---|---|---|---|---|---|---|---|
| one jump 10 to 20, declared yearly | 12.2 | 12.2 | 12.2 | 12.2 | 12.6 | 12.6 | 12.6 | 12.6 | 20 | 19 |
| one jump 10 to 20, old value held 5 years | 12.2 | 12.2 | 12.2 | 12.2 | 12.6 | 12.6 | 12.6 | 12.6 | 20 | 19 |
| steady rise 10 to 20, declared yearly | 12.3 | 12.3 | 12.3 | 12.3 | 12.4 | 12.4 | 12.4 | 12.4 | 20 | 19 |
| steady rise 10 to 20, old value held | 12.2 | 12.2 | 12.2 | 12.2 | 12.6 | 12.6 | 12.6 | 12.6 | 20 | 19 |
| rise 10 to 20, back to 15 | 11.3 | 11.3 | 11.3 | 11.3 | 11.4 | 11.4 | 11.4 | 11.4 | 15 | 14.1 |
| round trip 10, 100, 10 | 9.13 | 9.13 | 9.13 | 9.13 | 10 | 18.1 | 10 | 10 | 10 | 9.8 |
| round trip 10, 100, 2 | 2 | 2.67 | 2 | 2 | 2 | 16.6 | 2 | 2 | 2 | 1.96 |
| before a fall 5, 15, 15, 5: honest | 4.53 | 4.53 | 4.53 | 4.53 | 5 | 5.86 | 5 | 5 | 5 | 4.85 |
| &nbsp;&nbsp;declares double the year before | 3.96 | 3.96 | 3.96 | 3.96 | 5 | 6.85 | 5 | 5 | 5 | 4.85 |
| &nbsp;&nbsp;sells half in year 2: honest | 6.45 | 6.45 | 6.45 | 6.45 | 7.24 | 7.24 | 7.24 | 7.24 | 8.8 | 9.75 |
| &nbsp;&nbsp;sells half, declares double on the rest | 6.03 | 6.03 | 6.03 | 6.03 | 6.79 | 7.83 | 6.79 | 6.79 | 8.8 | 9.75 |
| &nbsp;&nbsp;spends or gives half in year 2: honest | 6.93 | 6.93 | 6.93 | 6.93 | 7.77 | 8.59 | 7.77 | 7.77 | 8.8 | 9.85 |
| &nbsp;&nbsp;spends or gives half, declares double | 6.67 | 6.67 | 6.67 | 6.67 | 7.77 | 9.11 | 7.77 | 7.77 | 8.8 | 9.85 |
| top holder 100 to 200, keeps | 111 | 111 | 111 | 111 | 112 | 112 | 112 | 112 | 200 | 196 |
| top holder 100 to 200, sells | 111 | 111 | 111 | 111 | 112 | 112 | 112 | 112 | 176 | 196 |
| top holder 100 to 200, dies holding | 14 | 14 | 14 | 14 | 21.6 | 21.6 | 21.6 | 21.6 | 200 | 196 |

## Passed to the heir if the holder dies at the end, GBP m

WDT: the heir is taxed on the receipt. Today: no capital gains tax at death, then inheritance tax on the estate. Spent or given amounts are counted whole.

| case | end-point: today's refunds | end-point: units, cap at receipt | end-point: units, lower, sold after 3y | end-point: units, lower, never sold | area: today's refunds | area: units, cap at receipt | area: units, lower, sold after 3y | area: units, lower, never sold | today, no business relief | today, business relief |
|---|---|---|---|---|---|---|---|---|---|---|
| one jump 10 to 20, declared yearly | 3.52 | 3.52 | 3.52 | 3.52 | 5.89 | 5.89 | 5.89 | 5.89 | 12.1 | 16.6 |
| one jump 10 to 20, old value held 5 years | 3.52 | 3.52 | 3.52 | 3.52 | 5.89 | 5.89 | 5.89 | 5.89 | 12.1 | 16.6 |
| steady rise 10 to 20, declared yearly | 3.53 | 3.53 | 3.53 | 3.53 | 5.82 | 5.82 | 5.82 | 5.82 | 12.1 | 16.6 |
| steady rise 10 to 20, old value held | 3.52 | 3.52 | 3.52 | 3.52 | 5.89 | 5.89 | 5.89 | 5.89 | 12.1 | 16.6 |
| rise 10 to 20, back to 15 | 3.38 | 3.38 | 3.38 | 3.38 | 5.54 | 5.54 | 5.54 | 5.54 | 9.13 | 12.6 |
| round trip 10, 100, 10 | 3.06 | 3.06 | 3.06 | 3.06 | 5.1 | 7.29 | 5.1 | 5.1 | 6.13 | 8.63 |
| round trip 10, 100, 2 | 1.31 | 1.58 | 1.31 | 1.31 | 1.6 | 6.94 | 1.6 | 1.6 | 1.33 | 2 |
| before a fall 5, 15, 15, 5: honest | 2.15 | 2.15 | 2.15 | 2.15 | 3.22 | 3.59 | 3.22 | 3.22 | 3.13 | 4.63 |
| &nbsp;&nbsp;declares double the year before | 2 | 2 | 2 | 2 | 3.22 | 4 | 3.22 | 3.22 | 3.13 | 4.63 |
| &nbsp;&nbsp;sells half in year 2: honest | 2.58 | 2.58 | 2.58 | 2.58 | 4.14 | 4.14 | 4.14 | 4.14 | 5.41 | 7.67 |
| &nbsp;&nbsp;sells half, declares double on the rest | 2.49 | 2.49 | 2.49 | 2.49 | 3.97 | 4.36 | 3.97 | 3.97 | 5.41 | 7.67 |
| &nbsp;&nbsp;spends or gives half in year 2: honest | 5.54 | 5.54 | 5.54 | 5.54 | 6.7 | 7.11 | 6.7 | 6.7 | 5.41 | 7.67 |
| &nbsp;&nbsp;spends or gives half, declares double | 5.45 | 5.45 | 5.45 | 5.45 | 6.7 | 7.35 | 6.7 | 6.7 | 5.41 | 7.67 |
| top holder 100 to 200, keeps | 14 | 14 | 14 | 14 | 21.6 | 21.6 | 21.6 | 21.6 | 120 | 161 |
| top holder 100 to 200, sells | 14 | 14 | 14 | 14 | 21.6 | 21.6 | 21.6 | 21.6 | 106 | 141 |
