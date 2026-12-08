# 315c: decile-specific incidence of income tax, NICs and VAT, and the visible majority

Study run: brief 315c, commit `a037bd3c`, seed 20261118, 200 paths, horizon 200 years, 20 of 20 cells run; failed: none. Pace x {'a': 18.6, 'b': 39.8}. Each cell is read under `incidence: proportional` (today's rule: income tax, NICs and VAT in proportion to gross income) and `incidence: etb` (the ONS decile shares, register rows I-H9a to I-H11j). Totals across deciles are unchanged by construction.

## Checks

- Sum test: the largest absolute difference between a tax's pounds over the deciles under `etb` and under `proportional`, over all cells: 1.46e-11 pounds a household a year.
- `proportional` equals the call with no method: 0.0e+00.
- `maj50` equals the stored `half` of M16 (largest absolute difference, any year, path, cell, method): 0.0e+00 (see the note at the maj50 table).
- `maj50` implies the bloc (largest excess of maj50 over the bloc share): 0.0e+00.
- The net reading against the gross one: the largest excess of `maj50` over `gross`, any year, path, cell and method: 1.00e+00 (positive where a payer's WDT net of refunds is negative, a refund year, so the net position exceeds the saving; the two agree when no WDT is paid).
- 305c's own check, the independent reading's mean position against the model's M16 `net_gbp`: largest difference 1.16e-10 pounds.

## What moves: the nine taxes by income decile (pounds a household a year) and the saving at the limit

### `proportional`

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

### `etb`

| tax | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. iht | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2. stamp_duties | 141 | 228 | 287 | 345 | 417 | 485 | 572 | 681 | 799 | 1,453 |
| 3. cgt | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4. business_rates | 903 | 903 | 903 | 903 | 903 | 1,099 | 1,099 | 1,099 | 1,099 | 1,659 |
| 5. council_tax | 1,313 | 1,313 | 1,313 | 1,313 | 1,313 | 1,459 | 1,459 | 1,459 | 1,459 | 1,936 |
| 6. corporation_tax | 719 | 1,165 | 1,467 | 1,764 | 2,131 | 2,477 | 2,919 | 3,475 | 4,078 | 7,417 |
| 7. income_tax | 1,503 | 1,294 | 2,206 | 3,092 | 4,195 | 5,055 | 6,748 | 8,815 | 12,315 | 41,627 |
| 8. nics | 813 | 1,375 | 2,365 | 3,018 | 4,168 | 4,907 | 5,923 | 7,834 | 8,936 | 14,164 |
| 9. vat | 3,328 | 3,333 | 4,623 | 3,925 | 4,241 | 4,776 | 4,857 | 6,203 | 6,656 | 9,021 |

| decile | old total tax | saving six, proportional | six, etb | saving nine, proportional | nine, etb | nine etb as % of old tax | nine proportional as % of old tax |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8,494 | 3,076 | 3,076 | 8,059 | 8,720 | 102.7 | 94.9 |
| 2 | 8,757 | 3,609 | 3,609 | 11,680 | 9,612 | 109.8 | 133.4 |
| 3 | 11,923 | 3,970 | 3,970 | 14,136 | 13,164 | 110.4 | 118.6 |
| 4 | 12,837 | 4,325 | 4,325 | 16,546 | 14,360 | 111.9 | 128.9 |
| 5 | 16,242 | 4,764 | 4,764 | 19,527 | 17,368 | 106.9 | 120.2 |
| 6 | 18,435 | 5,521 | 5,521 | 22,685 | 20,258 | 109.9 | 123.1 |
| 7 | 22,132 | 6,049 | 6,049 | 26,277 | 23,578 | 106.5 | 118.7 |
| 8 | 28,430 | 6,713 | 6,713 | 30,789 | 29,565 | 104.0 | 108.3 |
| 9 | 33,009 | 7,435 | 7,435 | 35,691 | 35,342 | 107.1 | 108.1 |
| 10 | 70,797 | 12,464 | 12,464 | 63,853 | 77,277 | 109.2 | 90.2 |

A saving above 100% of a decile's old total tax bill (the nine, proportional, in the low deciles) is the 305c finding: gross-income incidence gives the low deciles more of the retired taxes than they pay. Under `etb` the figure falls where it exceeded the bill.

## The five households under both incidences (joint reading, median over paths; pounds a household a year, and the verdict)

### Situation a, fixed, end threshold 150,000, nine all replaced

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 11,680 (better) / 9,612 (better) | 11,680 (better) / 9,612 (better) | 11,607 (better) / 9,538 (better) | 11,680 (better) / 9,612 (better) |
| ii: minimum wage, owns a home | 11,022 (better) / 8,954 (better) | 10,722 (better) / 8,653 (better) | 10,433 (better) / 8,365 (better) | 11,680 (better) / 9,612 (better) |
| iii: asset-rich income-poor pensioner | 7,084 (better) / 7,745 (better) | 6,652 (better) / 7,312 (better) | 6,868 (better) / 7,529 (better) | 8,059 (better) / 8,720 (better) |
| iv: median earner | 19,283 (better) / 17,124 (better) | 18,878 (better) / 16,719 (better) | 18,578 (better) / 16,419 (better) | 19,527 (better) / 17,368 (better) |
| v: high earner | 60,712 (better) / 74,135 (better) | 61,463 (better) / 74,887 (better) | 63,772 (better) / 77,196 (better) | 63,853 (better) / 77,277 (better) |

### Situation a, fixed, end threshold 150,000, nine at the run's replaced share

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 228 (better) / 228 (better) | 4,360 (better) / 4,167 (better) | 7,089 (better) / 5,878 (better) | 11,590 (better) / 9,523 (better) |
| ii: minimum wage, owns a home | -179 (worse) / -179 (worse) | 2,607 (better) / 2,509 (better) | 5,594 (better) / 4,748 (better) | 11,680 (better) / 9,612 (better) |
| iii: asset-rich income-poor pensioner | -731 (worse) / -731 (worse) | 1,563 (better) / 1,621 (better) | 3,714 (better) / 3,969 (better) | 8,059 (better) / 8,720 (better) |
| iv: median earner | 265 (better) / 265 (better) | 4,386 (better) / 4,242 (better) | 10,254 (better) / 9,193 (better) | 19,527 (better) / 17,368 (better) |
| v: high earner | -1,718 (worse) / -1,718 (worse) | 11,475 (better) / 13,544 (better) | 44,632 (better) / 52,661 (better) | 63,853 (better) / 77,277 (better) |

### Situation a, fixed, end threshold 150,000, six all replaced

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 3,609 (better) / 3,609 (better) | 3,609 (better) / 3,609 (better) | 3,536 (better) / 3,536 (better) | 3,609 (better) / 3,609 (better) |
| ii: minimum wage, owns a home | 2,951 (better) / 2,951 (better) | 2,651 (better) / 2,651 (better) | 2,362 (better) / 2,362 (better) | 3,609 (better) / 3,609 (better) |
| iii: asset-rich income-poor pensioner | 2,101 (better) / 2,101 (better) | 1,668 (better) / 1,668 (better) | 1,885 (better) / 1,885 (better) | 3,076 (better) / 3,076 (better) |
| iv: median earner | 4,520 (better) / 4,520 (better) | 4,115 (better) / 4,115 (better) | 3,816 (better) / 3,816 (better) | 4,764 (better) / 4,764 (better) |
| v: high earner | 9,323 (better) / 9,323 (better) | 10,075 (better) / 10,075 (better) | 12,384 (better) / 12,384 (better) | 12,464 (better) / 12,464 (better) |

### Situation a, fixed, end threshold 150,000, six at the run's replaced share

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 228 (better) / 228 (better) | 3,609 (better) / 3,609 (better) | 3,484 (better) / 3,484 (better) | 3,609 (better) / 3,609 (better) |
| ii: minimum wage, owns a home | -179 (worse) / -179 (worse) | 1,950 (better) / 1,950 (better) | 2,362 (better) / 2,362 (better) | 3,609 (better) / 3,609 (better) |
| iii: asset-rich income-poor pensioner | -731 (worse) / -731 (worse) | 1,149 (better) / 1,149 (better) | 1,885 (better) / 1,885 (better) | 3,076 (better) / 3,076 (better) |
| iv: median earner | 265 (better) / 265 (better) | 3,095 (better) / 3,095 (better) | 3,657 (better) / 3,657 (better) | 4,764 (better) / 4,764 (better) |
| v: high earner | -1,718 (worse) / -1,718 (worse) | 6,253 (better) / 6,253 (better) | 12,384 (better) / 12,384 (better) | 12,464 (better) / 12,464 (better) |

### Situation a, descent: 5m start, 40 years, end threshold 150,000, nine all replaced

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 11,680 (better) / 9,612 (better) | 11,680 (better) / 9,612 (better) | 11,607 (better) / 9,538 (better) | 11,680 (better) / 9,612 (better) |
| ii: minimum wage, owns a home | 11,680 (better) / 9,612 (better) | 10,599 (better) / 8,530 (better) | 10,075 (better) / 8,006 (better) | 11,680 (better) / 9,612 (better) |
| iii: asset-rich income-poor pensioner | 8,059 (better) / 8,720 (better) | 6,419 (better) / 7,079 (better) | 6,482 (better) / 7,142 (better) | 8,059 (better) / 8,720 (better) |
| iv: median earner | 19,527 (better) / 17,368 (better) | 18,832 (better) / 16,673 (better) | 18,389 (better) / 16,230 (better) | 19,527 (better) / 17,368 (better) |
| v: high earner | 62,324 (better) / 75,747 (better) | 58,943 (better) / 72,367 (better) | 63,674 (better) / 77,097 (better) | 63,853 (better) / 77,277 (better) |

### Situation a, descent: 5m start, 40 years, end threshold 150,000, nine at the run's replaced share

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 228 (better) / 228 (better) | 4,360 (better) / 4,139 (better) | 6,005 (better) / 5,040 (better) | 11,228 (better) / 9,275 (better) |
| ii: minimum wage, owns a home | 228 (better) / 228 (better) | 2,914 (better) / 2,759 (better) | 3,889 (better) / 3,366 (better) | 11,541 (better) / 9,488 (better) |
| iii: asset-rich income-poor pensioner | 141 (better) / 141 (better) | 1,901 (better) / 1,909 (better) | 2,412 (better) / 2,539 (better) | 7,924 (better) / 8,581 (better) |
| iv: median earner | 417 (better) / 417 (better) | 4,952 (better) / 4,753 (better) | 7,919 (better) / 6,880 (better) | 19,410 (better) / 17,251 (better) |
| v: high earner | 0 (same) / 0 (same) | 10,717 (better) / 12,111 (better) | 34,610 (better) / 43,047 (better) | 63,680 (better) / 77,071 (better) |

### Situation a, descent: 5m start, 40 years, end threshold 150,000, six all replaced

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 3,609 (better) / 3,609 (better) | 3,609 (better) / 3,609 (better) | 3,536 (better) / 3,536 (better) | 3,609 (better) / 3,609 (better) |
| ii: minimum wage, owns a home | 3,609 (better) / 3,609 (better) | 2,528 (better) / 2,528 (better) | 2,004 (better) / 2,004 (better) | 3,609 (better) / 3,609 (better) |
| iii: asset-rich income-poor pensioner | 3,076 (better) / 3,076 (better) | 1,435 (better) / 1,435 (better) | 1,498 (better) / 1,498 (better) | 3,076 (better) / 3,076 (better) |
| iv: median earner | 4,764 (better) / 4,764 (better) | 4,069 (better) / 4,069 (better) | 3,626 (better) / 3,626 (better) | 4,764 (better) / 4,764 (better) |
| v: high earner | 10,935 (better) / 10,935 (better) | 7,555 (better) / 7,555 (better) | 12,285 (better) / 12,285 (better) | 12,464 (better) / 12,464 (better) |

### Situation a, descent: 5m start, 40 years, end threshold 150,000, six at the run's replaced share

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 228 (better) / 228 (better) | 3,609 (better) / 3,609 (better) | 3,151 (better) / 3,151 (better) | 3,609 (better) / 3,609 (better) |
| ii: minimum wage, owns a home | 228 (better) / 228 (better) | 2,283 (better) / 2,283 (better) | 1,901 (better) / 1,901 (better) | 3,609 (better) / 3,609 (better) |
| iii: asset-rich income-poor pensioner | 141 (better) / 141 (better) | 1,269 (better) / 1,269 (better) | 1,339 (better) / 1,339 (better) | 3,076 (better) / 3,076 (better) |
| iv: median earner | 417 (better) / 417 (better) | 3,576 (better) / 3,576 (better) | 3,256 (better) / 3,256 (better) | 4,764 (better) / 4,764 (better) |
| v: high earner | 0 (same) / 0 (same) | 5,938 (better) / 5,938 (better) | 12,080 (better) / 12,080 (better) | 12,464 (better) / 12,464 (better) |

### Situation b, fixed, end threshold 150,000, nine all replaced

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 11,680 (better) / 9,612 (better) | 11,057 (better) / 8,988 (better) | 11,634 (better) / 9,566 (better) | 11,680 (better) / 9,612 (better) |
| ii: minimum wage, owns a home | 8,068 (better) / 5,999 (better) | 3,127 (better) / 1,059 (better) | 7,536 (better) / 5,468 (better) | 11,680 (better) / 9,612 (better) |
| iii: asset-rich income-poor pensioner | 2,632 (better) / 3,292 (better) | -3,503 (worse) / -2,842 (worse) | 4,914 (better) / 5,575 (better) | 8,059 (better) / 8,720 (better) |
| iv: median earner | 17,245 (better) / 15,086 (better) | 13,349 (better) / 11,190 (better) | 14,216 (better) / 12,057 (better) | 19,527 (better) / 17,368 (better) |
| v: high earner | 51,054 (better) / 64,478 (better) | 49,442 (better) / 62,865 (better) | 63,772 (better) / 77,196 (better) | 63,853 (better) / 77,277 (better) |

### Situation b, fixed, end threshold 150,000, nine at the run's replaced share

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 4,573 (better) / 4,326 (better) | 9,886 (better) / 8,045 (better) | 11,621 (better) / 9,552 (better) | 11,680 (better) / 9,612 (better) |
| ii: minimum wage, owns a home | 610 (better) / 537 (better) | 1,203 (better) / -606 (worse) **changed** | 7,536 (better) / 5,468 (better) | 11,680 (better) / 9,612 (better) |
| iii: asset-rich income-poor pensioner | -2,054 (worse) / -2,027 (worse) | -4,242 (worse) / -3,616 (worse) | 4,868 (better) / 5,522 (better) | 8,059 (better) / 8,720 (better) |
| iv: median earner | 3,471 (better) / 3,325 (better) | 11,147 (better) / 9,122 (better) | 13,956 (better) / 11,834 (better) | 19,527 (better) / 17,368 (better) |
| v: high earner | 3,369 (better) / 4,198 (better) | 41,931 (better) / 54,115 (better) | 63,772 (better) / 77,196 (better) | 63,853 (better) / 77,277 (better) |

### Situation b, fixed, end threshold 150,000, six all replaced

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 3,609 (better) / 3,609 (better) | 2,985 (better) / 2,985 (better) | 3,563 (better) / 3,563 (better) | 3,609 (better) / 3,609 (better) |
| ii: minimum wage, owns a home | -3 (same) / -3 (same) | -4,944 (worse) / -4,944 (worse) | -535 (worse) / -535 (worse) | 3,609 (better) / 3,609 (better) |
| iii: asset-rich income-poor pensioner | -2,352 (worse) / -2,352 (worse) | -8,486 (worse) / -8,486 (worse) | -69 (worse) / -69 (worse) | 3,076 (better) / 3,076 (better) |
| iv: median earner | 2,482 (better) / 2,482 (better) | -1,413 (worse) / -1,413 (worse) | -547 (worse) / -547 (worse) | 4,764 (better) / 4,764 (better) |
| v: high earner | -335 (worse) / -335 (worse) | -1,947 (worse) / -1,947 (worse) | 12,384 (better) / 12,384 (better) | 12,464 (better) / 12,464 (better) |

### Situation b, fixed, end threshold 150,000, six at the run's replaced share

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 3,609 (better) / 3,609 (better) | 2,985 (better) / 2,985 (better) | 3,563 (better) / 3,563 (better) | 3,609 (better) / 3,609 (better) |
| ii: minimum wage, owns a home | -103 (worse) / -103 (worse) | -4,944 (worse) / -4,944 (worse) | -535 (worse) / -535 (worse) | 3,609 (better) / 3,609 (better) |
| iii: asset-rich income-poor pensioner | -2,425 (worse) / -2,425 (worse) | -8,486 (worse) / -8,486 (worse) | -69 (worse) / -69 (worse) | 3,076 (better) / 3,076 (better) |
| iv: median earner | 2,383 (better) / 2,383 (better) | -1,413 (worse) / -1,413 (worse) | -547 (worse) / -547 (worse) | 4,764 (better) / 4,764 (better) |
| v: high earner | -410 (worse) / -410 (worse) | -1,947 (worse) / -1,947 (worse) | 12,384 (better) / 12,384 (better) | 12,464 (better) / 12,464 (better) |

### Situation b, descent: 5m start, 40 years, end threshold 150,000, nine all replaced

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 11,680 (better) / 9,612 (better) | 11,041 (better) / 8,972 (better) | 11,634 (better) / 9,566 (better) | 11,680 (better) / 9,612 (better) |
| ii: minimum wage, owns a home | 9,823 (better) / 7,754 (better) | -493 (worse) / -2,562 (worse) | 3,080 (better) / 1,011 (better) | 11,680 (better) / 9,612 (better) |
| iii: asset-rich income-poor pensioner | 5,054 (better) / 5,715 (better) | -8,958 (worse) / -8,297 (worse) | -2,872 (worse) / -2,211 (worse) | 8,059 (better) / 8,720 (better) |
| iv: median earner | 19,527 (better) / 17,368 (better) | 11,396 (better) / 9,237 (better) | 10,302 (better) / 8,143 (better) | 19,527 (better) / 17,368 (better) |
| v: high earner | 55,203 (better) / 68,627 (better) | 35,814 (better) / 49,237 (better) | 63,522 (better) / 76,945 (better) | 63,853 (better) / 77,277 (better) |

### Situation b, descent: 5m start, 40 years, end threshold 150,000, nine at the run's replaced share

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 4,252 (better) / 4,087 (better) | 9,125 (better) / 7,318 (better) | 11,634 (better) / 9,566 (better) | 11,680 (better) / 9,612 (better) |
| ii: minimum wage, owns a home | 2,053 (better) / 1,991 (better) | -1,994 (worse) / -3,652 (worse) | 3,080 (better) / 1,011 (better) | 11,680 (better) / 9,612 (better) |
| iii: asset-rich income-poor pensioner | 48 (better) / 136 (better) | -9,606 (worse) / -9,102 (worse) | -2,872 (worse) / -2,211 (worse) | 8,059 (better) / 8,720 (better) |
| iv: median earner | 4,659 (better) / 4,438 (better) | 7,460 (better) / 5,849 (better) | 10,302 (better) / 8,143 (better) | 19,527 (better) / 17,368 (better) |
| v: high earner | 4,463 (better) / 5,286 (better) | 22,085 (better) / 32,945 (better) | 63,522 (better) / 76,945 (better) | 63,853 (better) / 77,277 (better) |

### Situation b, descent: 5m start, 40 years, end threshold 150,000, six all replaced

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 3,609 (better) / 3,609 (better) | 2,970 (better) / 2,970 (better) | 3,563 (better) / 3,563 (better) | 3,609 (better) / 3,609 (better) |
| ii: minimum wage, owns a home | 1,751 (better) / 1,751 (better) | -8,564 (worse) / -8,564 (worse) | -4,991 (worse) / -4,991 (worse) | 3,609 (better) / 3,609 (better) |
| iii: asset-rich income-poor pensioner | 70 (better) / 70 (better) | -13,941 (worse) / -13,941 (worse) | -7,855 (worse) / -7,855 (worse) | 3,076 (better) / 3,076 (better) |
| iv: median earner | 4,764 (better) / 4,764 (better) | -3,366 (worse) / -3,366 (worse) | -4,461 (worse) / -4,461 (worse) | 4,764 (better) / 4,764 (better) |
| v: high earner | 3,815 (better) / 3,815 (better) | -15,575 (worse) / -15,575 (worse) | 12,133 (better) / 12,133 (better) | 12,464 (better) / 12,464 (better) |

### Situation b, descent: 5m start, 40 years, end threshold 150,000, six at the run's replaced share

| household | y30: proportional / etb | y60: proportional / etb | y100: proportional / etb | y200: proportional / etb |
|---|---|---|---|---|
| i: minimum wage, no wealth | 3,609 (better) / 3,609 (better) | 2,970 (better) / 2,970 (better) | 3,563 (better) / 3,563 (better) | 3,609 (better) / 3,609 (better) |
| ii: minimum wage, owns a home | 1,618 (better) / 1,618 (better) | -8,564 (worse) / -8,564 (worse) | -4,991 (worse) / -4,991 (worse) | 3,609 (better) / 3,609 (better) |
| iii: asset-rich income-poor pensioner | -169 (worse) / -169 (worse) | -13,941 (worse) / -13,941 (worse) | -7,855 (worse) / -7,855 (worse) | 3,076 (better) / 3,076 (better) |
| iv: median earner | 3,645 (better) / 3,645 (better) | -3,366 (worse) / -3,366 (worse) | -4,461 (worse) / -4,461 (worse) | 4,764 (better) / 4,764 (better) |
| v: high earner | 1,520 (better) / 1,520 (better) | -15,575 (worse) / -15,575 (worse) | 12,133 (better) / 12,133 (better) | 12,464 (better) / 12,464 (better) |

## Every changed verdict: household x cell x year, joint reading, median over paths

A verdict changes when the median position is better / same / worse under `etb` than under `proportional`. Years 30, 60, 100 and 200; the nine and the six, all replaced (limit) and at the run's replaced share.

| situation | path | end | household | set | mode | year | proportional | etb |
|---|---|---:|---|---|---|---:|---|---|
| b | fixed | 75,000 | v: high earner | nine | run | 30 | -3 (same) | 1,111 (better) |
| b | fixed | 150,000 | ii: minimum wage, owns a home | nine | run | 60 | 1,203 (better) | -606 (worse) |
| b | fixed | 300,000 | ii: minimum wage, owns a home | nine | run | 60 | 292 (better) | -817 (worse) |
| b | fixed | 600,000 | iv: median earner | nine | limit | 100 | 80 (better) | -2,079 (worse) |
| b | w5m_n40_log_linear | 300,000 | ii: minimum wage, owns a home | nine | limit | 60 | 935 (better) | -1,133 (worse) |
| b | w5m_n40_log_linear | 300,000 | iv: median earner | nine | limit | 100 | 1,815 (better) | -344 (worse) |
| b | w5m_n40_log_linear | 300,000 | iv: median earner | nine | run | 100 | 1,815 (better) | -344 (worse) |
| b | w5m_n40_log_linear | 600,000 | iv: median earner | nine | limit | 100 | 72 (better) | -2,087 (worse) |
| b | w5m_n40_log_linear | 600,000 | v: high earner | nine | run | 100 | -811 (worse) | 12,612 (better) |
| b | w1m_n20_log_linear | 150,000 | ii: minimum wage, owns a home | nine | limit | 60 | 1,827 (better) | -242 (worse) |
| b | w1m_n20_log_linear | 150,000 | ii: minimum wage, owns a home | nine | run | 30 | 66 (better) | -84 (worse) |
| b | w1m_n20_log_linear | 150,000 | ii: minimum wage, owns a home | nine | run | 60 | 138 (better) | -1,416 (worse) |
| b | w1m_n20_log_linear | 150,000 | v: high earner | nine | run | 30 | 62 (same) | 1,209 (better) |

13 changed verdicts.

## The beneficiary bloc and the burden under both incidences (M16, M17; mean over paths)

### Situation a, fixed, end threshold 150,000

| set | incidence | bloc y10 | bloc y30 | bloc y60 | bloc y100 | first year bloc >50% (never) | held / fell | burden share y10 / y30 | peak burden mean D1 / D5 / D10 (GBP) | rebate-sized, % of GDP, summed over deciles |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| six | proportional | 13% | 63% | 79% | 77% | 6.0 (0%) | 0% / 100% | 39% / 35% | 45,041 / 43,641 / 37,522 | 51.7 |
| six | etb | 13% | 63% | 79% | 77% | 6.0 (0%) | 0% / 100% | 39% / 35% | 45,041 / 43,641 / 37,522 | 51.7 |
| nine | proportional | 13% | 63% | 83% | 90% | 6.0 (0%) | 0% / 100% | 39% / 35% | 42,597 / 37,159 / 28,077 | 40.9 |
| nine | etb | 13% | 63% | 83% | 90% | 6.0 (0%) | 0% / 100% | 39% / 35% | 42,304 / 37,913 / 26,554 | 41.5 |

### Situation a, descent: 5m start, 40 years, end threshold 150,000

| set | incidence | bloc y10 | bloc y30 | bloc y60 | bloc y100 | first year bloc >50% (never) | held / fell | burden share y10 / y30 | peak burden mean D1 / D5 / D10 (GBP) | rebate-sized, % of GDP, summed over deciles |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| six | proportional | 0% | 80% | 78% | 74% | 15.5 (0%) | 1% / 99% | 1% / 19% | 53,804 / 52,418 / 46,824 | 62.3 |
| six | etb | 0% | 80% | 78% | 74% | 15.5 (0%) | 1% / 99% | 1% / 19% | 53,804 / 52,418 / 46,824 | 62.3 |
| nine | proportional | 0% | 80% | 82% | 87% | 15.5 (0%) | 4% / 96% | 1% / 19% | 51,619 / 47,242 / 44,572 | 52.2 |
| nine | etb | 0% | 80% | 82% | 86% | 15.5 (0%) | 4% / 96% | 1% / 19% | 51,306 / 47,720 / 43,576 | 52.7 |

### Situation a, descent: 10m start, 100 years, end threshold 150,000

| set | incidence | bloc y10 | bloc y30 | bloc y60 | bloc y100 | first year bloc >50% (never) | held / fell | burden share y10 / y30 | peak burden mean D1 / D5 / D10 (GBP) | rebate-sized, % of GDP, summed over deciles |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| six | proportional | 0% | 91% | 89% | 62% | 23.0 (0%) | 0% / 100% | 0% / 1% | 90,286 / 88,887 / 83,333 | 106.8 |
| six | etb | 0% | 91% | 89% | 62% | 23.0 (0%) | 0% / 100% | 0% / 1% | 90,286 / 88,887 / 83,333 | 106.8 |
| nine | proportional | 0% | 91% | 91% | 70% | 23.0 (0%) | 1% / 99% | 0% / 1% | 87,704 / 82,127 / 80,880 | 94.8 |
| nine | etb | 0% | 91% | 91% | 70% | 23.0 (0%) | 1% / 99% | 0% / 1% | 87,374 / 83,047 / 82,596 | 95.2 |

### Situation a, descent: 1m start, 20 years, end threshold 150,000

| set | incidence | bloc y10 | bloc y30 | bloc y60 | bloc y100 | first year bloc >50% (never) | held / fell | burden share y10 / y30 | peak burden mean D1 / D5 / D10 (GBP) | rebate-sized, % of GDP, summed over deciles |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| six | proportional | 4% | 68% | 79% | 76% | 16.5 (0%) | 0% / 100% | 14% / 32% | 47,483 / 46,076 / 40,214 | 54.7 |
| six | etb | 4% | 68% | 79% | 76% | 16.5 (0%) | 0% / 100% | 14% / 32% | 47,483 / 46,076 / 40,214 | 54.7 |
| nine | proportional | 4% | 68% | 84% | 89% | 16.5 (0%) | 1% / 99% | 14% / 32% | 45,230 / 40,317 / 32,926 | 44.7 |
| nine | etb | 4% | 68% | 84% | 88% | 16.5 (0%) | 1% / 99% | 14% / 32% | 44,937 / 41,015 / 31,508 | 45.2 |

### Situation b, fixed, end threshold 150,000

| set | incidence | bloc y10 | bloc y30 | bloc y60 | bloc y100 | first year bloc >50% (never) | held / fell | burden share y10 / y30 | peak burden mean D1 / D5 / D10 (GBP) | rebate-sized, % of GDP, summed over deciles |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| six | proportional | 6% | 68% | 53% | 65% | 14.5 (0%) | 0% / 100% | 55% / 32% | 86,428 / 84,753 / 78,542 | 102.2 |
| six | etb | 6% | 68% | 53% | 65% | 14.5 (0%) | 0% / 100% | 55% / 32% | 86,428 / 84,753 / 78,542 | 102.2 |
| nine | proportional | 6% | 72% | 78% | 82% | 14.5 (0%) | 0% / 100% | 55% / 28% | 81,692 / 77,666 / 56,914 | 82.4 |
| nine | etb | 6% | 71% | 76% | 81% | 14.5 (0%) | 0% / 100% | 55% / 29% | 81,124 / 77,915 / 48,897 | 83.0 |

### Situation b, descent: 5m start, 40 years, end threshold 150,000

| set | incidence | bloc y10 | bloc y30 | bloc y60 | bloc y100 | first year bloc >50% (never) | held / fell | burden share y10 / y30 | peak burden mean D1 / D5 / D10 (GBP) | rebate-sized, % of GDP, summed over deciles |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| six | proportional | 0% | 75% | 46% | 61% | 13.0 (0%) | 0% / 100% | 1% / 25% | 115,358 / 113,670 / 107,700 | 137.5 |
| six | etb | 0% | 75% | 46% | 61% | 13.0 (0%) | 0% / 100% | 1% / 25% | 115,358 / 113,670 / 107,700 | 137.5 |
| nine | proportional | 0% | 78% | 69% | 77% | 13.0 (0%) | 0% / 100% | 1% / 22% | 110,500 / 108,582 / 95,870 | 116.9 |
| nine | etb | 0% | 78% | 68% | 76% | 13.0 (0%) | 0% / 100% | 1% / 22% | 109,906 / 108,316 / 89,332 | 117.3 |

### Situation b, descent: 10m start, 100 years, end threshold 150,000

| set | incidence | bloc y10 | bloc y30 | bloc y60 | bloc y100 | first year bloc >50% (never) | held / fell | burden share y10 / y30 | peak burden mean D1 / D5 / D10 (GBP) | rebate-sized, % of GDP, summed over deciles |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| six | proportional | 0% | 99% | 58% | 33% | 13.0 (0%) | 0% / 100% | 0% / 1% | 247,561 / 245,873 / 238,173 | 298.8 |
| six | etb | 0% | 99% | 58% | 33% | 13.0 (0%) | 0% / 100% | 0% / 1% | 247,561 / 245,873 / 238,173 | 298.8 |
| nine | proportional | 0% | 99% | 64% | 47% | 13.0 (0%) | 0% / 100% | 0% / 1% | 242,620 / 232,144 / 231,170 | 276.3 |
| nine | etb | 0% | 99% | 63% | 46% | 13.0 (0%) | 0% / 100% | 0% / 1% | 241,965 / 233,845 / 228,854 | 276.6 |

### Situation b, descent: 1m start, 20 years, end threshold 150,000

| set | incidence | bloc y10 | bloc y30 | bloc y60 | bloc y100 | first year bloc >50% (never) | held / fell | burden share y10 / y30 | peak burden mean D1 / D5 / D10 (GBP) | rebate-sized, % of GDP, summed over deciles |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| six | proportional | 3% | 65% | 51% | 64% | 15.0 (0%) | 0% / 100% | 24% / 35% | 94,197 / 92,518 / 86,481 | 111.7 |
| six | etb | 3% | 65% | 51% | 64% | 15.0 (0%) | 0% / 100% | 24% / 35% | 94,197 / 92,518 / 86,481 | 111.7 |
| nine | proportional | 3% | 69% | 75% | 81% | 15.0 (0%) | 0% / 100% | 24% / 31% | 89,436 / 86,155 / 67,966 | 91.7 |
| nine | etb | 3% | 68% | 74% | 80% | 15.0 (0%) | 0% / 100% | 24% / 32% | 88,870 / 86,215 / 59,954 | 92.2 |

## The three readings by decade: bloc, `half` (net of the WDT) and the visible majority `maj50` (M16b)

Households. **`maj50` equals the stored M16 `half` array for array**: the code has always compared a payer's position net of its WDT with half the old bill, although the M16 text said "saving". The gross reading (`gross`: the saving alone at least half the old bill, ignoring the WDT) is the row the brief called "half" and is shown beside. The pack holds no adults by decile, so no adult-weighted share is given. Mean over paths of the share of households.

### Situation a, fixed, nine taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 13% / 13% | 0% / 0% | 1% / 1% |
| 20 | 51% / 51% | 0% / 0% | 1% / 1% |
| 30 | 63% / 63% | 0% / 0% | 1% / 1% |
| 40 | 72% / 72% | 0% / 0% | 3% / 3% |
| 50 | 77% / 77% | 1% / 0% | 4% / 4% |
| 60 | 83% / 83% | 22% / 17% | 16% / 14% |
| 70 | 87% / 86% | 56% / 53% | 38% / 35% |
| 80 | 88% / 87% | 76% / 75% | 50% / 49% |
| 90 | 92% / 91% | 85% / 85% | 67% / 65% |
| 100 | 90% / 90% | 88% / 87% | 66% / 64% |

### Situation a, fixed, six taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 13% / 13% | 0% / 0% | 1% / 1% |
| 20 | 51% / 51% | 0% / 0% | 1% / 1% |
| 30 | 63% / 63% | 0% / 0% | 1% / 1% |
| 40 | 72% / 72% | 0% / 0% | 3% / 3% |
| 50 | 76% / 76% | 0% / 0% | 3% / 3% |
| 60 | 79% / 79% | 0% / 0% | 6% / 6% |
| 70 | 80% / 80% | 0% / 0% | 8% / 8% |
| 80 | 78% / 78% | 0% / 0% | 6% / 6% |
| 90 | 82% / 82% | 0% / 0% | 10% / 10% |
| 100 | 77% / 77% | 0% / 0% | 5% / 5% |

### Situation a, descent: 5m start, 40 years, nine taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 0% / 0% | 0% / 0% | 0% / 0% |
| 20 | 92% / 92% | 0% / 0% | 0% / 0% |
| 30 | 80% / 80% | 0% / 0% | 1% / 1% |
| 40 | 73% / 73% | 0% / 0% | 4% / 4% |
| 50 | 78% / 77% | 2% / 1% | 6% / 5% |
| 60 | 82% / 82% | 25% / 20% | 18% / 16% |
| 70 | 84% / 84% | 54% / 52% | 35% / 33% |
| 80 | 84% / 84% | 68% / 67% | 42% / 40% |
| 90 | 89% / 88% | 72% / 70% | 55% / 53% |
| 100 | 87% / 86% | 73% / 71% | 52% / 50% |

### Situation a, descent: 5m start, 40 years, six taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 0% / 0% | 0% / 0% | 0% / 0% |
| 20 | 92% / 92% | 0% / 0% | 0% / 0% |
| 30 | 80% / 80% | 0% / 0% | 1% / 1% |
| 40 | 73% / 73% | 0% / 0% | 4% / 4% |
| 50 | 76% / 76% | 0% / 0% | 4% / 4% |
| 60 | 78% / 78% | 0% / 0% | 8% / 8% |
| 70 | 78% / 78% | 0% / 0% | 9% / 9% |
| 80 | 75% / 75% | 0% / 0% | 7% / 7% |
| 90 | 79% / 79% | 0% / 0% | 11% / 11% |
| 100 | 74% / 74% | 0% / 0% | 6% / 6% |

### Situation a, descent: 10m start, 100 years, nine taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 0% / 0% | 0% / 0% | 0% / 0% |
| 20 | 38% / 38% | 0% / 0% | 0% / 0% |
| 30 | 91% / 91% | 0% / 0% | 0% / 0% |
| 40 | 99% / 99% | 0% / 0% | 0% / 0% |
| 50 | 95% / 95% | 0% / 0% | 1% / 1% |
| 60 | 91% / 91% | 9% / 8% | 9% / 8% |
| 70 | 87% / 86% | 32% / 29% | 22% / 21% |
| 80 | 80% / 80% | 41% / 39% | 24% / 22% |
| 90 | 78% / 78% | 45% / 43% | 30% / 29% |
| 100 | 70% / 70% | 50% / 49% | 27% / 27% |

### Situation a, descent: 10m start, 100 years, six taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 0% / 0% | 0% / 0% | 0% / 0% |
| 20 | 38% / 38% | 0% / 0% | 0% / 0% |
| 30 | 91% / 91% | 0% / 0% | 0% / 0% |
| 40 | 99% / 99% | 0% / 0% | 0% / 0% |
| 50 | 94% / 94% | 0% / 0% | 1% / 1% |
| 60 | 89% / 89% | 0% / 0% | 3% / 3% |
| 70 | 83% / 83% | 0% / 0% | 6% / 6% |
| 80 | 75% / 75% | 0% / 0% | 6% / 6% |
| 90 | 72% / 72% | 0% / 0% | 13% / 13% |
| 100 | 62% / 62% | 0% / 0% | 11% / 11% |

### Situation a, descent: 1m start, 20 years, nine taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 4% / 4% | 0% / 0% | 0% / 0% |
| 20 | 64% / 64% | 0% / 0% | 1% / 1% |
| 30 | 68% / 68% | 0% / 0% | 2% / 2% |
| 40 | 77% / 77% | 0% / 0% | 4% / 4% |
| 50 | 80% / 80% | 2% / 0% | 5% / 5% |
| 60 | 84% / 84% | 30% / 24% | 21% / 18% |
| 70 | 87% / 86% | 61% / 59% | 40% / 39% |
| 80 | 87% / 86% | 73% / 71% | 48% / 46% |
| 90 | 91% / 90% | 76% / 75% | 60% / 59% |
| 100 | 89% / 88% | 76% / 76% | 58% / 56% |

### Situation a, descent: 1m start, 20 years, six taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 4% / 4% | 0% / 0% | 0% / 0% |
| 20 | 64% / 64% | 0% / 0% | 1% / 1% |
| 30 | 68% / 68% | 0% / 0% | 2% / 2% |
| 40 | 77% / 77% | 0% / 0% | 4% / 4% |
| 50 | 78% / 78% | 0% / 0% | 4% / 4% |
| 60 | 79% / 79% | 0% / 0% | 7% / 7% |
| 70 | 80% / 80% | 0% / 0% | 8% / 8% |
| 80 | 77% / 77% | 0% / 0% | 7% / 7% |
| 90 | 81% / 81% | 0% / 0% | 10% / 10% |
| 100 | 76% / 76% | 0% / 0% | 6% / 6% |

### Situation b, fixed, nine taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 6% / 6% | 0% / 0% | 0% / 0% |
| 20 | 49% / 49% | 0% / 0% | 1% / 1% |
| 30 | 72% / 71% | 5% / 1% | 5% / 4% |
| 40 | 77% / 76% | 92% / 94% | 48% / 47% |
| 50 | 76% / 74% | 97% / 97% | 58% / 56% |
| 60 | 78% / 76% | 99% / 98% | 64% / 62% |
| 70 | 78% / 77% | 99% / 99% | 66% / 64% |
| 80 | 77% / 75% | 100% / 100% | 64% / 63% |
| 90 | 84% / 83% | 100% / 100% | 75% / 74% |
| 100 | 82% / 81% | 100% / 100% | 73% / 72% |

### Situation b, fixed, six taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 6% / 6% | 0% / 0% | 0% / 0% |
| 20 | 49% / 49% | 0% / 0% | 1% / 1% |
| 30 | 68% / 68% | 0% / 0% | 3% / 3% |
| 40 | 61% / 61% | 0% / 0% | 6% / 6% |
| 50 | 51% / 51% | 0% / 0% | 5% / 5% |
| 60 | 53% / 53% | 0% / 0% | 8% / 8% |
| 70 | 56% / 56% | 0% / 0% | 9% / 9% |
| 80 | 53% / 53% | 0% / 0% | 6% / 6% |
| 90 | 67% / 67% | 0% / 0% | 10% / 10% |
| 100 | 65% / 65% | 0% / 0% | 4% / 4% |

### Situation b, descent: 5m start, 40 years, nine taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 0% / 0% | 0% / 0% | 0% / 0% |
| 20 | 91% / 91% | 0% / 0% | 0% / 0% |
| 30 | 78% / 78% | 4% / 1% | 4% / 2% |
| 40 | 67% / 66% | 66% / 65% | 30% / 29% |
| 50 | 64% / 63% | 88% / 87% | 41% / 40% |
| 60 | 69% / 68% | 99% / 100% | 54% / 53% |
| 70 | 72% / 71% | 100% / 100% | 60% / 59% |
| 80 | 70% / 68% | 100% / 100% | 58% / 57% |
| 90 | 79% / 78% | 100% / 100% | 71% / 70% |
| 100 | 77% / 76% | 100% / 100% | 69% / 68% |

### Situation b, descent: 5m start, 40 years, six taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 0% / 0% | 0% / 0% | 0% / 0% |
| 20 | 91% / 91% | 0% / 0% | 0% / 0% |
| 30 | 75% / 75% | 0% / 0% | 2% / 2% |
| 40 | 56% / 56% | 0% / 0% | 5% / 5% |
| 50 | 46% / 46% | 0% / 0% | 4% / 4% |
| 60 | 46% / 46% | 0% / 0% | 8% / 8% |
| 70 | 49% / 49% | 0% / 0% | 10% / 10% |
| 80 | 46% / 46% | 0% / 0% | 7% / 7% |
| 90 | 61% / 61% | 0% / 0% | 11% / 11% |
| 100 | 61% / 61% | 0% / 0% | 5% / 5% |

### Situation b, descent: 10m start, 100 years, nine taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 0% / 0% | 0% / 0% | 0% / 0% |
| 20 | 99% / 99% | 0% / 0% | 0% / 0% |
| 30 | 99% / 99% | 2% / 1% | 2% / 1% |
| 40 | 94% / 94% | 20% / 18% | 17% / 16% |
| 50 | 76% / 76% | 22% / 19% | 13% / 12% |
| 60 | 64% / 63% | 32% / 29% | 17% / 16% |
| 70 | 58% / 57% | 72% / 71% | 31% / 30% |
| 80 | 50% / 50% | 98% / 99% | 37% / 36% |
| 90 | 53% / 52% | 100% / 100% | 44% / 43% |
| 100 | 47% / 46% | 100% / 100% | 39% / 39% |

### Situation b, descent: 10m start, 100 years, six taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 0% / 0% | 0% / 0% | 0% / 0% |
| 20 | 99% / 99% | 0% / 0% | 0% / 0% |
| 30 | 99% / 99% | 0% / 0% | 0% / 0% |
| 40 | 93% / 93% | 0% / 0% | 1% / 1% |
| 50 | 73% / 73% | 0% / 0% | 1% / 1% |
| 60 | 58% / 58% | 0% / 0% | 4% / 4% |
| 70 | 46% / 46% | 0% / 0% | 6% / 6% |
| 80 | 34% / 34% | 0% / 0% | 8% / 8% |
| 90 | 37% / 37% | 0% / 0% | 13% / 13% |
| 100 | 33% / 33% | 0% / 0% | 8% / 8% |

### Situation b, descent: 1m start, 20 years, nine taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 3% / 3% | 0% / 0% | 0% / 0% |
| 20 | 47% / 47% | 0% / 0% | 1% / 1% |
| 30 | 69% / 68% | 4% / 1% | 4% / 4% |
| 40 | 74% / 73% | 90% / 92% | 45% / 44% |
| 50 | 73% / 72% | 97% / 97% | 56% / 54% |
| 60 | 75% / 74% | 99% / 99% | 62% / 61% |
| 70 | 76% / 75% | 100% / 100% | 64% / 63% |
| 80 | 75% / 73% | 100% / 100% | 63% / 61% |
| 90 | 83% / 82% | 100% / 100% | 75% / 73% |
| 100 | 81% / 80% | 100% / 100% | 72% / 71% |

### Situation b, descent: 1m start, 20 years, six taxes

| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |
|---:|---|---|---|
| 10 | 3% / 3% | 0% / 0% | 0% / 0% |
| 20 | 47% / 47% | 0% / 0% | 1% / 1% |
| 30 | 65% / 65% | 0% / 0% | 3% / 3% |
| 40 | 60% / 60% | 0% / 0% | 6% / 6% |
| 50 | 49% / 49% | 0% / 0% | 4% / 4% |
| 60 | 51% / 51% | 0% / 0% | 8% / 8% |
| 70 | 54% / 54% | 0% / 0% | 9% / 9% |
| 80 | 51% / 51% | 0% / 0% | 6% / 6% |
| 90 | 65% / 65% | 0% / 0% | 11% / 11% |
| 100 | 64% / 64% | 0% / 0% | 4% / 4% |

### First year each reading passes 50% of households, whether it holds to the horizon or falls back (nine taxes; median first year, share of paths never / held / fell)

| situation | path | incidence | bloc | gross | maj50 |
|---|---|---|---|---|---|
| a | fixed | proportional | 6; 0% / 0% / 100% | 67; 5% / 95% / 0% | 62; 1% / 0% / 98% |
| a | fixed | etb | 6; 0% / 0% / 100% | 69; 6% / 94% / 0% | 63; 1% / 0% / 98% |
| a | descent: 5m start, 40 years | proportional | 16; 0% / 4% / 96% | 66; 9% / 91% / 0% | 60; 2% / 1% / 97% |
| a | descent: 5m start, 40 years | etb | 16; 0% / 4% / 96% | 68; 12% / 88% / 0% | 60; 2% / 1% / 97% |
| a | descent: 10m start, 100 years | proportional | 23; 0% / 1% / 99% | 88; 12% / 88% / 0% | 81; 2% / 0% / 98% |
| a | descent: 10m start, 100 years | etb | 23; 0% / 1% / 99% | 97; 12% / 88% / 0% | 83; 2% / 0% / 98% |
| a | descent: 1m start, 20 years | proportional | 16; 0% / 1% / 99% | 63; 10% / 90% / 0% | 60; 1% / 0% / 98% |
| a | descent: 1m start, 20 years | etb | 16; 0% / 1% / 99% | 65; 12% / 88% / 0% | 61; 1% / 0% / 98% |
| b | fixed | proportional | 14; 0% / 0% / 100% | 33; 0% / 100% / 0% | 37; 0% / 0% / 100% |
| b | fixed | etb | 14; 0% / 0% / 100% | 35; 0% / 100% / 0% | 37; 0% / 0% / 100% |
| b | descent: 5m start, 40 years | proportional | 13; 0% / 0% / 100% | 35; 0% / 100% / 0% | 40; 0% / 0% / 100% |
| b | descent: 5m start, 40 years | etb | 13; 0% / 0% / 100% | 36; 0% / 100% / 0% | 40; 0% / 0% / 100% |
| b | descent: 10m start, 100 years | proportional | 13; 0% / 0% / 100% | 65; 0% / 100% / 0% | 66; 0% / 0% / 100% |
| b | descent: 10m start, 100 years | etb | 13; 0% / 0% / 100% | 66; 0% / 100% / 0% | 66; 0% / 0% / 100% |
| b | descent: 1m start, 20 years | proportional | 15; 0% / 0% / 100% | 34; 0% / 100% / 0% | 37; 0% / 0% / 100% |
| b | descent: 1m start, 20 years | etb | 15; 0% / 0% / 100% | 36; 0% / 100% / 0% | 37; 0% / 0% / 100% |

Same for the six taxes:

| situation | path | incidence | bloc | gross | maj50 |
|---|---|---|---|---|---|
| a | fixed | proportional | 6; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 78; 4% / 0% / 96% |
| a | fixed | etb | 6; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 78; 4% / 0% / 96% |
| a | descent: 5m start, 40 years | proportional | 16; 0% / 1% / 99% | n/a; 100% / 0% / 0% | 76; 4% / 0% / 96% |
| a | descent: 5m start, 40 years | etb | 16; 0% / 1% / 99% | n/a; 100% / 0% / 0% | 76; 4% / 0% / 96% |
| a | descent: 10m start, 100 years | proportional | 23; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 92; 2% / 0% / 98% |
| a | descent: 10m start, 100 years | etb | 23; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 92; 2% / 0% / 98% |
| a | descent: 1m start, 20 years | proportional | 16; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 77; 4% / 0% / 96% |
| a | descent: 1m start, 20 years | etb | 16; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 77; 4% / 0% / 96% |
| b | fixed | proportional | 14; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 52; 2% / 0% / 98% |
| b | fixed | etb | 14; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 52; 2% / 0% / 98% |
| b | descent: 5m start, 40 years | proportional | 13; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 54; 2% / 0% / 98% |
| b | descent: 5m start, 40 years | etb | 13; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 54; 2% / 0% / 98% |
| b | descent: 10m start, 100 years | proportional | 13; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 76; 2% / 0% / 98% |
| b | descent: 10m start, 100 years | etb | 13; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 76; 2% / 0% / 98% |
| b | descent: 1m start, 20 years | proportional | 15; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 52; 2% / 0% / 98% |
| b | descent: 1m start, 20 years | etb | 15; 0% / 0% / 100% | n/a; 100% / 0% / 0% | 52; 2% / 0% / 98% |

