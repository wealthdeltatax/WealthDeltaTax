# 305c: stylised households

Study run: brief 305c, commit `cf96e277`, stage core, seed 20261118. Approximation named: wealth by income decile is Table 2.6 (Round 8, April 2020 to March 2022) as published; it is not a joint distribution. A household takes the WDT of the model's wealth line nearest its wealth (the lines are 14 representative adults, so WDT is a step function of wealth); the independent reading gives it the mean WDT of all households.

## Today's tax by income decile (ETB FYE 2024, Table 2b; pounds a household a year)

| decile | gross income | direct | indirect | total | total % of gross | direct + indirect less pack total | saving at the limit, six | six % of total | saving at the limit, nine | nine % of total |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 17,938 | 3,640 | 4,854 | 8,494 | 47.4 | 0 | 3,076 | 36.2 | 8,059 | 94.9 |
| 2 | 29,053 | 3,753 | 5,004 | 8,757 | 30.1 | 0 | 3,609 | 41.2 | 11,680 | 133.4 |
| 3 | 36,591 | 5,483 | 6,440 | 11,923 | 32.6 | 0 | 3,970 | 33.3 | 14,136 | 118.6 |
| 4 | 43,991 | 7,133 | 5,704 | 12,837 | 29.2 | 0 | 4,325 | 33.7 | 16,546 | 128.9 |
| 5 | 53,140 | 9,595 | 6,647 | 16,242 | 30.6 | 0 | 4,764 | 29.3 | 19,527 | 120.2 |
| 6 | 61,786 | 11,369 | 7,066 | 18,435 | 29.8 | 0 | 5,521 | 29.9 | 22,685 | 123.1 |
| 7 | 72,812 | 14,846 | 7,286 | 22,132 | 30.4 | 0 | 6,049 | 27.3 | 26,277 | 118.7 |
| 8 | 86,662 | 19,179 | 9,251 | 28,430 | 32.8 | 0 | 6,713 | 23.6 | 30,789 | 108.3 |
| 9 | 101,710 | 23,742 | 9,267 | 33,009 | 32.5 | 0 | 7,435 | 22.5 | 35,691 | 108.1 |
| 10 | 184,980 | 58,688 | 12,109 | 70,797 | 38.3 | 0 | 12,464 | 17.6 | 63,853 | 90.2 |

The saving at the limit is the retired taxes' pounds by decile (the model's incidence, `burden.incidence`), all replaced. The six are the first six taxes retired, the nine all; the order and the split by tax are below. The incidence of a tax with no published decile split follows gross income (proportional), not the ETB's indirect tax by decile, which is regressive: the saving of the low deciles from VAT and the NI taxes is the model's, and a line for the ETB shows how far it differs.

### Pounds a household of each retired tax, by income decile (the model's incidence)

| tax | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. iht | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2. stamp_duties | 141 | 228 | 287 | 345 | 417 | 485 | 572 | 681 | 799 | 1,453 |
| 3. cgt | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4. business_rates | 903 | 903 | 903 | 903 | 903 | 1,099 | 1,099 | 1,099 | 1,099 | 1,659 |
| 5. council_tax | 1,313 | 1,313 | 1,313 | 1,313 | 1,313 | 1,459 | 1,459 | 1,459 | 1,459 | 1,936 |
| 6. corporation_tax | 719 | 1,165 | 1,467 | 1,764 | 2,131 | 2,477 | 2,919 | 3,475 | 4,078 | 7,417 |
| 7. income_tax | 2,262 | 3,664 | 4,615 | 5,548 | 6,702 | 7,792 | 9,183 | 10,929 | 12,827 | 23,329 |
| 8. nics | 1,394 | 2,257 | 2,843 | 3,418 | 4,128 | 4,800 | 5,657 | 6,733 | 7,902 | 14,371 |
| 9. vat | 1,327 | 2,150 | 2,708 | 3,255 | 3,933 | 4,572 | 5,388 | 6,413 | 7,527 | 13,689 |

## The households and the line each takes

| household | income decile | wealth a household | wealth an adult | line | line wealth a household |
|---|---:|---:|---:|---|---:|
| i: minimum wage, no wealth | 2 | 0 | 0 | D1 | 5,149 |
| ii: minimum wage, owns a home | 2 | 300,000 | 155,440 | D6 | 353,900 |
| iii: asset-rich income-poor pensioner | 1 | 376,600 | 195,130 | D6 | 353,900 |
| iv: median earner | 5 | 236,500 | 122,539 | D5 | 241,545 |
| v: high earner | 10 | 932,200 | 483,005 | D9 | 973,868 |
| i1: minimum wage, no wealth (decile 1) | 1 | 0 | 0 | D1 | 5,149 |
| ii1: minimum wage, owns a home (decile 1) | 1 | 300,000 | 155,440 | D6 | 353,900 |

Adults per household 1.93; the threshold is per adult (end state GBP 150,000 an adult = 150,000 at ratio 0.5). Table 2.6 (Round 8, pounds, income decile by percentile) is in `table26.csv`.

### The model's lines

| line | wealth a household at launch | share of households |
|---|---:|---:|
| D1 | 5,149 | 10.00% |
| D2 | 29,056 | 10.00% |
| D3 | 72,477 | 10.00% |
| D4 | 145,413 | 10.00% |
| D5 | 241,545 | 10.00% |
| D6 | 353,900 | 10.00% |
| D7 | 490,155 | 10.00% |
| D8 | 668,968 | 10.00% |
| D9 | 973,868 | 10.00% |
| D10a | 1,268,328 | 9.00% |
| D10b | 8,662,928 | 1.00% |
| RL3 | 2,573,942,573 | 0.00% |
| RL2 | 11,661,240,355 | 0.00% |
| RL1 | 85,207,409,643 | 0.00% |

## Early checks

- The independent reading's mean position equals the model's own bloc mean position (M16 `net_gbp`, six, first 50 paths): largest absolute difference over cells 1.16e-10 pounds (the flagged-lines reading, as M16). Refunds on lines that are never payers, if counted, move the mean WDT by up to 3.26e+05 pounds a household (the first run counted them and missed M16 by 5.4e3 to 6.1e4).
- Cells run 16 of 16; failed: none. Horizon 200 years, 200 paths, seed 20261118; pace x {'a': 18.6, 'b': 39.8}.

## Reading the tables

Each cell is the median over paths of the household's net position, pounds a household a year in base-year pounds (saving of its income decile less the WDT of its line), then in brackets the position as a percent of the household's old total tax bill, then the verdict. `Same` is within 0.1% of the decile's gross income of zero. Positive is better off than today. At the limit every retired tax is replaced (the six or the nine); at the run's share the replaced share of each path at that year.

## Situation a, fixed, end threshold GBP 150,000, pace x 18.6

Median share of the six replaced at years 30, 60, 100, 200: 21%, 100%, 100%, 100%; of the nine: 5%, 34%, 75%, 100%.

### Verdict at the limit (all nine replaced), joint reading

| household | year 30 | year 60 | year 100 | year 200 | share of paths its WDT is paid, year 100 |
|---|---|---|---|---|---|
| i: minimum wage, no wealth | 11,680 (+133.4%) better | 11,680 (+133.4%) better | 11,607 (+132.5%) better | 11,680 (+133.4%) better | 52% |
| ii: minimum wage, owns a home | 11,022 (+125.9%) better | 10,722 (+122.4%) better | 10,433 (+119.1%) better | 11,680 (+133.4%) better | 73% |
| iii: asset-rich income-poor pensioner | 7,084 (+83.4%) better | 6,652 (+78.3%) better | 6,868 (+80.9%) better | 8,059 (+94.9%) better | 75% |
| iv: median earner | 19,283 (+118.7%) better | 18,878 (+116.2%) better | 18,578 (+114.4%) better | 19,527 (+120.2%) better | 70% |
| v: high earner | 60,712 (+85.8%) better | 61,463 (+86.8%) better | 63,772 (+90.1%) better | 63,853 (+90.2%) better | 74% |

### The same at the run's replaced share (nine), joint reading

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 228 (+2.6%) better | 4,360 (+49.8%) better | 7,089 (+81.0%) better | 11,590 (+132.4%) better |
| ii: minimum wage, owns a home | -179 (-2.0%) worse | 2,607 (+29.8%) better | 5,594 (+63.9%) better | 11,680 (+133.4%) better |
| iii: asset-rich income-poor pensioner | -731 (-8.6%) worse | 1,563 (+18.4%) better | 3,714 (+43.7%) better | 8,059 (+94.9%) better |
| iv: median earner | 265 (+1.6%) better | 4,386 (+27.0%) better | 10,254 (+63.1%) better | 19,527 (+120.2%) better |
| v: high earner | -1,718 (-2.4%) worse | 11,475 (+16.2%) better | 44,632 (+63.0%) better | 63,853 (+90.2%) better |

### The independent reading beside it (every household holds the mean WDT of all households), limit, nine

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 10,084 (+115.2%) better | 9,799 (+111.9%) better | 9,116 (+104.1%) better | 11,680 (+133.4%) better |
| ii: minimum wage, owns a home | 10,084 (+115.2%) better | 9,799 (+111.9%) better | 9,116 (+104.1%) better | 11,680 (+133.4%) better |
| iii: asset-rich income-poor pensioner | 6,463 (+76.1%) better | 6,179 (+72.7%) better | 5,495 (+64.7%) better | 8,059 (+94.9%) better |
| iv: median earner | 17,930 (+110.4%) better | 17,646 (+108.6%) better | 16,963 (+104.4%) better | 19,527 (+120.2%) better |
| v: high earner | 62,257 (+87.9%) better | 61,972 (+87.5%) better | 61,289 (+86.6%) better | 63,853 (+90.2%) better |

### Verdict at the limit (all six replaced), joint reading

| household | year 30 | year 60 | year 100 | year 200 | share of paths its WDT is paid, year 100 |
|---|---|---|---|---|---|
| i: minimum wage, no wealth | 3,609 (+41.2%) better | 3,609 (+41.2%) better | 3,536 (+40.4%) better | 3,609 (+41.2%) better | 52% |
| ii: minimum wage, owns a home | 2,951 (+33.7%) better | 2,651 (+30.3%) better | 2,362 (+27.0%) better | 3,609 (+41.2%) better | 73% |
| iii: asset-rich income-poor pensioner | 2,101 (+24.7%) better | 1,668 (+19.6%) better | 1,885 (+22.2%) better | 3,076 (+36.2%) better | 75% |
| iv: median earner | 4,520 (+27.8%) better | 4,115 (+25.3%) better | 3,816 (+23.5%) better | 4,764 (+29.3%) better | 70% |
| v: high earner | 9,323 (+13.2%) better | 10,075 (+14.2%) better | 12,384 (+17.5%) better | 12,464 (+17.6%) better | 74% |

### The same at the run's replaced share (six), joint reading

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 228 (+2.6%) better | 3,609 (+41.2%) better | 3,484 (+39.8%) better | 3,609 (+41.2%) better |
| ii: minimum wage, owns a home | -179 (-2.0%) worse | 1,950 (+22.3%) better | 2,362 (+27.0%) better | 3,609 (+41.2%) better |
| iii: asset-rich income-poor pensioner | -731 (-8.6%) worse | 1,149 (+13.5%) better | 1,885 (+22.2%) better | 3,076 (+36.2%) better |
| iv: median earner | 265 (+1.6%) better | 3,095 (+19.1%) better | 3,657 (+22.5%) better | 4,764 (+29.3%) better |
| v: high earner | -1,718 (-2.4%) worse | 6,253 (+8.8%) better | 12,384 (+17.5%) better | 12,464 (+17.6%) better |

### The independent reading beside it (every household holds the mean WDT of all households), limit, six

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 2,013 (+23.0%) better | 1,728 (+19.7%) better | 1,045 (+11.9%) better | 3,609 (+41.2%) better |
| ii: minimum wage, owns a home | 2,013 (+23.0%) better | 1,728 (+19.7%) better | 1,045 (+11.9%) better | 3,609 (+41.2%) better |
| iii: asset-rich income-poor pensioner | 1,480 (+17.4%) better | 1,195 (+14.1%) better | 512 (+6.0%) better | 3,076 (+36.2%) better |
| iv: median earner | 3,167 (+19.5%) better | 2,883 (+17.8%) better | 2,200 (+13.5%) better | 4,764 (+29.3%) better |
| v: high earner | 10,868 (+15.4%) better | 10,584 (+14.9%) better | 9,900 (+14.0%) better | 12,464 (+17.6%) better |

### Verdict by year, nine replaced at the run's share, joint reading: median position (verdict), share of paths worse off

| household | y1 | y5 | y10 | y20 | y30 | y40 | y50 | y60 | y80 | y100 | y150 | y200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 170 (b), 0% | 228 (b), 0% | 1,619 (b), 0% | 3,220 (b), 0% | 4,360 (b), 1% | 6,142 (b), 1% | 7,089 (b), 4% | 9,154 (b), 12% | 11,590 (b), 5% |
| ii | -366 (w), 84% | -347 (w), 70% | -358 (w), 70% | -358 (w), 67% | -179 (w), 57% | 306 (b), 38% | 1,157 (b), 31% | 2,607 (b), 25% | 4,285 (b), 20% | 5,594 (b), 22% | 11,472 (b), 12% | 11,680 (b), 2% |
| iii | -613 (w), 81% | -585 (w), 73% | -591 (w), 75% | -678 (w), 76% | -731 (w), 65% | -131 (w), 52% | 262 (b), 46% | 1,563 (b), 38% | 2,980 (b), 32% | 3,714 (b), 29% | 8,059 (b), 14% | 8,059 (b), 5% |
| iv | 0 (s), 0% | 0 (s), 12% | 0 (s), 29% | 0 (s), 31% | 265 (b), 34% | 776 (b), 17% | 2,189 (b), 13% | 4,386 (b), 9% | 8,135 (b), 9% | 10,254 (b), 8% | 18,440 (b), 6% | 19,527 (b), 1% |
| v | -2,421 (w), 76% | -2,244 (w), 69% | -2,097 (w), 69% | -2,064 (w), 69% | -1,718 (w), 59% | 59 (s), 49% | 1,903 (b), 35% | 11,475 (b), 19% | 27,125 (b), 8% | 44,632 (b), 2% | 63,853 (b), 0% | 63,853 (b), 0% |

### The same for six replaced

| household | y1 | y5 | y10 | y20 | y30 | y40 | y50 | y60 | y80 | y100 | y150 | y200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 170 (b), 0% | 228 (b), 0% | 1,619 (b), 0% | 3,094 (b), 0% | 3,609 (b), 1% | 3,609 (b), 8% | 3,484 (b), 17% | 3,598 (b), 19% | 3,609 (b), 12% |
| ii | -366 (w), 84% | -347 (w), 70% | -358 (w), 70% | -358 (w), 67% | -179 (w), 57% | 306 (b), 38% | 1,088 (b), 32% | 1,950 (b), 29% | 2,219 (b), 34% | 2,362 (b), 35% | 3,609 (b), 20% | 3,609 (b), 5% |
| iii | -613 (w), 81% | -585 (w), 73% | -591 (w), 75% | -678 (w), 76% | -731 (w), 65% | -131 (w), 52% | 262 (b), 47% | 1,149 (b), 40% | 1,545 (b), 40% | 1,885 (b), 37% | 3,076 (b), 20% | 3,076 (b), 7% |
| iv | 0 (s), 0% | 0 (s), 12% | 0 (s), 29% | 0 (s), 31% | 265 (b), 34% | 776 (b), 17% | 2,053 (b), 17% | 3,095 (b), 14% | 3,797 (b), 22% | 3,657 (b), 27% | 4,764 (b), 15% | 4,764 (b), 4% |
| v | -2,421 (w), 76% | -2,244 (w), 69% | -2,097 (w), 69% | -2,064 (w), 69% | -1,718 (w), 59% | 59 (s), 49% | 1,592 (b), 38% | 6,253 (b), 27% | 10,584 (b), 20% | 12,384 (b), 12% | 12,464 (b), 3% | 12,464 (b), 1% |

### Spread over paths at year 100, nine replaced at the run's share, joint (P10 / median / P90)

| household | P10 | median | P90 |
|---|---:|---:|---:|
| i | 3,269 | 7,089 | 10,673 |
| ii | -7,948 | 5,594 | 11,616 |
| iii | -13,480 | 3,714 | 8,626 |
| iv | 1,293 | 10,254 | 18,493 |
| v | 13,673 | 44,632 | 61,362 |

## Situation a, descending (start 5m, 40 years, linear in ln W), end threshold GBP 150,000, pace x 18.6

Median share of the six replaced at years 30, 60, 100, 200: 20%, 100%, 100%, 100%; of the nine: 5%, 37%, 71%, 100%.

### Verdict at the limit (all nine replaced), joint reading

| household | year 30 | year 60 | year 100 | year 200 | share of paths its WDT is paid, year 100 |
|---|---|---|---|---|---|
| i: minimum wage, no wealth | 11,680 (+133.4%) better | 11,680 (+133.4%) better | 11,607 (+132.5%) better | 11,680 (+133.4%) better | 52% |
| ii: minimum wage, owns a home | 11,680 (+133.4%) better | 10,599 (+121.0%) better | 10,075 (+115.1%) better | 11,680 (+133.4%) better | 74% |
| iii: asset-rich income-poor pensioner | 8,059 (+94.9%) better | 6,419 (+75.6%) better | 6,482 (+76.3%) better | 8,059 (+94.9%) better | 75% |
| iv: median earner | 19,527 (+120.2%) better | 18,832 (+115.9%) better | 18,389 (+113.2%) better | 19,527 (+120.2%) better | 70% |
| v: high earner | 62,324 (+88.0%) better | 58,943 (+83.3%) better | 63,674 (+89.9%) better | 63,853 (+90.2%) better | 74% |

### The same at the run's replaced share (nine), joint reading

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 228 (+2.6%) better | 4,360 (+49.8%) better | 6,005 (+68.6%) better | 11,228 (+128.2%) better |
| ii: minimum wage, owns a home | 228 (+2.6%) better | 2,914 (+33.3%) better | 3,889 (+44.4%) better | 11,541 (+131.8%) better |
| iii: asset-rich income-poor pensioner | 141 (+1.7%) better | 1,901 (+22.4%) better | 2,412 (+28.4%) better | 7,924 (+93.3%) better |
| iv: median earner | 417 (+2.6%) better | 4,952 (+30.5%) better | 7,919 (+48.8%) better | 19,410 (+119.5%) better |
| v: high earner | 0 (+0.0%) same | 10,717 (+15.1%) better | 34,610 (+48.9%) better | 63,680 (+89.9%) better |

### The independent reading beside it (every household holds the mean WDT of all households), limit, nine

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 10,630 (+121.4%) better | 9,265 (+105.8%) better | 8,643 (+98.7%) better | 11,680 (+133.4%) better |
| ii: minimum wage, owns a home | 10,630 (+121.4%) better | 9,265 (+105.8%) better | 8,643 (+98.7%) better | 11,680 (+133.4%) better |
| iii: asset-rich income-poor pensioner | 7,010 (+82.5%) better | 5,645 (+66.5%) better | 5,022 (+59.1%) better | 8,059 (+94.9%) better |
| iv: median earner | 18,477 (+113.8%) better | 17,112 (+105.4%) better | 16,489 (+101.5%) better | 19,527 (+120.2%) better |
| v: high earner | 62,803 (+88.7%) better | 61,438 (+86.8%) better | 60,816 (+85.9%) better | 63,853 (+90.2%) better |

### Verdict at the limit (all six replaced), joint reading

| household | year 30 | year 60 | year 100 | year 200 | share of paths its WDT is paid, year 100 |
|---|---|---|---|---|---|
| i: minimum wage, no wealth | 3,609 (+41.2%) better | 3,609 (+41.2%) better | 3,536 (+40.4%) better | 3,609 (+41.2%) better | 52% |
| ii: minimum wage, owns a home | 3,609 (+41.2%) better | 2,528 (+28.9%) better | 2,004 (+22.9%) better | 3,609 (+41.2%) better | 74% |
| iii: asset-rich income-poor pensioner | 3,076 (+36.2%) better | 1,435 (+16.9%) better | 1,498 (+17.6%) better | 3,076 (+36.2%) better | 75% |
| iv: median earner | 4,764 (+29.3%) better | 4,069 (+25.1%) better | 3,626 (+22.3%) better | 4,764 (+29.3%) better | 70% |
| v: high earner | 10,935 (+15.4%) better | 7,555 (+10.7%) better | 12,285 (+17.4%) better | 12,464 (+17.6%) better | 74% |

### The same at the run's replaced share (six), joint reading

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 228 (+2.6%) better | 3,609 (+41.2%) better | 3,151 (+36.0%) better | 3,609 (+41.2%) better |
| ii: minimum wage, owns a home | 228 (+2.6%) better | 2,283 (+26.1%) better | 1,901 (+21.7%) better | 3,609 (+41.2%) better |
| iii: asset-rich income-poor pensioner | 141 (+1.7%) better | 1,269 (+14.9%) better | 1,339 (+15.8%) better | 3,076 (+36.2%) better |
| iv: median earner | 417 (+2.6%) better | 3,576 (+22.0%) better | 3,256 (+20.0%) better | 4,764 (+29.3%) better |
| v: high earner | 0 (+0.0%) same | 5,938 (+8.4%) better | 12,080 (+17.1%) better | 12,464 (+17.6%) better |

### The independent reading beside it (every household holds the mean WDT of all households), limit, six

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 2,559 (+29.2%) better | 1,194 (+13.6%) better | 571 (+6.5%) better | 3,609 (+41.2%) better |
| ii: minimum wage, owns a home | 2,559 (+29.2%) better | 1,194 (+13.6%) better | 571 (+6.5%) better | 3,609 (+41.2%) better |
| iii: asset-rich income-poor pensioner | 2,026 (+23.9%) better | 661 (+7.8%) better | 38 (+0.5%) better | 3,076 (+36.2%) better |
| iv: median earner | 3,714 (+22.9%) better | 2,349 (+14.5%) better | 1,726 (+10.6%) better | 4,764 (+29.3%) better |
| v: high earner | 11,415 (+16.1%) better | 10,050 (+14.2%) better | 9,427 (+13.3%) better | 12,464 (+17.6%) better |

### Verdict by year, nine replaced at the run's share, joint reading: median position (verdict), share of paths worse off

| household | y1 | y5 | y10 | y20 | y30 | y40 | y50 | y60 | y80 | y100 | y150 | y200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 127 (b), 0% | 228 (b), 0% | 1,619 (b), 0% | 3,528 (b), 0% | 4,360 (b), 1% | 5,692 (b), 0% | 6,005 (b), 4% | 8,188 (b), 12% | 11,228 (b), 5% |
| ii | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 127 (b), 0% | 228 (b), 8% | 572 (b), 31% | 1,843 (b), 26% | 2,914 (b), 22% | 3,617 (b), 24% | 3,889 (b), 27% | 10,300 (b), 14% | 11,541 (b), 3% |
| iii | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 79 (b), 0% | 141 (b), 22% | 135 (b), 46% | 985 (b), 40% | 1,901 (b), 37% | 2,054 (b), 37% | 2,412 (b), 32% | 7,642 (b), 18% | 7,924 (b), 5% |
| iv | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 233 (b), 0% | 417 (b), 1% | 1,020 (b), 16% | 2,651 (b), 12% | 4,952 (b), 11% | 6,859 (b), 12% | 7,919 (b), 10% | 15,130 (b), 9% | 19,410 (b), 1% |
| v | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 811 (b), 3% | 0 (s), 48% | 94 (s), 48% | 2,776 (b), 36% | 10,717 (b), 20% | 20,420 (b), 13% | 34,610 (b), 6% | 54,043 (b), 3% | 63,680 (b), 1% |

### The same for six replaced

| household | y1 | y5 | y10 | y20 | y30 | y40 | y50 | y60 | y80 | y100 | y150 | y200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 127 (b), 0% | 228 (b), 0% | 1,619 (b), 0% | 3,500 (b), 0% | 3,609 (b), 1% | 3,609 (b), 8% | 3,151 (b), 17% | 3,474 (b), 19% | 3,609 (b), 12% |
| ii | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 127 (b), 0% | 228 (b), 8% | 572 (b), 31% | 1,729 (b), 28% | 2,283 (b), 31% | 2,023 (b), 37% | 1,901 (b), 38% | 3,609 (b), 22% | 3,609 (b), 5% |
| iii | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 79 (b), 0% | 141 (b), 22% | 135 (b), 46% | 857 (b), 41% | 1,269 (b), 39% | 1,136 (b), 43% | 1,339 (b), 41% | 3,076 (b), 23% | 3,076 (b), 7% |
| iv | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 233 (b), 0% | 417 (b), 1% | 1,020 (b), 16% | 2,576 (b), 14% | 3,576 (b), 16% | 3,423 (b), 24% | 3,256 (b), 29% | 4,764 (b), 17% | 4,764 (b), 4% |
| v | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 811 (b), 3% | 0 (s), 48% | 94 (s), 48% | 2,524 (b), 40% | 5,938 (b), 32% | 8,784 (b), 29% | 12,080 (b), 17% | 12,464 (b), 5% | 12,464 (b), 2% |

### Spread over paths at year 100, nine replaced at the run's share, joint (P10 / median / P90)

| household | P10 | median | P90 |
|---|---:|---:|---:|
| i | 2,654 | 6,005 | 10,530 |
| ii | -11,158 | 3,889 | 11,609 |
| iii | -15,244 | 2,412 | 8,165 |
| iv | 55 | 7,919 | 17,818 |
| v | 5,600 | 34,610 | 60,257 |

## Situation b, fixed, end threshold GBP 150,000, pace x 39.8

Median share of the six replaced at years 30, 60, 100, 200: 100%, 100%, 100%, 100%; of the nine: 35%, 100%, 100%, 100%.

### Verdict at the limit (all nine replaced), joint reading

| household | year 30 | year 60 | year 100 | year 200 | share of paths its WDT is paid, year 100 |
|---|---|---|---|---|---|
| i: minimum wage, no wealth | 11,680 (+133.4%) better | 11,057 (+126.3%) better | 11,634 (+132.9%) better | 11,680 (+133.4%) better | 75% |
| ii: minimum wage, owns a home | 8,068 (+92.1%) better | 3,127 (+35.7%) better | 7,536 (+86.1%) better | 11,680 (+133.4%) better | 83% |
| iii: asset-rich income-poor pensioner | 2,632 (+31.0%) better | -3,503 (-41.2%) worse | 4,914 (+57.9%) better | 8,059 (+94.9%) better | 82% |
| iv: median earner | 17,245 (+106.2%) better | 13,349 (+82.2%) better | 14,216 (+87.5%) better | 19,527 (+120.2%) better | 83% |
| v: high earner | 51,054 (+72.1%) better | 49,442 (+69.8%) better | 63,772 (+90.1%) better | 63,853 (+90.2%) better | 81% |

### The same at the run's replaced share (nine), joint reading

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 4,573 (+52.2%) better | 9,886 (+112.9%) better | 11,621 (+132.7%) better | 11,680 (+133.4%) better |
| ii: minimum wage, owns a home | 610 (+7.0%) better | 1,203 (+13.7%) better | 7,536 (+86.1%) better | 11,680 (+133.4%) better |
| iii: asset-rich income-poor pensioner | -2,054 (-24.2%) worse | -4,242 (-49.9%) worse | 4,868 (+57.3%) better | 8,059 (+94.9%) better |
| iv: median earner | 3,471 (+21.4%) better | 11,147 (+68.6%) better | 13,956 (+85.9%) better | 19,527 (+120.2%) better |
| v: high earner | 3,369 (+4.8%) better | 41,931 (+59.2%) better | 63,772 (+90.1%) better | 63,853 (+90.2%) better |

### The independent reading beside it (every household holds the mean WDT of all households), limit, nine

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 5,415 (+61.8%) better | 2,963 (+33.8%) better | 8,360 (+95.5%) better | 11,680 (+133.4%) better |
| ii: minimum wage, owns a home | 5,415 (+61.8%) better | 2,963 (+33.8%) better | 8,360 (+95.5%) better | 11,680 (+133.4%) better |
| iii: asset-rich income-poor pensioner | 1,794 (+21.1%) better | -658 (-7.7%) worse | 4,739 (+55.8%) better | 8,059 (+94.9%) better |
| iv: median earner | 13,261 (+81.6%) better | 10,809 (+66.6%) better | 16,207 (+99.8%) better | 19,527 (+120.2%) better |
| v: high earner | 57,588 (+81.3%) better | 55,136 (+77.9%) better | 60,533 (+85.5%) better | 63,853 (+90.2%) better |

### Verdict at the limit (all six replaced), joint reading

| household | year 30 | year 60 | year 100 | year 200 | share of paths its WDT is paid, year 100 |
|---|---|---|---|---|---|
| i: minimum wage, no wealth | 3,609 (+41.2%) better | 2,985 (+34.1%) better | 3,563 (+40.7%) better | 3,609 (+41.2%) better | 75% |
| ii: minimum wage, owns a home | -3 (-0.0%) same | -4,944 (-56.5%) worse | -535 (-6.1%) worse | 3,609 (+41.2%) better | 83% |
| iii: asset-rich income-poor pensioner | -2,352 (-27.7%) worse | -8,486 (-99.9%) worse | -69 (-0.8%) worse | 3,076 (+36.2%) better | 82% |
| iv: median earner | 2,482 (+15.3%) better | -1,413 (-8.7%) worse | -547 (-3.4%) worse | 4,764 (+29.3%) better | 83% |
| v: high earner | -335 (-0.5%) worse | -1,947 (-2.8%) worse | 12,384 (+17.5%) better | 12,464 (+17.6%) better | 81% |

### The same at the run's replaced share (six), joint reading

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 3,609 (+41.2%) better | 2,985 (+34.1%) better | 3,563 (+40.7%) better | 3,609 (+41.2%) better |
| ii: minimum wage, owns a home | -103 (-1.2%) worse | -4,944 (-56.5%) worse | -535 (-6.1%) worse | 3,609 (+41.2%) better |
| iii: asset-rich income-poor pensioner | -2,425 (-28.5%) worse | -8,486 (-99.9%) worse | -69 (-0.8%) worse | 3,076 (+36.2%) better |
| iv: median earner | 2,383 (+14.7%) better | -1,413 (-8.7%) worse | -547 (-3.4%) worse | 4,764 (+29.3%) better |
| v: high earner | -410 (-0.6%) worse | -1,947 (-2.8%) worse | 12,384 (+17.5%) better | 12,464 (+17.6%) better |

### The independent reading beside it (every household holds the mean WDT of all households), limit, six

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | -2,656 (-30.3%) worse | -5,108 (-58.3%) worse | 289 (+3.3%) better | 3,609 (+41.2%) better |
| ii: minimum wage, owns a home | -2,656 (-30.3%) worse | -5,108 (-58.3%) worse | 289 (+3.3%) better | 3,609 (+41.2%) better |
| iii: asset-rich income-poor pensioner | -3,189 (-37.5%) worse | -5,641 (-66.4%) worse | -244 (-2.9%) worse | 3,076 (+36.2%) better |
| iv: median earner | -1,501 (-9.2%) worse | -3,953 (-24.3%) worse | 1,444 (+8.9%) better | 4,764 (+29.3%) better |
| v: high earner | 6,199 (+8.8%) better | 3,747 (+5.3%) better | 9,144 (+12.9%) better | 12,464 (+17.6%) better |

### Verdict by year, nine replaced at the run's share, joint reading: median position (verdict), share of paths worse off

| household | y1 | y5 | y10 | y20 | y30 | y40 | y50 | y60 | y80 | y100 | y150 | y200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 947 (b), 0% | 4,573 (b), 0% | 7,143 (b), 0% | 9,391 (b), 0% | 9,886 (b), 0% | 10,095 (b), 5% | 11,621 (b), 3% | 11,680 (b), 0% | 11,680 (b), 0% |
| ii | -754 (w), 97% | -931 (w), 96% | -1,218 (w), 93% | -1,430 (w), 84% | 610 (b), 43% | 1,954 (b), 34% | 1,141 (b), 45% | 1,203 (b), 46% | -168 (w), 50% | 7,536 (b), 41% | 11,680 (b), 14% | 11,680 (b), 5% |
| iii | -1,326 (w), 96% | -1,589 (w), 95% | -1,998 (w), 92% | -2,706 (w), 88% | -2,054 (w), 64% | -1,961 (w), 65% | -4,849 (w), 69% | -4,242 (w), 62% | -5,664 (w), 62% | 4,868 (b), 46% | 8,059 (b), 14% | 8,059 (b), 5% |
| iv | 0 (s), 0% | -460 (w), 62% | -762 (w), 87% | -445 (w), 63% | 3,471 (b), 15% | 7,876 (b), 10% | 9,756 (b), 16% | 11,147 (b), 17% | 9,795 (b), 28% | 13,956 (b), 27% | 19,527 (b), 12% | 19,527 (b), 5% |
| v | -4,542 (w), 89% | -5,133 (w), 88% | -5,919 (w), 88% | -6,665 (w), 82% | 3,369 (b), 38% | 20,629 (b), 19% | 32,674 (b), 12% | 41,931 (b), 10% | 55,117 (b), 10% | 63,772 (b), 2% | 63,853 (b), 1% | 63,853 (b), 0% |

### The same for six replaced

| household | y1 | y5 | y10 | y20 | y30 | y40 | y50 | y60 | y80 | y100 | y150 | y200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 947 (b), 0% | 3,609 (b), 0% | 3,609 (b), 1% | 3,181 (b), 9% | 2,985 (b), 17% | 2,731 (b), 26% | 3,563 (b), 17% | 3,609 (b), 3% | 3,609 (b), 0% |
| ii | -754 (w), 97% | -931 (w), 96% | -1,218 (w), 93% | -1,430 (w), 84% | -103 (w), 50% | -1,526 (w), 63% | -4,764 (w), 75% | -4,944 (w), 70% | -7,337 (w), 69% | -535 (w), 51% | 3,609 (b), 17% | 3,609 (b), 6% |
| iii | -1,326 (w), 96% | -1,589 (w), 95% | -1,998 (w), 92% | -2,706 (w), 88% | -2,425 (w), 66% | -4,295 (w), 76% | -8,279 (w), 82% | -8,486 (w), 75% | -9,982 (w), 69% | -69 (w), 50% | 3,076 (b), 16% | 3,076 (b), 6% |
| iv | 0 (s), 0% | -460 (w), 62% | -762 (w), 87% | -445 (w), 63% | 2,383 (b), 22% | 1,385 (b), 33% | -989 (w), 53% | -1,413 (w), 57% | -3,524 (w), 65% | -547 (w), 50% | 4,764 (b), 19% | 4,764 (b), 6% |
| v | -4,542 (w), 89% | -5,133 (w), 88% | -5,919 (w), 88% | -6,665 (w), 82% | -410 (w), 50% | -1,658 (w), 55% | -4,489 (w), 63% | -1,947 (w), 52% | 4,798 (b), 44% | 12,384 (b), 33% | 12,464 (b), 6% | 12,464 (b), 3% |

### Spread over paths at year 100, nine replaced at the run's share, joint (P10 / median / P90)

| household | P10 | median | P90 |
|---|---:|---:|---:|
| i | 6,335 | 11,621 | 11,680 |
| ii | -30,392 | 7,536 | 11,682 |
| iii | -37,779 | 4,868 | 8,066 |
| iv | -18,164 | 13,956 | 19,527 |
| v | 18,046 | 63,772 | 63,853 |

## Situation b, descending (start 5m, 40 years, linear in ln W), end threshold GBP 150,000, pace x 39.8

Median share of the six replaced at years 30, 60, 100, 200: 100%, 100%, 100%, 100%; of the nine: 32%, 100%, 100%, 100%.

### Verdict at the limit (all nine replaced), joint reading

| household | year 30 | year 60 | year 100 | year 200 | share of paths its WDT is paid, year 100 |
|---|---|---|---|---|---|
| i: minimum wage, no wealth | 11,680 (+133.4%) better | 11,041 (+126.1%) better | 11,634 (+132.9%) better | 11,680 (+133.4%) better | 75% |
| ii: minimum wage, owns a home | 9,823 (+112.2%) better | -493 (-5.6%) worse | 3,080 (+35.2%) better | 11,680 (+133.4%) better | 83% |
| iii: asset-rich income-poor pensioner | 5,054 (+59.5%) better | -8,958 (-105.5%) worse | -2,872 (-33.8%) worse | 8,059 (+94.9%) better | 83% |
| iv: median earner | 19,527 (+120.2%) better | 11,396 (+70.2%) better | 10,302 (+63.4%) better | 19,527 (+120.2%) better | 84% |
| v: high earner | 55,203 (+78.0%) better | 35,814 (+50.6%) better | 63,522 (+89.7%) better | 63,853 (+90.2%) better | 81% |

### The same at the run's replaced share (nine), joint reading

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 4,252 (+48.5%) better | 9,125 (+104.2%) better | 11,634 (+132.9%) better | 11,680 (+133.4%) better |
| ii: minimum wage, owns a home | 2,053 (+23.4%) better | -1,994 (-22.8%) worse | 3,080 (+35.2%) better | 11,680 (+133.4%) better |
| iii: asset-rich income-poor pensioner | 48 (+0.6%) better | -9,606 (-113.1%) worse | -2,872 (-33.8%) worse | 8,059 (+94.9%) better |
| iv: median earner | 4,659 (+28.7%) better | 7,460 (+45.9%) better | 10,302 (+63.4%) better | 19,527 (+120.2%) better |
| v: high earner | 4,463 (+6.3%) better | 22,085 (+31.2%) better | 63,522 (+89.7%) better | 63,853 (+90.2%) better |

### The independent reading beside it (every household holds the mean WDT of all households), limit, nine

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 6,466 (+73.8%) better | -3,047 (-34.8%) worse | 5,759 (+65.8%) better | 11,680 (+133.4%) better |
| ii: minimum wage, owns a home | 6,466 (+73.8%) better | -3,047 (-34.8%) worse | 5,759 (+65.8%) better | 11,680 (+133.4%) better |
| iii: asset-rich income-poor pensioner | 2,845 (+33.5%) better | -6,668 (-78.5%) worse | 2,139 (+25.2%) better | 8,059 (+94.9%) better |
| iv: median earner | 14,312 (+88.1%) better | 4,800 (+29.6%) better | 13,606 (+83.8%) better | 19,527 (+120.2%) better |
| v: high earner | 58,639 (+82.8%) better | 49,126 (+69.4%) better | 57,933 (+81.8%) better | 63,853 (+90.2%) better |

### Verdict at the limit (all six replaced), joint reading

| household | year 30 | year 60 | year 100 | year 200 | share of paths its WDT is paid, year 100 |
|---|---|---|---|---|---|
| i: minimum wage, no wealth | 3,609 (+41.2%) better | 2,970 (+33.9%) better | 3,563 (+40.7%) better | 3,609 (+41.2%) better | 75% |
| ii: minimum wage, owns a home | 1,751 (+20.0%) better | -8,564 (-97.8%) worse | -4,991 (-57.0%) worse | 3,609 (+41.2%) better | 83% |
| iii: asset-rich income-poor pensioner | 70 (+0.8%) better | -13,941 (-164.1%) worse | -7,855 (-92.5%) worse | 3,076 (+36.2%) better | 83% |
| iv: median earner | 4,764 (+29.3%) better | -3,366 (-20.7%) worse | -4,461 (-27.5%) worse | 4,764 (+29.3%) better | 84% |
| v: high earner | 3,815 (+5.4%) better | -15,575 (-22.0%) worse | 12,133 (+17.1%) better | 12,464 (+17.6%) better | 81% |

### The same at the run's replaced share (six), joint reading

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | 3,609 (+41.2%) better | 2,970 (+33.9%) better | 3,563 (+40.7%) better | 3,609 (+41.2%) better |
| ii: minimum wage, owns a home | 1,618 (+18.5%) better | -8,564 (-97.8%) worse | -4,991 (-57.0%) worse | 3,609 (+41.2%) better |
| iii: asset-rich income-poor pensioner | -169 (-2.0%) worse | -13,941 (-164.1%) worse | -7,855 (-92.5%) worse | 3,076 (+36.2%) better |
| iv: median earner | 3,645 (+22.4%) better | -3,366 (-20.7%) worse | -4,461 (-27.5%) worse | 4,764 (+29.3%) better |
| v: high earner | 1,520 (+2.1%) better | -15,575 (-22.0%) worse | 12,133 (+17.1%) better | 12,464 (+17.6%) better |

### The independent reading beside it (every household holds the mean WDT of all households), limit, six

| household | year 30 | year 60 | year 100 | year 200 |
|---|---|---|---|---|
| i: minimum wage, no wealth | -1,606 (-18.3%) worse | -11,118 (-127.0%) worse | -2,312 (-26.4%) worse | 3,609 (+41.2%) better |
| ii: minimum wage, owns a home | -1,606 (-18.3%) worse | -11,118 (-127.0%) worse | -2,312 (-26.4%) worse | 3,609 (+41.2%) better |
| iii: asset-rich income-poor pensioner | -2,139 (-25.2%) worse | -11,651 (-137.2%) worse | -2,845 (-33.5%) worse | 3,076 (+36.2%) better |
| iv: median earner | -451 (-2.8%) worse | -9,963 (-61.3%) worse | -1,157 (-7.1%) worse | 4,764 (+29.3%) better |
| v: high earner | 7,250 (+10.2%) better | -2,263 (-3.2%) worse | 6,544 (+9.2%) better | 12,464 (+17.6%) better |

### Verdict by year, nine replaced at the run's share, joint reading: median position (verdict), share of paths worse off

| household | y1 | y5 | y10 | y20 | y30 | y40 | y50 | y60 | y80 | y100 | y150 | y200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 947 (b), 0% | 4,252 (b), 0% | 6,340 (b), 0% | 7,706 (b), 0% | 9,125 (b), 0% | 10,703 (b), 5% | 11,634 (b), 3% | 11,680 (b), 0% | 11,680 (b), 0% |
| ii | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 947 (b), 0% | 2,053 (b), 19% | -840 (w), 57% | -3,256 (w), 61% | -1,994 (w), 58% | -3,716 (w), 58% | 3,080 (b), 49% | 11,680 (b), 15% | 11,680 (b), 6% |
| iii | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 859 (b), 0% | 48 (b), 49% | -5,007 (w), 78% | -9,722 (w), 81% | -9,606 (w), 75% | -11,850 (w), 71% | -2,872 (w), 52% | 8,059 (b), 17% | 8,059 (b), 6% |
| iv | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 1,136 (b), 0% | 4,659 (b), 1% | 4,479 (b), 18% | 5,131 (b), 29% | 7,460 (b), 29% | 8,271 (b), 34% | 10,302 (b), 32% | 19,527 (b), 13% | 19,527 (b), 5% |
| v | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 1,453 (b), 22% | 4,463 (b), 31% | 1,020 (b), 47% | 6,988 (b), 44% | 22,085 (b), 30% | 40,916 (b), 17% | 63,522 (b), 9% | 63,853 (b), 1% | 63,853 (b), 0% |

### The same for six replaced

| household | y1 | y5 | y10 | y20 | y30 | y40 | y50 | y60 | y80 | y100 | y150 | y200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 947 (b), 0% | 3,609 (b), 0% | 3,609 (b), 1% | 3,139 (b), 9% | 2,970 (b), 17% | 2,703 (b), 26% | 3,563 (b), 17% | 3,609 (b), 3% | 3,609 (b), 0% |
| ii | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 947 (b), 0% | 1,618 (b), 25% | -2,950 (w), 75% | -7,470 (w), 81% | -8,564 (w), 76% | -11,787 (w), 75% | -4,991 (w), 56% | 3,609 (b), 19% | 3,609 (b), 6% |
| iii | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 859 (b), 0% | -169 (w), 51% | -6,833 (w), 79% | -12,745 (w), 86% | -13,941 (w), 81% | -16,833 (w), 76% | -7,855 (w), 58% | 3,076 (b), 19% | 3,076 (b), 6% |
| iv | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 1,136 (b), 0% | 3,645 (b), 6% | 453 (b), 41% | -2,426 (w), 67% | -3,366 (w), 65% | -6,491 (w), 71% | -4,461 (w), 57% | 4,764 (b), 21% | 4,764 (b), 6% |
| v | 0 (s), 0% | 0 (s), 0% | 0 (s), 0% | 1,453 (b), 22% | 1,520 (b), 41% | -11,540 (w), 75% | -19,363 (w), 80% | -15,575 (w), 69% | -10,187 (w), 62% | 12,133 (b), 38% | 12,464 (b), 10% | 12,464 (b), 3% |

### Spread over paths at year 100, nine replaced at the run's share, joint (P10 / median / P90)

| household | P10 | median | P90 |
|---|---:|---:|---:|
| i | 6,366 | 11,634 | 11,680 |
| ii | -42,253 | 3,080 | 11,790 |
| iii | -53,275 | -2,872 | 8,194 |
| iv | -25,308 | 10,302 | 19,527 |
| v | 2,188 | 63,522 | 63,853 |

## The end threshold swept (limit, nine replaced, joint, median; years 100 and 200)

| situation | path | end threshold | i y100 / y200 | ii y100 / y200 | iii y100 / y200 | iv y100 / y200 | v y100 / y200 |
|---|---|---:|---|---|---|---|---|
| a | fixed | 75,000 | 11,280 (b) / 11,680 (b) | 11,380 (b) / 11,680 (b) | 7,960 (b) / 8,059 (b) | 19,087 (b) / 19,527 (b) | 63,772 (b) / 63,853 (b) |
| a | fixed | 150,000 | 11,607 (b) / 11,680 (b) | 10,433 (b) / 11,680 (b) | 6,868 (b) / 8,059 (b) | 18,578 (b) / 19,527 (b) | 63,772 (b) / 63,853 (b) |
| a | fixed | 300,000 | 11,680 (b) / 11,680 (b) | 10,125 (b) / 11,680 (b) | 6,504 (b) / 8,059 (b) | 19,007 (b) / 19,527 (b) | 62,357 (b) / 63,853 (b) |
| a | fixed | 600,000 | 11,680 (b) / 11,680 (b) | 11,680 (b) / 11,680 (b) | 8,059 (b) / 8,059 (b) | 19,527 (b) / 19,527 (b) | 60,384 (b) / 63,853 (b) |
| a | descending | 75,000 | 11,241 (b) / 11,680 (b) | 11,005 (b) / 11,680 (b) | 7,738 (b) / 8,059 (b) | 18,851 (b) / 19,527 (b) | 63,772 (b) / 63,853 (b) |
| a | descending | 150,000 | 11,607 (b) / 11,680 (b) | 10,075 (b) / 11,680 (b) | 6,482 (b) / 8,059 (b) | 18,389 (b) / 19,527 (b) | 63,674 (b) / 63,853 (b) |
| a | descending | 300,000 | 11,680 (b) / 11,680 (b) | 10,114 (b) / 11,680 (b) | 6,494 (b) / 8,059 (b) | 18,967 (b) / 19,527 (b) | 61,710 (b) / 63,853 (b) |
| a | descending | 600,000 | 11,680 (b) / 11,680 (b) | 11,680 (b) / 11,680 (b) | 8,059 (b) / 8,059 (b) | 19,527 (b) / 19,527 (b) | 59,425 (b) / 63,853 (b) |
| b | fixed | 75,000 | 11,634 (b) / 11,680 (b) | 11,609 (b) / 11,680 (b) | 7,988 (b) / 8,059 (b) | 19,470 (b) / 19,527 (b) | 63,772 (b) / 63,853 (b) |
| b | fixed | 150,000 | 11,634 (b) / 11,680 (b) | 7,536 (b) / 11,680 (b) | 4,914 (b) / 8,059 (b) | 14,216 (b) / 19,527 (b) | 63,772 (b) / 63,853 (b) |
| b | fixed | 300,000 | 10,593 (b) / 11,680 (b) | -9,640 (w) / 11,680 (b) | -13,261 (w) / 8,059 (b) | 4,124 (b) / 19,527 (b) | 41,882 (b) / 63,853 (b) |
| b | fixed | 600,000 | 11,680 (b) / 11,680 (b) | -19,481 (w) / 11,680 (b) | -23,102 (w) / 8,059 (b) | 80 (b) / 19,527 (b) | 12,889 (b) / 63,853 (b) |
| b | descending | 75,000 | 11,634 (b) / 11,680 (b) | 11,609 (b) / 11,680 (b) | 7,988 (b) / 8,059 (b) | 19,450 (b) / 19,527 (b) | 63,772 (b) / 63,853 (b) |
| b | descending | 150,000 | 11,634 (b) / 11,680 (b) | 3,080 (b) / 11,680 (b) | -2,872 (w) / 8,059 (b) | 10,302 (b) / 19,527 (b) | 63,522 (b) / 63,853 (b) |
| b | descending | 300,000 | 10,593 (b) / 11,680 (b) | -14,834 (w) / 11,680 (b) | -18,455 (w) / 8,059 (b) | 1,815 (b) / 19,527 (b) | 31,863 (b) / 63,853 (b) |
| b | descending | 600,000 | 11,680 (b) / 11,680 (b) | -21,160 (w) / 11,680 (b) | -24,780 (w) / 8,059 (b) | 72 (b) / 19,527 (b) | 200 (b) / 63,853 (b) |

## Decile-1 variants of the minimum-wage households (end threshold GBP 150,000, nine, limit, joint; years 30, 100, 200)

| situation | path | household | y30 | y100 | y200 |
|---|---|---|---|---|---|
| a | fixed | i1: minimum wage, no wealth (decile 1) | 8,059 (+94.9%) better | 7,986 (+94.0%) better | 8,059 (+94.9%) better |
| a | fixed | ii1: minimum wage, owns a home (decile 1) | 7,401 (+87.1%) better | 6,813 (+80.2%) better | 8,059 (+94.9%) better |
| a | descending | i1: minimum wage, no wealth (decile 1) | 8,059 (+94.9%) better | 7,986 (+94.0%) better | 8,059 (+94.9%) better |
| a | descending | ii1: minimum wage, owns a home (decile 1) | 8,059 (+94.9%) better | 6,454 (+76.0%) better | 8,059 (+94.9%) better |
| b | fixed | i1: minimum wage, no wealth (decile 1) | 8,059 (+94.9%) better | 8,013 (+94.3%) better | 8,059 (+94.9%) better |
| b | fixed | ii1: minimum wage, owns a home (decile 1) | 4,447 (+52.4%) better | 3,916 (+46.1%) better | 8,059 (+94.9%) better |
| b | descending | i1: minimum wage, no wealth (decile 1) | 8,059 (+94.9%) better | 8,013 (+94.3%) better | 8,059 (+94.9%) better |
| b | descending | ii1: minimum wage, owns a home (decile 1) | 6,202 (+73.0%) better | -541 (-6.4%) worse | 8,059 (+94.9%) better |

