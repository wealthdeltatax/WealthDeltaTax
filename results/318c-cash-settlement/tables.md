# 318c: what "worse off" looks like in cash: a bill, a sale or a deferral

Study run: brief 318c, commit `5ef52f7f`, council cells of 305c, end threshold GBP 150,000 an adult, incidence `etb`, 100 paths, seed 20261118, 120 years, years read [30, 60, 100]. Pounds a household a year, base-year pounds, medians over paths. Failed cells: none. The income-mode cap (10% of income) is this study's assumption.

Routes: **A** cash from savings (units of the line's financial wealth sold); **B** the asset (sold in `sale`, deferred on the lien in `lien`, paid from income up to the cap and the rest by sale in `income`); **C** in kind (shares transferred); **D** deferred (an accrued liability settled at a reset, death or the horizon). *Assessed* is the year's whole WDT by route; *paid in life* is the model's own in-life net (305c's reading: what is actually paid, a deferral not yet in it).

## 1. The WDT by route and mode

| case | household | mode | year | assessed | A cash from savings | B asset | C in kind | D deferred | income paid | paid in life |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| a, fixed | i minimum wage, no wealth | sale (central) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, fixed | i minimum wage, no wealth | sale (central) | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, fixed | i minimum wage, no wealth | sale (central) | 100 | 687 | 368 | 184 | 0 | 136 | 0 | 612 |
| a, fixed | i minimum wage, no wealth | lien | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, fixed | i minimum wage, no wealth | lien | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, fixed | i minimum wage, no wealth | lien | 100 | 690 | 367 | 190 | 0 | 135 | 0 | 426 |
| a, fixed | i minimum wage, no wealth | income (cap 10% of income) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, fixed | i minimum wage, no wealth | income (cap 10% of income) | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, fixed | i minimum wage, no wealth | income (cap 10% of income) | 100 | 687 | 368 | 184 | 0 | 136 | 0 | 612 |
| a, fixed | ii minimum wage, owns a home | sale (central) | 30 | 341 | 179 | 89 | 6 | 66 | 0 | 297 |
| a, fixed | ii minimum wage, owns a home | sale (central) | 60 | 1,129 | 594 | 297 | 4 | 234 | 0 | 986 |
| a, fixed | ii minimum wage, owns a home | sale (central) | 100 | 4,597 | 1,994 | 997 | 2 | 1,211 | 0 | 1,897 |
| a, fixed | ii minimum wage, owns a home | lien | 30 | 339 | 178 | 89 | 6 | 66 | 0 | 207 |
| a, fixed | ii minimum wage, owns a home | lien | 60 | 1,130 | 588 | 305 | 4 | 231 | 0 | 682 |
| a, fixed | ii minimum wage, owns a home | lien | 100 | 4,334 | 1,934 | 1,154 | 2 | 1,178 | 0 | 1,414 |
| a, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 406 | 209 | 114 | 7 | 76 | 114 | 356 |
| a, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 1,184 | 582 | 374 | 4 | 229 | 374 | 1,044 |
| a, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 4,907 | 1,322 | 1,822 | 1 | 1,084 | 1,753 | 2,547 |
| a, fixed | iii asset-rich income-poor pensioner | sale (central) | 30 | 341 | 179 | 89 | 6 | 66 | 0 | 297 |
| a, fixed | iii asset-rich income-poor pensioner | sale (central) | 60 | 1,129 | 594 | 297 | 4 | 234 | 0 | 986 |
| a, fixed | iii asset-rich income-poor pensioner | sale (central) | 100 | 4,597 | 1,994 | 997 | 2 | 1,211 | 0 | 1,897 |
| a, fixed | iii asset-rich income-poor pensioner | lien | 30 | 339 | 178 | 89 | 6 | 66 | 0 | 207 |
| a, fixed | iii asset-rich income-poor pensioner | lien | 60 | 1,130 | 588 | 305 | 4 | 231 | 0 | 682 |
| a, fixed | iii asset-rich income-poor pensioner | lien | 100 | 4,334 | 1,934 | 1,154 | 2 | 1,178 | 0 | 1,414 |
| a, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 406 | 209 | 114 | 7 | 76 | 114 | 356 |
| a, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 1,184 | 582 | 374 | 4 | 229 | 374 | 1,044 |
| a, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 4,907 | 1,322 | 1,822 | 1 | 1,084 | 1,753 | 2,547 |
| a, fixed | iv median earner | sale (central) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, fixed | iv median earner | sale (central) | 60 | 744 | 397 | 198 | 3 | 148 | 0 | 658 |
| a, fixed | iv median earner | sale (central) | 100 | 3,217 | 1,412 | 706 | 1 | 796 | 0 | 1,353 |
| a, fixed | iv median earner | lien | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, fixed | iv median earner | lien | 60 | 745 | 394 | 202 | 3 | 147 | 0 | 458 |
| a, fixed | iv median earner | lien | 100 | 3,191 | 1,381 | 773 | 1 | 780 | 0 | 1,019 |
| a, fixed | iv median earner | income (cap 10% of income) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, fixed | iv median earner | income (cap 10% of income) | 60 | 762 | 393 | 226 | 3 | 146 | 226 | 676 |
| a, fixed | iv median earner | income (cap 10% of income) | 100 | 3,567 | 1,023 | 1,201 | 1 | 737 | 1,236 | 1,885 |
| a, fixed | v high earner | sale (central) | 30 | 2,093 | 1,079 | 540 | 37 | 437 | 0 | 1,791 |
| a, fixed | v high earner | sale (central) | 60 | 5,201 | 1,917 | 958 | 16 | 1,199 | 0 | 3,182 |
| a, fixed | v high earner | sale (central) | 100 | 17,939 | 3,696 | 1,834 | 9 | 6,571 | 0 | 81 |
| a, fixed | v high earner | lien | 30 | 2,082 | 1,073 | 536 | 37 | 436 | 0 | 1,245 |
| a, fixed | v high earner | lien | 60 | 5,227 | 1,976 | 1,270 | 15 | 1,169 | 0 | 2,244 |
| a, fixed | v high earner | lien | 100 | 18,282 | 3,668 | 2,810 | 8 | 5,365 | 0 | 56 |
| a, fixed | v high earner | income (cap 10% of income) | 30 | 2,179 | 1,073 | 634 | 37 | 435 | 634 | 1,878 |
| a, fixed | v high earner | income (cap 10% of income) | 60 | 5,637 | 1,926 | 1,730 | 14 | 1,165 | 1,684 | 3,685 |
| a, fixed | v high earner | income (cap 10% of income) | 100 | 20,082 | 2,611 | 2,615 | 5 | 5,228 | 982 | 912 |
| a, one descent | i minimum wage, no wealth | sale (central) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | i minimum wage, no wealth | sale (central) | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | i minimum wage, no wealth | sale (central) | 100 | 687 | 368 | 184 | 0 | 136 | 0 | 612 |
| a, one descent | i minimum wage, no wealth | lien | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | i minimum wage, no wealth | lien | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | i minimum wage, no wealth | lien | 100 | 690 | 367 | 190 | 0 | 135 | 0 | 426 |
| a, one descent | i minimum wage, no wealth | income (cap 10% of income) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | i minimum wage, no wealth | income (cap 10% of income) | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | i minimum wage, no wealth | income (cap 10% of income) | 100 | 687 | 368 | 184 | 0 | 136 | 0 | 612 |
| a, one descent | ii minimum wage, owns a home | sale (central) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | ii minimum wage, owns a home | sale (central) | 60 | 1,209 | 642 | 321 | 5 | 242 | 0 | 1,065 |
| a, one descent | ii minimum wage, owns a home | sale (central) | 100 | 4,719 | 2,092 | 1,046 | 2 | 1,235 | 0 | 2,013 |
| a, one descent | ii minimum wage, owns a home | lien | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | ii minimum wage, owns a home | lien | 60 | 1,211 | 637 | 329 | 5 | 241 | 0 | 739 |
| a, one descent | ii minimum wage, owns a home | lien | 100 | 4,542 | 2,037 | 1,170 | 2 | 1,207 | 0 | 1,596 |
| a, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 1,245 | 637 | 363 | 5 | 240 | 363 | 1,102 |
| a, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 5,044 | 1,467 | 1,801 | 1 | 1,133 | 2,001 | 2,794 |
| a, one descent | iii asset-rich income-poor pensioner | sale (central) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | iii asset-rich income-poor pensioner | sale (central) | 60 | 1,209 | 642 | 321 | 5 | 242 | 0 | 1,065 |
| a, one descent | iii asset-rich income-poor pensioner | sale (central) | 100 | 4,719 | 2,092 | 1,046 | 2 | 1,235 | 0 | 2,013 |
| a, one descent | iii asset-rich income-poor pensioner | lien | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | iii asset-rich income-poor pensioner | lien | 60 | 1,211 | 637 | 329 | 5 | 241 | 0 | 739 |
| a, one descent | iii asset-rich income-poor pensioner | lien | 100 | 4,542 | 2,037 | 1,170 | 2 | 1,207 | 0 | 1,596 |
| a, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 1,245 | 637 | 363 | 5 | 240 | 363 | 1,102 |
| a, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 5,044 | 1,467 | 1,801 | 1 | 1,133 | 2,001 | 2,794 |
| a, one descent | iv median earner | sale (central) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | iv median earner | sale (central) | 60 | 758 | 404 | 202 | 3 | 149 | 0 | 671 |
| a, one descent | iv median earner | sale (central) | 100 | 3,334 | 1,433 | 717 | 1 | 805 | 0 | 1,432 |
| a, one descent | iv median earner | lien | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | iv median earner | lien | 60 | 759 | 402 | 206 | 3 | 149 | 0 | 466 |
| a, one descent | iv median earner | lien | 100 | 3,304 | 1,412 | 775 | 1 | 791 | 0 | 1,110 |
| a, one descent | iv median earner | income (cap 10% of income) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| a, one descent | iv median earner | income (cap 10% of income) | 60 | 774 | 401 | 224 | 3 | 148 | 224 | 688 |
| a, one descent | iv median earner | income (cap 10% of income) | 100 | 3,644 | 1,039 | 1,351 | 1 | 756 | 1,451 | 2,350 |
| a, one descent | v high earner | sale (central) | 30 | 504 | 268 | 134 | 9 | 93 | 0 | 445 |
| a, one descent | v high earner | sale (central) | 60 | 5,888 | 3,006 | 1,503 | 22 | 1,355 | 0 | 4,990 |
| a, one descent | v high earner | sale (central) | 100 | 19,214 | 3,957 | 1,979 | 8 | 6,289 | 0 | 86 |
| a, one descent | v high earner | lien | 30 | 502 | 268 | 132 | 9 | 93 | 0 | 311 |
| a, one descent | v high earner | lien | 60 | 5,936 | 2,978 | 1,434 | 22 | 1,342 | 0 | 3,455 |
| a, one descent | v high earner | lien | 100 | 19,566 | 4,092 | 3,699 | 5 | 5,491 | 0 | 407 |
| a, one descent | v high earner | income (cap 10% of income) | 30 | 506 | 268 | 136 | 9 | 93 | 136 | 447 |
| a, one descent | v high earner | income (cap 10% of income) | 60 | 6,218 | 2,944 | 1,768 | 22 | 1,335 | 1,768 | 5,249 |
| a, one descent | v high earner | income (cap 10% of income) | 100 | 20,754 | 2,825 | 3,092 | 4 | 5,860 | 1,366 | 1,637 |
| b, fixed | i minimum wage, no wealth | sale (central) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| b, fixed | i minimum wage, no wealth | sale (central) | 60 | 1,009 | 529 | 265 | 4 | 199 | 0 | 879 |
| b, fixed | i minimum wage, no wealth | sale (central) | 100 | 8,076 | 1,481 | 741 | 3 | 3,921 | 0 | 46 |
| b, fixed | i minimum wage, no wealth | lien | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| b, fixed | i minimum wage, no wealth | lien | 60 | 1,010 | 522 | 275 | 4 | 195 | 0 | 605 |
| b, fixed | i minimum wage, no wealth | lien | 100 | 7,931 | 1,726 | 1,809 | 3 | 2,297 | 0 | 124 |
| b, fixed | i minimum wage, no wealth | income (cap 10% of income) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| b, fixed | i minimum wage, no wealth | income (cap 10% of income) | 60 | 1,009 | 529 | 265 | 4 | 199 | 0 | 879 |
| b, fixed | i minimum wage, no wealth | income (cap 10% of income) | 100 | 8,076 | 1,481 | 741 | 3 | 3,921 | 0 | 46 |
| b, fixed | ii minimum wage, owns a home | sale (central) | 30 | 3,164 | 1,625 | 813 | 56 | 671 | 0 | 2,698 |
| b, fixed | ii minimum wage, owns a home | sale (central) | 60 | 13,370 | 6,141 | 3,070 | 46 | 3,664 | 0 | 10,194 |
| b, fixed | ii minimum wage, owns a home | sale (central) | 100 | 54,813 | 9,721 | 4,861 | 20 | 26,033 | 0 | 1,708 |
| b, fixed | ii minimum wage, owns a home | lien | 30 | 3,252 | 1,614 | 918 | 55 | 665 | 0 | 1,872 |
| b, fixed | ii minimum wage, owns a home | lien | 60 | 14,369 | 6,096 | 4,454 | 46 | 3,535 | 0 | 7,072 |
| b, fixed | ii minimum wage, owns a home | lien | 100 | 58,938 | 10,257 | 16,783 | 17 | 19,934 | 0 | 2,769 |
| b, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 3,391 | 1,632 | 1,029 | 56 | 674 | 1,029 | 2,922 |
| b, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 15,580 | 6,093 | 5,542 | 46 | 3,560 | 5,542 | 12,372 |
| b, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 60,572 | 7,733 | 10,610 | 13 | 22,774 | 3,730 | 7,085 |
| b, fixed | iii asset-rich income-poor pensioner | sale (central) | 30 | 3,164 | 1,625 | 813 | 56 | 671 | 0 | 2,698 |
| b, fixed | iii asset-rich income-poor pensioner | sale (central) | 60 | 13,370 | 6,141 | 3,070 | 46 | 3,664 | 0 | 10,194 |
| b, fixed | iii asset-rich income-poor pensioner | sale (central) | 100 | 54,813 | 9,721 | 4,861 | 20 | 26,033 | 0 | 1,708 |
| b, fixed | iii asset-rich income-poor pensioner | lien | 30 | 3,252 | 1,614 | 918 | 55 | 665 | 0 | 1,872 |
| b, fixed | iii asset-rich income-poor pensioner | lien | 60 | 14,369 | 6,096 | 4,454 | 46 | 3,535 | 0 | 7,072 |
| b, fixed | iii asset-rich income-poor pensioner | lien | 100 | 58,938 | 10,257 | 16,783 | 17 | 19,934 | 0 | 2,769 |
| b, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 3,391 | 1,632 | 1,029 | 56 | 674 | 1,029 | 2,922 |
| b, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 15,580 | 6,093 | 5,542 | 46 | 3,560 | 5,542 | 12,372 |
| b, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 60,572 | 7,733 | 10,610 | 13 | 22,774 | 3,730 | 7,085 |
| b, fixed | iv median earner | sale (central) | 30 | 1,998 | 1,036 | 518 | 36 | 408 | 0 | 1,720 |
| b, fixed | iv median earner | sale (central) | 60 | 9,115 | 4,316 | 2,158 | 32 | 2,341 | 0 | 7,165 |
| b, fixed | iv median earner | sale (central) | 100 | 40,891 | 8,045 | 4,022 | 15 | 17,741 | 0 | 3,577 |
| b, fixed | iv median earner | lien | 30 | 2,037 | 1,029 | 567 | 35 | 406 | 0 | 1,194 |
| b, fixed | iv median earner | lien | 60 | 9,553 | 4,244 | 2,895 | 31 | 2,273 | 0 | 4,923 |
| b, fixed | iv median earner | lien | 100 | 44,713 | 8,452 | 12,239 | 13 | 14,364 | 0 | 3,022 |
| b, fixed | iv median earner | income (cap 10% of income) | 30 | 2,104 | 1,038 | 620 | 36 | 409 | 620 | 1,825 |
| b, fixed | iv median earner | income (cap 10% of income) | 60 | 10,241 | 4,263 | 3,544 | 32 | 2,285 | 3,544 | 8,664 |
| b, fixed | iv median earner | income (cap 10% of income) | 100 | 45,741 | 6,196 | 9,318 | 10 | 15,321 | 3,911 | 7,218 |
| b, fixed | v high earner | sale (central) | 30 | 11,427 | 5,670 | 2,835 | 195 | 2,775 | 0 | 9,412 |
| b, fixed | v high earner | sale (central) | 60 | 35,028 | 11,987 | 5,994 | 90 | 12,012 | 0 | 18,387 |
| b, fixed | v high earner | sale (central) | 100 | 117,322 | 14,185 | 7,092 | 47 | 91,921 | 0 | 81 |
| b, fixed | v high earner | lien | 30 | 12,023 | 5,602 | 3,539 | 192 | 2,735 | 0 | 6,498 |
| b, fixed | v high earner | lien | 60 | 38,587 | 12,119 | 12,565 | 89 | 11,269 | 0 | 13,555 |
| b, fixed | v high earner | lien | 100 | 129,255 | 15,220 | 31,177 | 30 | 47,131 | 0 | 56 |
| b, fixed | v high earner | income (cap 10% of income) | 30 | 12,529 | 5,683 | 3,953 | 195 | 2,791 | 3,953 | 10,498 |
| b, fixed | v high earner | income (cap 10% of income) | 60 | 39,146 | 11,740 | 11,513 | 92 | 11,460 | 7,150 | 24,893 |
| b, fixed | v high earner | income (cap 10% of income) | 100 | 126,475 | 12,811 | 13,657 | 26 | 80,403 | 947 | 947 |
| b, one descent | i minimum wage, no wealth | sale (central) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| b, one descent | i minimum wage, no wealth | sale (central) | 60 | 1,009 | 529 | 265 | 4 | 199 | 0 | 879 |
| b, one descent | i minimum wage, no wealth | sale (central) | 100 | 8,089 | 1,600 | 800 | 3 | 3,921 | 0 | 46 |
| b, one descent | i minimum wage, no wealth | lien | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| b, one descent | i minimum wage, no wealth | lien | 60 | 1,010 | 522 | 275 | 4 | 195 | 0 | 605 |
| b, one descent | i minimum wage, no wealth | lien | 100 | 7,956 | 1,726 | 1,809 | 3 | 2,302 | 0 | 124 |
| b, one descent | i minimum wage, no wealth | income (cap 10% of income) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| b, one descent | i minimum wage, no wealth | income (cap 10% of income) | 60 | 1,009 | 529 | 265 | 4 | 199 | 0 | 879 |
| b, one descent | i minimum wage, no wealth | income (cap 10% of income) | 100 | 8,089 | 1,600 | 800 | 3 | 3,921 | 0 | 46 |
| b, one descent | ii minimum wage, owns a home | sale (central) | 30 | 1,397 | 743 | 371 | 26 | 258 | 0 | 1,233 |
| b, one descent | ii minimum wage, owns a home | sale (central) | 60 | 16,417 | 8,103 | 4,051 | 60 | 4,003 | 0 | 13,451 |
| b, one descent | ii minimum wage, owns a home | sale (central) | 100 | 58,599 | 11,811 | 5,906 | 22 | 27,249 | 0 | 6,600 |
| b, one descent | ii minimum wage, owns a home | lien | 30 | 1,400 | 743 | 374 | 26 | 258 | 0 | 861 |
| b, one descent | ii minimum wage, owns a home | lien | 60 | 17,132 | 7,802 | 5,095 | 58 | 3,901 | 0 | 9,050 |
| b, one descent | ii minimum wage, owns a home | lien | 100 | 64,542 | 11,694 | 19,024 | 17 | 21,982 | 0 | 6,312 |
| b, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 1,407 | 744 | 380 | 26 | 258 | 380 | 1,243 |
| b, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 17,754 | 8,033 | 5,693 | 59 | 3,972 | 5,603 | 15,042 |
| b, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 64,964 | 8,921 | 12,205 | 15 | 24,627 | 4,887 | 12,351 |
| b, one descent | iii asset-rich income-poor pensioner | sale (central) | 30 | 1,397 | 743 | 371 | 26 | 258 | 0 | 1,233 |
| b, one descent | iii asset-rich income-poor pensioner | sale (central) | 60 | 16,417 | 8,103 | 4,051 | 60 | 4,003 | 0 | 13,451 |
| b, one descent | iii asset-rich income-poor pensioner | sale (central) | 100 | 58,599 | 11,811 | 5,906 | 22 | 27,249 | 0 | 6,600 |
| b, one descent | iii asset-rich income-poor pensioner | lien | 30 | 1,400 | 743 | 374 | 26 | 258 | 0 | 861 |
| b, one descent | iii asset-rich income-poor pensioner | lien | 60 | 17,132 | 7,802 | 5,095 | 58 | 3,901 | 0 | 9,050 |
| b, one descent | iii asset-rich income-poor pensioner | lien | 100 | 64,542 | 11,694 | 19,024 | 17 | 21,982 | 0 | 6,312 |
| b, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 1,407 | 744 | 380 | 26 | 258 | 380 | 1,243 |
| b, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 17,754 | 8,033 | 5,693 | 59 | 3,972 | 5,603 | 15,042 |
| b, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 64,964 | 8,921 | 12,205 | 15 | 24,627 | 4,887 | 12,351 |
| b, one descent | iv median earner | sale (central) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| b, one descent | iv median earner | sale (central) | 60 | 10,564 | 5,445 | 2,722 | 40 | 2,502 | 0 | 9,038 |
| b, one descent | iv median earner | sale (central) | 100 | 43,584 | 9,228 | 4,614 | 17 | 18,386 | 0 | 5,715 |
| b, one descent | iv median earner | lien | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| b, one descent | iv median earner | lien | 60 | 10,910 | 5,368 | 3,225 | 40 | 2,447 | 0 | 6,226 |
| b, one descent | iv median earner | lien | 100 | 48,005 | 9,960 | 13,221 | 13 | 14,926 | 0 | 5,884 |
| b, one descent | iv median earner | income (cap 10% of income) | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| b, one descent | iv median earner | income (cap 10% of income) | 60 | 11,351 | 5,433 | 3,599 | 40 | 2,482 | 3,599 | 9,730 |
| b, one descent | iv median earner | income (cap 10% of income) | 100 | 48,541 | 7,355 | 9,617 | 10 | 16,755 | 4,465 | 10,847 |
| b, one descent | v high earner | sale (central) | 30 | 7,633 | 4,033 | 2,016 | 138 | 1,446 | 0 | 6,694 |
| b, one descent | v high earner | sale (central) | 60 | 47,148 | 20,080 | 10,040 | 148 | 14,056 | 0 | 32,068 |
| b, one descent | v high earner | sale (central) | 100 | 129,865 | 19,250 | 9,625 | 42 | 79,206 | 0 | 81 |
| b, one descent | v high earner | lien | 30 | 7,686 | 4,026 | 2,078 | 138 | 1,444 | 0 | 4,670 |
| b, one descent | v high earner | lien | 60 | 51,054 | 19,407 | 15,997 | 143 | 13,470 | 0 | 22,512 |
| b, one descent | v high earner | lien | 100 | 138,432 | 19,231 | 37,320 | 36 | 51,759 | 0 | 316 |
| b, one descent | v high earner | income (cap 10% of income) | 30 | 7,760 | 4,046 | 2,124 | 139 | 1,451 | 2,124 | 6,817 |
| b, one descent | v high earner | income (cap 10% of income) | 60 | 50,374 | 19,750 | 14,732 | 146 | 13,901 | 7,150 | 37,195 |
| b, one descent | v high earner | income (cap 10% of income) | 100 | 135,144 | 18,125 | 16,670 | 32 | 72,007 | 1,611 | 2,160 |

## 2. The bill against income and liquid assets

Percent of the household's income and of its liquid wealth (start of the year): the WDT assessed and the WDT paid in life; the share of the years 1 to the horizon in which the household pays by selling the asset (B or C above zero) and in which the cash paid exceeds its income and its liquid wealth (median over paths of the share of years).

| case | household | mode | year | assessed / income % | paid / income % | assessed / liquid % | paid / liquid % | years paying by sale % | years paid > income % | years paid > liquid % |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| a, fixed | i minimum wage, no wealth | sale (central) | 30 | 0.0 | 0.0 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, fixed | i minimum wage, no wealth | sale (central) | 60 | 0.0 | 0.0 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, fixed | i minimum wage, no wealth | sale (central) | 100 | 2.4 | 2.1 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, fixed | i minimum wage, no wealth | lien | 30 | 0.0 | 0.0 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, fixed | i minimum wage, no wealth | lien | 60 | 0.0 | 0.0 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, fixed | i minimum wage, no wealth | lien | 100 | 2.4 | 1.5 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, fixed | i minimum wage, no wealth | income (cap 10% of income) | 30 | 0.0 | 0.0 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, fixed | i minimum wage, no wealth | income (cap 10% of income) | 60 | 0.0 | 0.0 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, fixed | i minimum wage, no wealth | income (cap 10% of income) | 100 | 2.4 | 2.1 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, fixed | ii minimum wage, owns a home | sale (central) | 30 | 1.2 | 1.0 | 0.9 | 0.8 | 70.0 | 0.8 | 0.0 |
| a, fixed | ii minimum wage, owns a home | sale (central) | 60 | 3.9 | 3.4 | 1.9 | 1.7 | 70.0 | 0.8 | 0.0 |
| a, fixed | ii minimum wage, owns a home | sale (central) | 100 | 15.8 | 6.5 | 4.5 | 1.8 | 70.0 | 0.8 | 0.0 |
| a, fixed | ii minimum wage, owns a home | lien | 30 | 1.2 | 0.7 | 0.9 | 0.5 | 71.2 | 0.0 | 0.0 |
| a, fixed | ii minimum wage, owns a home | lien | 60 | 3.9 | 2.3 | 1.9 | 1.1 | 71.2 | 0.0 | 0.0 |
| a, fixed | ii minimum wage, owns a home | lien | 100 | 14.9 | 4.9 | 4.1 | 1.3 | 71.2 | 0.0 | 0.0 |
| a, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 1.4 | 1.2 | 1.0 | 0.9 | 71.2 | 2.5 | 0.0 |
| a, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 4.1 | 3.6 | 2.0 | 1.7 | 71.2 | 2.5 | 0.0 |
| a, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 16.9 | 8.8 | 4.5 | 2.3 | 71.2 | 2.5 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | sale (central) | 30 | 1.9 | 1.7 | 0.9 | 0.8 | 70.0 | 3.3 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | sale (central) | 60 | 6.3 | 5.5 | 1.9 | 1.7 | 70.0 | 3.3 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | sale (central) | 100 | 25.6 | 10.6 | 4.5 | 1.8 | 70.0 | 3.3 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | lien | 30 | 1.9 | 1.2 | 0.9 | 0.5 | 71.2 | 0.8 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | lien | 60 | 6.3 | 3.8 | 1.9 | 1.1 | 71.2 | 0.8 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | lien | 100 | 24.2 | 7.9 | 4.1 | 1.3 | 71.2 | 0.8 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 2.3 | 2.0 | 1.0 | 0.9 | 71.2 | 5.4 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 6.6 | 5.8 | 2.0 | 1.7 | 71.2 | 5.4 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 27.4 | 14.2 | 4.5 | 2.3 | 71.2 | 5.4 | 0.0 |
| a, fixed | iv median earner | sale (central) | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 60.0 | 0.0 | 0.0 |
| a, fixed | iv median earner | sale (central) | 60 | 1.4 | 1.2 | 2.2 | 2.0 | 60.0 | 0.0 | 0.0 |
| a, fixed | iv median earner | sale (central) | 100 | 6.1 | 2.5 | 5.3 | 2.2 | 60.0 | 0.0 | 0.0 |
| a, fixed | iv median earner | lien | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 60.8 | 0.0 | 0.0 |
| a, fixed | iv median earner | lien | 60 | 1.4 | 0.9 | 2.2 | 1.3 | 60.8 | 0.0 | 0.0 |
| a, fixed | iv median earner | lien | 100 | 6.0 | 1.9 | 5.1 | 1.6 | 60.8 | 0.0 | 0.0 |
| a, fixed | iv median earner | income (cap 10% of income) | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 60.8 | 0.0 | 0.0 |
| a, fixed | iv median earner | income (cap 10% of income) | 60 | 1.4 | 1.3 | 2.2 | 2.0 | 60.8 | 0.0 | 0.0 |
| a, fixed | iv median earner | income (cap 10% of income) | 100 | 6.7 | 3.5 | 5.5 | 2.9 | 60.8 | 0.0 | 0.0 |
| a, fixed | v high earner | sale (central) | 30 | 1.1 | 1.0 | 1.5 | 1.3 | 65.8 | 0.0 | 0.0 |
| a, fixed | v high earner | sale (central) | 60 | 2.8 | 1.7 | 2.8 | 1.7 | 65.8 | 0.0 | 0.0 |
| a, fixed | v high earner | sale (central) | 100 | 9.7 | 0.0 | 6.0 | 0.0 | 65.8 | 0.0 | 0.0 |
| a, fixed | v high earner | lien | 30 | 1.1 | 0.7 | 1.5 | 0.9 | 69.2 | 0.0 | 0.0 |
| a, fixed | v high earner | lien | 60 | 2.8 | 1.2 | 2.8 | 1.2 | 69.2 | 0.0 | 0.0 |
| a, fixed | v high earner | lien | 100 | 9.9 | 0.0 | 5.9 | 0.0 | 69.2 | 0.0 | 0.0 |
| a, fixed | v high earner | income (cap 10% of income) | 30 | 1.2 | 1.0 | 1.5 | 1.3 | 68.3 | 0.0 | 0.0 |
| a, fixed | v high earner | income (cap 10% of income) | 60 | 3.0 | 2.0 | 2.9 | 1.9 | 68.3 | 0.0 | 0.0 |
| a, fixed | v high earner | income (cap 10% of income) | 100 | 10.9 | 0.5 | 6.5 | 0.3 | 68.3 | 0.0 | 0.0 |
| a, one descent | i minimum wage, no wealth | sale (central) | 30 | 0.0 | 0.0 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, one descent | i minimum wage, no wealth | sale (central) | 60 | 0.0 | 0.0 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, one descent | i minimum wage, no wealth | sale (central) | 100 | 2.4 | 2.1 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, one descent | i minimum wage, no wealth | lien | 30 | 0.0 | 0.0 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, one descent | i minimum wage, no wealth | lien | 60 | 0.0 | 0.0 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, one descent | i minimum wage, no wealth | lien | 100 | 2.4 | 1.5 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, one descent | i minimum wage, no wealth | income (cap 10% of income) | 30 | 0.0 | 0.0 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, one descent | i minimum wage, no wealth | income (cap 10% of income) | 60 | 0.0 | 0.0 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, one descent | i minimum wage, no wealth | income (cap 10% of income) | 100 | 2.4 | 2.1 | n/a | n/a | 22.5 | 0.0 | n/a |
| a, one descent | ii minimum wage, owns a home | sale (central) | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 49.2 | 1.2 | 0.0 |
| a, one descent | ii minimum wage, owns a home | sale (central) | 60 | 4.2 | 3.7 | 2.0 | 1.7 | 49.2 | 1.2 | 0.0 |
| a, one descent | ii minimum wage, owns a home | sale (central) | 100 | 16.2 | 6.9 | 4.5 | 1.9 | 49.2 | 1.2 | 0.0 |
| a, one descent | ii minimum wage, owns a home | lien | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 50.0 | 0.0 | 0.0 |
| a, one descent | ii minimum wage, owns a home | lien | 60 | 4.2 | 2.5 | 1.9 | 1.2 | 50.0 | 0.0 | 0.0 |
| a, one descent | ii minimum wage, owns a home | lien | 100 | 15.6 | 5.5 | 4.2 | 1.5 | 50.0 | 0.0 | 0.0 |
| a, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 50.0 | 2.5 | 0.0 |
| a, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 4.3 | 3.8 | 2.0 | 1.8 | 50.0 | 2.5 | 0.0 |
| a, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 17.4 | 9.6 | 4.5 | 2.5 | 50.0 | 2.5 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | sale (central) | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 49.2 | 5.0 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | sale (central) | 60 | 6.7 | 5.9 | 2.0 | 1.7 | 49.2 | 5.0 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | sale (central) | 100 | 26.3 | 11.2 | 4.5 | 1.9 | 49.2 | 5.0 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | lien | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 50.0 | 0.8 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | lien | 60 | 6.8 | 4.1 | 1.9 | 1.2 | 50.0 | 0.8 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | lien | 100 | 25.3 | 8.9 | 4.2 | 1.5 | 50.0 | 0.8 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 50.0 | 5.4 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 6.9 | 6.1 | 2.0 | 1.8 | 50.0 | 5.4 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 28.1 | 15.6 | 4.5 | 2.5 | 50.0 | 5.4 | 0.0 |
| a, one descent | iv median earner | sale (central) | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 47.5 | 0.0 | 0.0 |
| a, one descent | iv median earner | sale (central) | 60 | 1.4 | 1.3 | 2.2 | 1.9 | 47.5 | 0.0 | 0.0 |
| a, one descent | iv median earner | sale (central) | 100 | 6.3 | 2.7 | 5.4 | 2.3 | 47.5 | 0.0 | 0.0 |
| a, one descent | iv median earner | lien | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 47.5 | 0.0 | 0.0 |
| a, one descent | iv median earner | lien | 60 | 1.4 | 0.9 | 2.2 | 1.3 | 47.5 | 0.0 | 0.0 |
| a, one descent | iv median earner | lien | 100 | 6.2 | 2.1 | 5.2 | 1.8 | 47.5 | 0.0 | 0.0 |
| a, one descent | iv median earner | income (cap 10% of income) | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 47.5 | 0.0 | 0.0 |
| a, one descent | iv median earner | income (cap 10% of income) | 60 | 1.5 | 1.3 | 2.2 | 2.0 | 47.5 | 0.0 | 0.0 |
| a, one descent | iv median earner | income (cap 10% of income) | 100 | 6.9 | 4.4 | 5.6 | 3.6 | 47.5 | 0.0 | 0.0 |
| a, one descent | v high earner | sale (central) | 30 | 0.3 | 0.2 | 0.3 | 0.3 | 51.7 | 0.0 | 0.0 |
| a, one descent | v high earner | sale (central) | 60 | 3.2 | 2.7 | 2.9 | 2.4 | 51.7 | 0.0 | 0.0 |
| a, one descent | v high earner | sale (central) | 100 | 10.4 | 0.0 | 6.2 | 0.0 | 51.7 | 0.0 | 0.0 |
| a, one descent | v high earner | lien | 30 | 0.3 | 0.2 | 0.3 | 0.2 | 55.0 | 0.0 | 0.0 |
| a, one descent | v high earner | lien | 60 | 3.2 | 1.9 | 2.8 | 1.6 | 55.0 | 0.0 | 0.0 |
| a, one descent | v high earner | lien | 100 | 10.6 | 0.2 | 6.1 | 0.1 | 55.0 | 0.0 | 0.0 |
| a, one descent | v high earner | income (cap 10% of income) | 30 | 0.3 | 0.2 | 0.3 | 0.3 | 54.2 | 0.0 | 0.0 |
| a, one descent | v high earner | income (cap 10% of income) | 60 | 3.4 | 2.8 | 2.9 | 2.5 | 54.2 | 0.0 | 0.0 |
| a, one descent | v high earner | income (cap 10% of income) | 100 | 11.2 | 0.9 | 6.5 | 0.5 | 54.2 | 0.0 | 0.0 |
| b, fixed | i minimum wage, no wealth | sale (central) | 30 | 0.0 | 0.0 | n/a | n/a | 39.2 | 0.0 | n/a |
| b, fixed | i minimum wage, no wealth | sale (central) | 60 | 3.5 | 3.0 | n/a | n/a | 39.2 | 0.0 | n/a |
| b, fixed | i minimum wage, no wealth | sale (central) | 100 | 27.8 | 0.2 | n/a | n/a | 39.2 | 0.0 | n/a |
| b, fixed | i minimum wage, no wealth | lien | 30 | 0.0 | 0.0 | n/a | n/a | 44.2 | 0.0 | n/a |
| b, fixed | i minimum wage, no wealth | lien | 60 | 3.5 | 2.1 | n/a | n/a | 44.2 | 0.0 | n/a |
| b, fixed | i minimum wage, no wealth | lien | 100 | 27.3 | 0.4 | n/a | n/a | 44.2 | 0.0 | n/a |
| b, fixed | i minimum wage, no wealth | income (cap 10% of income) | 30 | 0.0 | 0.0 | n/a | n/a | 39.2 | 0.0 | n/a |
| b, fixed | i minimum wage, no wealth | income (cap 10% of income) | 60 | 3.5 | 3.0 | n/a | n/a | 39.2 | 0.0 | n/a |
| b, fixed | i minimum wage, no wealth | income (cap 10% of income) | 100 | 27.8 | 0.2 | n/a | n/a | 39.2 | 0.0 | n/a |
| b, fixed | ii minimum wage, owns a home | sale (central) | 30 | 10.9 | 9.3 | 4.2 | 3.6 | 80.0 | 10.0 | 0.0 |
| b, fixed | ii minimum wage, owns a home | sale (central) | 60 | 46.0 | 35.1 | 8.4 | 6.4 | 80.0 | 10.0 | 0.0 |
| b, fixed | ii minimum wage, owns a home | sale (central) | 100 | 188.7 | 5.9 | 16.6 | 0.5 | 80.0 | 10.0 | 0.0 |
| b, fixed | ii minimum wage, owns a home | lien | 30 | 11.2 | 6.4 | 4.2 | 2.4 | 82.1 | 4.2 | 0.0 |
| b, fixed | ii minimum wage, owns a home | lien | 60 | 49.5 | 24.3 | 8.5 | 4.2 | 82.1 | 4.2 | 0.0 |
| b, fixed | ii minimum wage, owns a home | lien | 100 | 202.9 | 9.5 | 16.1 | 0.8 | 82.1 | 4.2 | 0.0 |
| b, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 11.7 | 10.1 | 4.3 | 3.7 | 81.7 | 15.8 | 0.0 |
| b, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 53.6 | 42.6 | 9.1 | 7.2 | 81.7 | 15.8 | 0.0 |
| b, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 208.5 | 24.4 | 17.4 | 2.0 | 81.7 | 15.8 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | sale (central) | 30 | 17.6 | 15.0 | 4.2 | 3.6 | 80.0 | 18.3 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | sale (central) | 60 | 74.5 | 56.8 | 8.4 | 6.4 | 80.0 | 18.3 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | sale (central) | 100 | 305.6 | 9.5 | 16.6 | 0.5 | 80.0 | 18.3 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | lien | 30 | 18.1 | 10.4 | 4.2 | 2.4 | 82.1 | 11.7 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | lien | 60 | 80.1 | 39.4 | 8.5 | 4.2 | 82.1 | 11.7 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | lien | 100 | 328.6 | 15.4 | 16.1 | 0.8 | 82.1 | 11.7 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 18.9 | 16.3 | 4.3 | 3.7 | 81.7 | 24.2 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 86.9 | 69.0 | 9.1 | 7.2 | 81.7 | 24.2 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 337.7 | 39.5 | 17.4 | 2.0 | 81.7 | 24.2 | 0.0 |
| b, fixed | iv median earner | sale (central) | 30 | 3.8 | 3.2 | 4.7 | 4.0 | 75.8 | 1.7 | 0.0 |
| b, fixed | iv median earner | sale (central) | 60 | 17.2 | 13.5 | 9.8 | 7.7 | 75.8 | 1.7 | 0.0 |
| b, fixed | iv median earner | sale (central) | 100 | 76.9 | 6.7 | 20.7 | 1.8 | 75.8 | 1.7 | 0.0 |
| b, fixed | iv median earner | lien | 30 | 3.8 | 2.2 | 4.7 | 2.7 | 79.2 | 0.0 | 0.0 |
| b, fixed | iv median earner | lien | 60 | 18.0 | 9.3 | 9.7 | 5.0 | 79.2 | 0.0 | 0.0 |
| b, fixed | iv median earner | lien | 100 | 84.1 | 5.7 | 20.7 | 1.4 | 79.2 | 0.0 | 0.0 |
| b, fixed | iv median earner | income (cap 10% of income) | 30 | 4.0 | 3.4 | 4.8 | 4.1 | 78.8 | 4.2 | 0.0 |
| b, fixed | iv median earner | income (cap 10% of income) | 60 | 19.3 | 16.3 | 10.3 | 8.7 | 78.8 | 4.2 | 0.0 |
| b, fixed | iv median earner | income (cap 10% of income) | 100 | 86.1 | 13.6 | 21.9 | 3.5 | 78.8 | 4.2 | 0.0 |
| b, fixed | v high earner | sale (central) | 30 | 6.2 | 5.1 | 5.2 | 4.2 | 72.9 | 0.0 | 0.0 |
| b, fixed | v high earner | sale (central) | 60 | 18.9 | 9.9 | 9.2 | 4.9 | 72.9 | 0.0 | 0.0 |
| b, fixed | v high earner | sale (central) | 100 | 63.4 | 0.0 | 15.1 | 0.0 | 72.9 | 0.0 | 0.0 |
| b, fixed | v high earner | lien | 30 | 6.5 | 3.5 | 5.1 | 2.8 | 78.3 | 0.0 | 0.0 |
| b, fixed | v high earner | lien | 60 | 20.9 | 7.3 | 9.2 | 3.2 | 78.3 | 0.0 | 0.0 |
| b, fixed | v high earner | lien | 100 | 69.9 | 0.0 | 15.3 | 0.0 | 78.3 | 0.0 | 0.0 |
| b, fixed | v high earner | income (cap 10% of income) | 30 | 6.8 | 5.7 | 5.4 | 4.5 | 77.5 | 0.0 | 0.0 |
| b, fixed | v high earner | income (cap 10% of income) | 60 | 21.2 | 13.5 | 9.7 | 6.2 | 77.5 | 0.0 | 0.0 |
| b, fixed | v high earner | income (cap 10% of income) | 100 | 68.4 | 0.5 | 16.0 | 0.1 | 77.5 | 0.0 | 0.0 |
| b, one descent | i minimum wage, no wealth | sale (central) | 30 | 0.0 | 0.0 | n/a | n/a | 39.2 | 0.0 | n/a |
| b, one descent | i minimum wage, no wealth | sale (central) | 60 | 3.5 | 3.0 | n/a | n/a | 39.2 | 0.0 | n/a |
| b, one descent | i minimum wage, no wealth | sale (central) | 100 | 27.8 | 0.2 | n/a | n/a | 39.2 | 0.0 | n/a |
| b, one descent | i minimum wage, no wealth | lien | 30 | 0.0 | 0.0 | n/a | n/a | 42.9 | 0.0 | n/a |
| b, one descent | i minimum wage, no wealth | lien | 60 | 3.5 | 2.1 | n/a | n/a | 42.9 | 0.0 | n/a |
| b, one descent | i minimum wage, no wealth | lien | 100 | 27.4 | 0.4 | n/a | n/a | 42.9 | 0.0 | n/a |
| b, one descent | i minimum wage, no wealth | income (cap 10% of income) | 30 | 0.0 | 0.0 | n/a | n/a | 39.2 | 0.0 | n/a |
| b, one descent | i minimum wage, no wealth | income (cap 10% of income) | 60 | 3.5 | 3.0 | n/a | n/a | 39.2 | 0.0 | n/a |
| b, one descent | i minimum wage, no wealth | income (cap 10% of income) | 100 | 27.8 | 0.2 | n/a | n/a | 39.2 | 0.0 | n/a |
| b, one descent | ii minimum wage, owns a home | sale (central) | 30 | 4.8 | 4.2 | 1.6 | 1.4 | 61.3 | 15.0 | 0.0 |
| b, one descent | ii minimum wage, owns a home | sale (central) | 60 | 56.5 | 46.3 | 9.1 | 7.5 | 61.3 | 15.0 | 0.0 |
| b, one descent | ii minimum wage, owns a home | sale (central) | 100 | 201.7 | 22.7 | 17.1 | 1.9 | 61.3 | 15.0 | 0.0 |
| b, one descent | ii minimum wage, owns a home | lien | 30 | 4.8 | 3.0 | 1.6 | 1.0 | 63.3 | 8.3 | 0.0 |
| b, one descent | ii minimum wage, owns a home | lien | 60 | 59.0 | 31.2 | 9.0 | 4.7 | 63.3 | 8.3 | 0.0 |
| b, one descent | ii minimum wage, owns a home | lien | 100 | 222.2 | 21.7 | 16.8 | 1.6 | 63.3 | 8.3 | 0.0 |
| b, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 4.8 | 4.3 | 1.6 | 1.4 | 62.5 | 19.2 | 0.0 |
| b, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 61.1 | 51.8 | 9.4 | 8.0 | 62.5 | 19.2 | 0.0 |
| b, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 223.6 | 42.5 | 18.0 | 3.4 | 62.5 | 19.2 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | sale (central) | 30 | 7.8 | 6.9 | 1.6 | 1.4 | 61.3 | 23.8 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | sale (central) | 60 | 91.5 | 75.0 | 9.1 | 7.5 | 61.3 | 23.8 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | sale (central) | 100 | 326.7 | 36.8 | 17.1 | 1.9 | 61.3 | 23.8 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | lien | 30 | 7.8 | 4.8 | 1.6 | 1.0 | 63.3 | 16.7 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | lien | 60 | 95.5 | 50.5 | 9.0 | 4.7 | 63.3 | 16.7 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | lien | 100 | 359.8 | 35.2 | 16.8 | 1.6 | 63.3 | 16.7 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 7.8 | 6.9 | 1.6 | 1.4 | 62.5 | 28.3 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 99.0 | 83.9 | 9.4 | 8.0 | 62.5 | 28.3 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 362.2 | 68.9 | 18.0 | 3.4 | 62.5 | 28.3 | 0.0 |
| b, one descent | iv median earner | sale (central) | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 59.2 | 3.3 | 0.0 |
| b, one descent | iv median earner | sale (central) | 60 | 19.9 | 17.0 | 10.3 | 8.8 | 59.2 | 3.3 | 0.0 |
| b, one descent | iv median earner | sale (central) | 100 | 82.0 | 10.8 | 21.2 | 2.8 | 59.2 | 3.3 | 0.0 |
| b, one descent | iv median earner | lien | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 61.3 | 0.0 | 0.0 |
| b, one descent | iv median earner | lien | 60 | 20.5 | 11.7 | 10.2 | 5.8 | 61.3 | 0.0 | 0.0 |
| b, one descent | iv median earner | lien | 100 | 90.3 | 11.1 | 21.1 | 2.6 | 61.3 | 0.0 | 0.0 |
| b, one descent | iv median earner | income (cap 10% of income) | 30 | 0.0 | 0.0 | 0.0 | 0.0 | 60.4 | 5.8 | 0.0 |
| b, one descent | iv median earner | income (cap 10% of income) | 60 | 21.4 | 18.3 | 10.6 | 9.1 | 60.4 | 5.8 | 0.0 |
| b, one descent | iv median earner | income (cap 10% of income) | 100 | 91.3 | 20.4 | 22.5 | 5.0 | 60.4 | 5.8 | 0.0 |
| b, one descent | v high earner | sale (central) | 30 | 4.1 | 3.6 | 2.7 | 2.4 | 61.7 | 0.0 | 0.0 |
| b, one descent | v high earner | sale (central) | 60 | 25.5 | 17.3 | 10.3 | 7.0 | 61.7 | 0.0 | 0.0 |
| b, one descent | v high earner | sale (central) | 100 | 70.2 | 0.0 | 16.1 | 0.0 | 61.7 | 0.0 | 0.0 |
| b, one descent | v high earner | lien | 30 | 4.2 | 2.5 | 2.7 | 1.7 | 65.8 | 0.0 | 0.0 |
| b, one descent | v high earner | lien | 60 | 27.6 | 12.2 | 10.1 | 4.4 | 65.8 | 0.0 | 0.0 |
| b, one descent | v high earner | lien | 100 | 74.8 | 0.2 | 15.4 | 0.0 | 65.8 | 0.0 | 0.0 |
| b, one descent | v high earner | income (cap 10% of income) | 30 | 4.2 | 3.7 | 2.8 | 2.4 | 64.2 | 0.8 | 0.0 |
| b, one descent | v high earner | income (cap 10% of income) | 60 | 27.2 | 20.1 | 10.6 | 7.8 | 64.2 | 0.8 | 0.0 |
| b, one descent | v high earner | income (cap 10% of income) | 100 | 73.1 | 1.2 | 16.5 | 0.3 | 64.2 | 0.8 | 0.0 |

## 3. The deferral: the lien against the asset (limited recourse)

The deferred balance as a percent of the household's wealth at the start of the year (median and P90 over paths): the Route B lien LB (`lien` mode), the Route D liability A_D (every mode), and the pension-secured lien PL (the pensioner's limit; every mode); the share of years in which the LB grows.

| case | household | mode | year | LB / wealth % (median, P90) | A_D / wealth % (median, P90) | PL / wealth % (median, P90) | years LB grows % |
|---|---|---|---:|---|---|---|---:|
| a, fixed | i minimum wage, no wealth | sale (central) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| a, fixed | i minimum wage, no wealth | sale (central) | 60 | 0.0, 0.0 | 0.0, 0.3 | 0.0, 0.0 | 0.0 |
| a, fixed | i minimum wage, no wealth | sale (central) | 100 | 0.0, 0.0 | 0.5, 1.9 | 0.0, 0.0 | 0.0 |
| a, fixed | i minimum wage, no wealth | lien | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 25.2 |
| a, fixed | i minimum wage, no wealth | lien | 60 | 0.0, 0.5 | 0.0, 0.3 | 0.0, 0.0 | 25.2 |
| a, fixed | i minimum wage, no wealth | lien | 100 | 0.8, 2.5 | 0.5, 1.7 | 0.0, 0.0 | 25.2 |
| a, fixed | i minimum wage, no wealth | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| a, fixed | i minimum wage, no wealth | income (cap 10% of income) | 60 | 0.0, 0.0 | 0.0, 0.3 | 0.0, 0.0 | 0.0 |
| a, fixed | i minimum wage, no wealth | income (cap 10% of income) | 100 | 0.0, 0.0 | 0.5, 1.9 | 0.0, 0.0 | 0.0 |
| a, fixed | ii minimum wage, owns a home | sale (central) | 30 | 0.0, 0.0 | 0.7, 1.0 | 0.0, 0.0 | 0.0 |
| a, fixed | ii minimum wage, owns a home | sale (central) | 60 | 0.0, 0.0 | 1.0, 2.0 | 0.0, 0.0 | 0.0 |
| a, fixed | ii minimum wage, owns a home | sale (central) | 100 | 0.0, 0.0 | 1.5, 10.0 | 0.0, 1.3 | 0.0 |
| a, fixed | ii minimum wage, owns a home | lien | 30 | 1.2, 1.6 | 0.7, 1.0 | 0.0, 0.0 | 65.5 |
| a, fixed | ii minimum wage, owns a home | lien | 60 | 1.6, 2.9 | 1.0, 1.9 | 0.0, 0.0 | 65.5 |
| a, fixed | ii minimum wage, owns a home | lien | 100 | 2.1, 5.4 | 1.5, 5.5 | 0.0, 0.6 | 65.5 |
| a, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.7, 1.0 | 0.0, 0.0 | 0.0 |
| a, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 0.0, 0.0 | 0.9, 1.8 | 0.0, 0.0 | 0.0 |
| a, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 0.0, 0.0 | 1.3, 6.7 | 0.0, 0.8 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | sale (central) | 30 | 0.0, 0.0 | 0.7, 1.0 | 0.0, 0.0 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | sale (central) | 60 | 0.0, 0.0 | 1.0, 2.0 | 0.0, 0.0 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | sale (central) | 100 | 0.0, 0.0 | 1.5, 10.0 | 0.0, 1.3 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | lien | 30 | 1.2, 1.6 | 0.7, 1.0 | 0.0, 0.0 | 65.5 |
| a, fixed | iii asset-rich income-poor pensioner | lien | 60 | 1.6, 2.9 | 1.0, 1.9 | 0.0, 0.0 | 65.5 |
| a, fixed | iii asset-rich income-poor pensioner | lien | 100 | 2.1, 5.4 | 1.5, 5.5 | 0.0, 0.6 | 65.5 |
| a, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.7, 1.0 | 0.0, 0.0 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 0.0, 0.0 | 0.9, 1.8 | 0.0, 0.0 | 0.0 |
| a, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 0.0, 0.0 | 1.3, 6.7 | 0.0, 0.8 | 0.0 |
| a, fixed | iv median earner | sale (central) | 30 | 0.0, 0.0 | 0.4, 0.7 | 0.0, 0.0 | 0.0 |
| a, fixed | iv median earner | sale (central) | 60 | 0.0, 0.0 | 0.7, 1.6 | 0.0, 0.0 | 0.0 |
| a, fixed | iv median earner | sale (central) | 100 | 0.0, 0.0 | 1.2, 8.4 | 0.0, 1.0 | 0.0 |
| a, fixed | iv median earner | lien | 30 | 0.7, 1.1 | 0.4, 0.7 | 0.0, 0.0 | 58.8 |
| a, fixed | iv median earner | lien | 60 | 1.2, 2.4 | 0.7, 1.5 | 0.0, 0.0 | 58.8 |
| a, fixed | iv median earner | lien | 100 | 1.8, 4.7 | 1.2, 4.8 | 0.0, 0.5 | 58.8 |
| a, fixed | iv median earner | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.4, 0.7 | 0.0, 0.0 | 0.0 |
| a, fixed | iv median earner | income (cap 10% of income) | 60 | 0.0, 0.0 | 0.7, 1.5 | 0.0, 0.0 | 0.0 |
| a, fixed | iv median earner | income (cap 10% of income) | 100 | 0.0, 0.0 | 1.1, 5.5 | 0.0, 0.6 | 0.0 |
| a, fixed | v high earner | sale (central) | 30 | 0.0, 0.0 | 1.8, 2.7 | 0.0, 0.0 | 0.0 |
| a, fixed | v high earner | sale (central) | 60 | 0.0, 0.0 | 2.3, 5.4 | 0.0, 0.0 | 0.0 |
| a, fixed | v high earner | sale (central) | 100 | 0.0, 0.0 | 4.0, 23.5 | 0.7, 2.8 | 0.0 |
| a, fixed | v high earner | lien | 30 | 2.8, 3.8 | 1.7, 2.5 | 0.0, 0.0 | 62.2 |
| a, fixed | v high earner | lien | 60 | 3.2, 5.9 | 2.2, 4.5 | 0.0, 0.0 | 62.2 |
| a, fixed | v high earner | lien | 100 | 3.1, 7.3 | 3.4, 22.3 | 0.1, 2.7 | 62.2 |
| a, fixed | v high earner | income (cap 10% of income) | 30 | 0.0, 0.0 | 1.7, 2.5 | 0.0, 0.0 | 0.0 |
| a, fixed | v high earner | income (cap 10% of income) | 60 | 0.0, 0.0 | 2.1, 4.4 | 0.0, 0.0 | 0.0 |
| a, fixed | v high earner | income (cap 10% of income) | 100 | 0.0, 0.0 | 3.4, 23.2 | 0.0, 3.3 | 0.0 |
| a, one descent | i minimum wage, no wealth | sale (central) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| a, one descent | i minimum wage, no wealth | sale (central) | 60 | 0.0, 0.0 | 0.0, 0.3 | 0.0, 0.0 | 0.0 |
| a, one descent | i minimum wage, no wealth | sale (central) | 100 | 0.0, 0.0 | 0.5, 1.9 | 0.0, 0.0 | 0.0 |
| a, one descent | i minimum wage, no wealth | lien | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 25.2 |
| a, one descent | i minimum wage, no wealth | lien | 60 | 0.0, 0.5 | 0.0, 0.3 | 0.0, 0.0 | 25.2 |
| a, one descent | i minimum wage, no wealth | lien | 100 | 0.8, 2.5 | 0.5, 1.7 | 0.0, 0.0 | 25.2 |
| a, one descent | i minimum wage, no wealth | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| a, one descent | i minimum wage, no wealth | income (cap 10% of income) | 60 | 0.0, 0.0 | 0.0, 0.3 | 0.0, 0.0 | 0.0 |
| a, one descent | i minimum wage, no wealth | income (cap 10% of income) | 100 | 0.0, 0.0 | 0.5, 1.9 | 0.0, 0.0 | 0.0 |
| a, one descent | ii minimum wage, owns a home | sale (central) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| a, one descent | ii minimum wage, owns a home | sale (central) | 60 | 0.0, 0.0 | 0.9, 1.9 | 0.0, 0.0 | 0.0 |
| a, one descent | ii minimum wage, owns a home | sale (central) | 100 | 0.0, 0.0 | 1.5, 9.2 | 0.0, 1.0 | 0.0 |
| a, one descent | ii minimum wage, owns a home | lien | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 47.1 |
| a, one descent | ii minimum wage, owns a home | lien | 60 | 1.5, 2.9 | 0.9, 1.8 | 0.0, 0.0 | 47.1 |
| a, one descent | ii minimum wage, owns a home | lien | 100 | 2.2, 5.9 | 1.5, 4.7 | 0.0, 0.3 | 47.1 |
| a, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| a, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 0.0, 0.0 | 0.9, 1.8 | 0.0, 0.0 | 0.0 |
| a, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 0.0, 0.0 | 1.4, 6.1 | 0.0, 0.5 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | sale (central) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | sale (central) | 60 | 0.0, 0.0 | 0.9, 1.9 | 0.0, 0.0 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | sale (central) | 100 | 0.0, 0.0 | 1.5, 9.2 | 0.0, 1.0 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | lien | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 47.1 |
| a, one descent | iii asset-rich income-poor pensioner | lien | 60 | 1.5, 2.9 | 0.9, 1.8 | 0.0, 0.0 | 47.1 |
| a, one descent | iii asset-rich income-poor pensioner | lien | 100 | 2.2, 5.9 | 1.5, 4.7 | 0.0, 0.3 | 47.1 |
| a, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 0.0, 0.0 | 0.9, 1.8 | 0.0, 0.0 | 0.0 |
| a, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 0.0, 0.0 | 1.4, 6.1 | 0.0, 0.5 | 0.0 |
| a, one descent | iv median earner | sale (central) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| a, one descent | iv median earner | sale (central) | 60 | 0.0, 0.0 | 0.7, 1.5 | 0.0, 0.0 | 0.0 |
| a, one descent | iv median earner | sale (central) | 100 | 0.0, 0.0 | 1.2, 7.9 | 0.0, 0.6 | 0.0 |
| a, one descent | iv median earner | lien | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 44.5 |
| a, one descent | iv median earner | lien | 60 | 1.1, 2.3 | 0.7, 1.5 | 0.0, 0.0 | 44.5 |
| a, one descent | iv median earner | lien | 100 | 1.9, 5.0 | 1.2, 4.4 | 0.0, 0.4 | 44.5 |
| a, one descent | iv median earner | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| a, one descent | iv median earner | income (cap 10% of income) | 60 | 0.0, 0.0 | 0.7, 1.4 | 0.0, 0.0 | 0.0 |
| a, one descent | iv median earner | income (cap 10% of income) | 100 | 0.0, 0.0 | 1.1, 5.0 | 0.0, 0.4 | 0.0 |
| a, one descent | v high earner | sale (central) | 30 | 0.0, 0.0 | 0.2, 0.5 | 0.0, 0.0 | 0.0 |
| a, one descent | v high earner | sale (central) | 60 | 0.0, 0.0 | 2.3, 5.1 | 0.0, 0.0 | 0.0 |
| a, one descent | v high earner | sale (central) | 100 | 0.0, 0.0 | 4.0, 23.3 | 0.0, 3.0 | 0.0 |
| a, one descent | v high earner | lien | 30 | 0.3, 0.7 | 0.2, 0.5 | 0.0, 0.0 | 51.3 |
| a, one descent | v high earner | lien | 60 | 3.4, 6.3 | 2.3, 4.4 | 0.0, 0.0 | 51.3 |
| a, one descent | v high earner | lien | 100 | 3.6, 9.3 | 3.1, 15.9 | 0.0, 3.0 | 51.3 |
| a, one descent | v high earner | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.2, 0.4 | 0.0, 0.0 | 0.0 |
| a, one descent | v high earner | income (cap 10% of income) | 60 | 0.0, 0.0 | 2.2, 4.5 | 0.0, 0.0 | 0.0 |
| a, one descent | v high earner | income (cap 10% of income) | 100 | 0.0, 0.0 | 3.2, 22.2 | 0.0, 3.8 | 0.0 |
| b, fixed | i minimum wage, no wealth | sale (central) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| b, fixed | i minimum wage, no wealth | sale (central) | 60 | 0.0, 0.0 | 0.5, 1.3 | 0.0, 0.0 | 0.0 |
| b, fixed | i minimum wage, no wealth | sale (central) | 100 | 0.0, 0.0 | 3.1, 14.9 | 0.3, 1.5 | 0.0 |
| b, fixed | i minimum wage, no wealth | lien | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 40.8 |
| b, fixed | i minimum wage, no wealth | lien | 60 | 0.8, 1.7 | 0.5, 1.2 | 0.0, 0.0 | 40.8 |
| b, fixed | i minimum wage, no wealth | lien | 100 | 2.3, 5.4 | 2.0, 11.5 | 0.1, 1.5 | 40.8 |
| b, fixed | i minimum wage, no wealth | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| b, fixed | i minimum wage, no wealth | income (cap 10% of income) | 60 | 0.0, 0.0 | 0.5, 1.3 | 0.0, 0.0 | 0.0 |
| b, fixed | i minimum wage, no wealth | income (cap 10% of income) | 100 | 0.0, 0.0 | 3.1, 14.9 | 0.3, 1.5 | 0.0 |
| b, fixed | ii minimum wage, owns a home | sale (central) | 30 | 0.0, 0.0 | 1.4, 1.9 | 0.0, 0.0 | 0.0 |
| b, fixed | ii minimum wage, owns a home | sale (central) | 60 | 0.0, 0.0 | 3.3, 5.7 | 0.0, 0.0 | 0.0 |
| b, fixed | ii minimum wage, owns a home | sale (central) | 100 | 0.0, 0.0 | 8.3, 26.3 | 0.2, 3.2 | 0.0 |
| b, fixed | ii minimum wage, owns a home | lien | 30 | 2.3, 2.9 | 1.4, 1.8 | 0.0, 0.0 | 74.4 |
| b, fixed | ii minimum wage, owns a home | lien | 60 | 4.7, 6.3 | 3.0, 5.0 | 0.0, 0.0 | 74.4 |
| b, fixed | ii minimum wage, owns a home | lien | 100 | 7.6, 11.5 | 6.2, 19.4 | 0.0, 3.0 | 74.4 |
| b, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 0.0, 0.0 | 1.4, 1.8 | 0.0, 0.0 | 0.0 |
| b, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 0.0, 0.0 | 3.0, 4.7 | 0.0, 0.0 | 0.0 |
| b, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 0.0, 0.0 | 6.9, 24.5 | 0.0, 4.0 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | sale (central) | 30 | 0.0, 0.0 | 1.4, 1.9 | 0.0, 0.0 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | sale (central) | 60 | 0.0, 0.0 | 3.3, 5.7 | 0.0, 0.0 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | sale (central) | 100 | 0.0, 0.0 | 8.3, 26.3 | 0.2, 3.2 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | lien | 30 | 2.3, 2.9 | 1.4, 1.8 | 0.0, 0.0 | 74.4 |
| b, fixed | iii asset-rich income-poor pensioner | lien | 60 | 4.7, 6.3 | 3.0, 5.0 | 0.0, 0.0 | 74.4 |
| b, fixed | iii asset-rich income-poor pensioner | lien | 100 | 7.6, 11.5 | 6.2, 19.4 | 0.0, 3.0 | 74.4 |
| b, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 0.0, 0.0 | 1.4, 1.8 | 0.0, 0.0 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 0.0, 0.0 | 3.0, 4.7 | 0.0, 0.0 | 0.0 |
| b, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 0.0, 0.0 | 6.9, 24.5 | 0.0, 4.0 | 0.0 |
| b, fixed | iv median earner | sale (central) | 30 | 0.0, 0.0 | 1.1, 1.5 | 0.0, 0.0 | 0.0 |
| b, fixed | iv median earner | sale (central) | 60 | 0.0, 0.0 | 2.6, 4.6 | 0.0, 0.0 | 0.0 |
| b, fixed | iv median earner | sale (central) | 100 | 0.0, 0.0 | 6.6, 24.0 | 0.0, 3.0 | 0.0 |
| b, fixed | iv median earner | lien | 30 | 1.7, 2.3 | 1.1, 1.5 | 0.0, 0.0 | 73.1 |
| b, fixed | iv median earner | lien | 60 | 3.8, 5.2 | 2.4, 4.0 | 0.0, 0.0 | 73.1 |
| b, fixed | iv median earner | lien | 100 | 6.7, 10.2 | 5.1, 17.6 | 0.0, 2.6 | 73.1 |
| b, fixed | iv median earner | income (cap 10% of income) | 30 | 0.0, 0.0 | 1.1, 1.4 | 0.0, 0.0 | 0.0 |
| b, fixed | iv median earner | income (cap 10% of income) | 60 | 0.0, 0.0 | 2.4, 3.8 | 0.0, 0.0 | 0.0 |
| b, fixed | iv median earner | income (cap 10% of income) | 100 | 0.0, 0.0 | 5.5, 22.6 | 0.0, 3.4 | 0.0 |
| b, fixed | v high earner | sale (central) | 30 | 0.0, 0.0 | 3.2, 4.4 | 0.0, 0.0 | 0.0 |
| b, fixed | v high earner | sale (central) | 60 | 0.0, 0.0 | 6.5, 13.6 | 0.0, 1.4 | 0.0 |
| b, fixed | v high earner | sale (central) | 100 | 0.0, 0.0 | 14.6, 35.3 | 2.0, 4.0 | 0.0 |
| b, fixed | v high earner | lien | 30 | 4.6, 5.8 | 3.0, 4.0 | 0.0, 0.0 | 69.7 |
| b, fixed | v high earner | lien | 60 | 7.6, 11.6 | 5.4, 9.0 | 0.0, 0.6 | 69.7 |
| b, fixed | v high earner | lien | 100 | 8.1, 12.5 | 11.1, 34.0 | 1.3, 3.4 | 69.7 |
| b, fixed | v high earner | income (cap 10% of income) | 30 | 0.0, 0.0 | 3.0, 4.1 | 0.0, 0.0 | 0.0 |
| b, fixed | v high earner | income (cap 10% of income) | 60 | 0.0, 0.0 | 5.8, 11.1 | 0.0, 1.1 | 0.0 |
| b, fixed | v high earner | income (cap 10% of income) | 100 | 0.0, 0.0 | 12.6, 34.9 | 2.2, 4.7 | 0.0 |
| b, one descent | i minimum wage, no wealth | sale (central) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| b, one descent | i minimum wage, no wealth | sale (central) | 60 | 0.0, 0.0 | 0.5, 1.2 | 0.0, 0.0 | 0.0 |
| b, one descent | i minimum wage, no wealth | sale (central) | 100 | 0.0, 0.0 | 3.0, 14.9 | 0.3, 1.5 | 0.0 |
| b, one descent | i minimum wage, no wealth | lien | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 40.3 |
| b, one descent | i minimum wage, no wealth | lien | 60 | 0.8, 1.7 | 0.5, 1.1 | 0.0, 0.0 | 40.3 |
| b, one descent | i minimum wage, no wealth | lien | 100 | 2.4, 5.3 | 2.0, 10.9 | 0.1, 1.5 | 40.3 |
| b, one descent | i minimum wage, no wealth | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.0, 0.0 | 0.0, 0.0 | 0.0 |
| b, one descent | i minimum wage, no wealth | income (cap 10% of income) | 60 | 0.0, 0.0 | 0.5, 1.2 | 0.0, 0.0 | 0.0 |
| b, one descent | i minimum wage, no wealth | income (cap 10% of income) | 100 | 0.0, 0.0 | 3.0, 14.9 | 0.3, 1.5 | 0.0 |
| b, one descent | ii minimum wage, owns a home | sale (central) | 30 | 0.0, 0.0 | 0.1, 0.3 | 0.0, 0.0 | 0.0 |
| b, one descent | ii minimum wage, owns a home | sale (central) | 60 | 0.0, 0.0 | 3.3, 5.3 | 0.0, 0.0 | 0.0 |
| b, one descent | ii minimum wage, owns a home | sale (central) | 100 | 0.0, 0.0 | 7.8, 25.4 | 0.0, 3.4 | 0.0 |
| b, one descent | ii minimum wage, owns a home | lien | 30 | 0.2, 0.4 | 0.1, 0.3 | 0.0, 0.0 | 57.1 |
| b, one descent | ii minimum wage, owns a home | lien | 60 | 4.8, 6.5 | 3.0, 4.6 | 0.0, 0.0 | 57.1 |
| b, one descent | ii minimum wage, owns a home | lien | 100 | 8.3, 11.6 | 6.3, 18.0 | 0.0, 2.6 | 57.1 |
| b, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.1, 0.3 | 0.0, 0.0 | 0.0 |
| b, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 0.0, 0.0 | 3.1, 4.8 | 0.0, 0.0 | 0.0 |
| b, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 0.0, 0.0 | 6.9, 24.2 | 0.0, 3.7 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | sale (central) | 30 | 0.0, 0.0 | 0.1, 0.3 | 0.0, 0.0 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | sale (central) | 60 | 0.0, 0.0 | 3.3, 5.3 | 0.0, 0.0 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | sale (central) | 100 | 0.0, 0.0 | 7.8, 25.4 | 0.0, 3.4 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | lien | 30 | 0.2, 0.4 | 0.1, 0.3 | 0.0, 0.0 | 57.1 |
| b, one descent | iii asset-rich income-poor pensioner | lien | 60 | 4.8, 6.5 | 3.0, 4.6 | 0.0, 0.0 | 57.1 |
| b, one descent | iii asset-rich income-poor pensioner | lien | 100 | 8.3, 11.6 | 6.3, 18.0 | 0.0, 2.6 | 57.1 |
| b, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.1, 0.3 | 0.0, 0.0 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 0.0, 0.0 | 3.1, 4.8 | 0.0, 0.0 | 0.0 |
| b, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 0.0, 0.0 | 6.9, 24.2 | 0.0, 3.7 | 0.0 |
| b, one descent | iv median earner | sale (central) | 30 | 0.0, 0.0 | 0.0, 0.1 | 0.0, 0.0 | 0.0 |
| b, one descent | iv median earner | sale (central) | 60 | 0.0, 0.0 | 2.6, 4.3 | 0.0, 0.0 | 0.0 |
| b, one descent | iv median earner | sale (central) | 100 | 0.0, 0.0 | 6.3, 23.2 | 0.0, 2.9 | 0.0 |
| b, one descent | iv median earner | lien | 30 | 0.0, 0.2 | 0.0, 0.1 | 0.0, 0.0 | 56.3 |
| b, one descent | iv median earner | lien | 60 | 3.8, 5.3 | 2.4, 3.8 | 0.0, 0.0 | 56.3 |
| b, one descent | iv median earner | lien | 100 | 7.0, 10.6 | 5.3, 17.0 | 0.0, 2.5 | 56.3 |
| b, one descent | iv median earner | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.0, 0.1 | 0.0, 0.0 | 0.0 |
| b, one descent | iv median earner | income (cap 10% of income) | 60 | 0.0, 0.0 | 2.4, 3.9 | 0.0, 0.0 | 0.0 |
| b, one descent | iv median earner | income (cap 10% of income) | 100 | 0.0, 0.0 | 5.7, 22.2 | 0.0, 3.6 | 0.0 |
| b, one descent | v high earner | sale (central) | 30 | 0.0, 0.0 | 0.6, 0.9 | 0.0, 0.0 | 0.0 |
| b, one descent | v high earner | sale (central) | 60 | 0.0, 0.0 | 6.5, 10.7 | 0.0, 0.0 | 0.0 |
| b, one descent | v high earner | sale (central) | 100 | 0.0, 0.0 | 13.9, 35.1 | 1.9, 4.4 | 0.0 |
| b, one descent | v high earner | lien | 30 | 0.9, 1.4 | 0.6, 0.9 | 0.0, 0.0 | 60.5 |
| b, one descent | v high earner | lien | 60 | 8.6, 11.4 | 5.7, 8.7 | 0.0, 0.0 | 60.5 |
| b, one descent | v high earner | lien | 100 | 10.8, 14.1 | 10.2, 27.2 | 0.9, 3.6 | 60.5 |
| b, one descent | v high earner | income (cap 10% of income) | 30 | 0.0, 0.0 | 0.6, 0.9 | 0.0, 0.0 | 0.0 |
| b, one descent | v high earner | income (cap 10% of income) | 60 | 0.0, 0.0 | 6.2, 10.0 | 0.0, 0.0 | 0.0 |
| b, one descent | v high earner | income (cap 10% of income) | 100 | 0.0, 0.0 | 12.7, 34.9 | 1.9, 5.1 | 0.0 |

## 4. The net position by mode

The saving the household gets from the retired taxes (the six first) less the WDT it pays in life (305c's reading), pounds a household a year, median over paths, and the share of paths worse off (below zero). A deferral raises it now and is settled later (section 3).

| case | household | mode | year | net position | worse off % of paths | change from sale |
|---|---|---|---:|---:|---:|---:|
| a, fixed | i minimum wage, no wealth | sale (central) | 30 | 396 | 0.0 | 0 |
| a, fixed | i minimum wage, no wealth | sale (central) | 60 | 3,609 | 0.0 | 0 |
| a, fixed | i minimum wage, no wealth | sale (central) | 100 | 2,958 | 21.0 | 0 |
| a, fixed | i minimum wage, no wealth | lien | 30 | 396 | 0.0 | 0 |
| a, fixed | i minimum wage, no wealth | lien | 60 | 3,609 | 0.0 | 0 |
| a, fixed | i minimum wage, no wealth | lien | 100 | 3,158 | 14.0 | 200 |
| a, fixed | i minimum wage, no wealth | income (cap 10% of income) | 30 | 396 | 0.0 | 0 |
| a, fixed | i minimum wage, no wealth | income (cap 10% of income) | 60 | 3,609 | 0.0 | 0 |
| a, fixed | i minimum wage, no wealth | income (cap 10% of income) | 100 | 2,918 | 21.0 | -40 |
| a, fixed | ii minimum wage, owns a home | sale (central) | 30 | -5 | 49.0 | 0 |
| a, fixed | ii minimum wage, owns a home | sale (central) | 60 | 1,873 | 31.0 | 0 |
| a, fixed | ii minimum wage, owns a home | sale (central) | 100 | 1,712 | 41.0 | 0 |
| a, fixed | ii minimum wage, owns a home | lien | 30 | 74 | 41.0 | 79 |
| a, fixed | ii minimum wage, owns a home | lien | 60 | 2,309 | 19.0 | 436 |
| a, fixed | ii minimum wage, owns a home | lien | 100 | 2,127 | 34.0 | 414 |
| a, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 30 | -9 | 49.0 | -3 |
| a, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 1,863 | 32.0 | -10 |
| a, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 977 | 45.0 | -736 |
| a, fixed | iii asset-rich income-poor pensioner | sale (central) | 30 | -75 | 51.0 | 0 |
| a, fixed | iii asset-rich income-poor pensioner | sale (central) | 60 | 1,403 | 32.0 | 0 |
| a, fixed | iii asset-rich income-poor pensioner | sale (central) | 100 | 1,179 | 43.0 | 0 |
| a, fixed | iii asset-rich income-poor pensioner | lien | 30 | 26 | 43.0 | 101 |
| a, fixed | iii asset-rich income-poor pensioner | lien | 60 | 1,918 | 20.0 | 514 |
| a, fixed | iii asset-rich income-poor pensioner | lien | 100 | 1,594 | 35.0 | 414 |
| a, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | -93 | 51.0 | -18 |
| a, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 1,420 | 34.0 | 17 |
| a, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | 444 | 47.0 | -736 |
| a, fixed | iv median earner | sale (central) | 30 | 388 | 30.0 | 0 |
| a, fixed | iv median earner | sale (central) | 60 | 3,113 | 15.0 | 0 |
| a, fixed | iv median earner | sale (central) | 100 | 3,317 | 31.0 | 0 |
| a, fixed | iv median earner | lien | 30 | 417 | 21.0 | 29 |
| a, fixed | iv median earner | lien | 60 | 3,754 | 8.0 | 641 |
| a, fixed | iv median earner | lien | 100 | 3,705 | 20.0 | 389 |
| a, fixed | iv median earner | income (cap 10% of income) | 30 | 383 | 29.0 | -5 |
| a, fixed | iv median earner | income (cap 10% of income) | 60 | 3,103 | 18.0 | -10 |
| a, fixed | iv median earner | income (cap 10% of income) | 100 | 2,683 | 34.0 | -633 |
| a, fixed | v high earner | sale (central) | 30 | -339 | 51.0 | 0 |
| a, fixed | v high earner | sale (central) | 60 | 5,723 | 34.0 | 0 |
| a, fixed | v high earner | sale (central) | 100 | 12,384 | 13.0 | 0 |
| a, fixed | v high earner | lien | 30 | 207 | 49.0 | 546 |
| a, fixed | v high earner | lien | 60 | 7,512 | 20.0 | 1,789 |
| a, fixed | v high earner | lien | 100 | 12,408 | 5.0 | 24 |
| a, fixed | v high earner | income (cap 10% of income) | 30 | -426 | 51.0 | -87 |
| a, fixed | v high earner | income (cap 10% of income) | 60 | 4,615 | 35.0 | -1,108 |
| a, fixed | v high earner | income (cap 10% of income) | 100 | 11,552 | 15.0 | -832 |
| a, one descent | i minimum wage, no wealth | sale (central) | 30 | 228 | 0.0 | 0 |
| a, one descent | i minimum wage, no wealth | sale (central) | 60 | 3,609 | 0.0 | 0 |
| a, one descent | i minimum wage, no wealth | sale (central) | 100 | 2,882 | 21.0 | 0 |
| a, one descent | i minimum wage, no wealth | lien | 30 | 564 | 0.0 | 336 |
| a, one descent | i minimum wage, no wealth | lien | 60 | 3,609 | 0.0 | 0 |
| a, one descent | i minimum wage, no wealth | lien | 100 | 2,881 | 14.0 | -1 |
| a, one descent | i minimum wage, no wealth | income (cap 10% of income) | 30 | 228 | 0.0 | 0 |
| a, one descent | i minimum wage, no wealth | income (cap 10% of income) | 60 | 3,609 | 0.0 | 0 |
| a, one descent | i minimum wage, no wealth | income (cap 10% of income) | 100 | 2,900 | 21.0 | 19 |
| a, one descent | ii minimum wage, owns a home | sale (central) | 30 | 228 | 4.0 | 0 |
| a, one descent | ii minimum wage, owns a home | sale (central) | 60 | 2,109 | 29.0 | 0 |
| a, one descent | ii minimum wage, owns a home | sale (central) | 100 | 1,272 | 42.0 | 0 |
| a, one descent | ii minimum wage, owns a home | lien | 30 | 396 | 4.0 | 168 |
| a, one descent | ii minimum wage, owns a home | lien | 60 | 2,408 | 17.0 | 299 |
| a, one descent | ii minimum wage, owns a home | lien | 100 | 1,667 | 38.0 | 395 |
| a, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 228 | 4.0 | 0 |
| a, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 60 | 2,066 | 31.0 | -43 |
| a, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 100 | 138 | 49.0 | -1,134 |
| a, one descent | iii asset-rich income-poor pensioner | sale (central) | 30 | 141 | 4.0 | 0 |
| a, one descent | iii asset-rich income-poor pensioner | sale (central) | 60 | 1,692 | 31.0 | 0 |
| a, one descent | iii asset-rich income-poor pensioner | sale (central) | 100 | 739 | 45.0 | 0 |
| a, one descent | iii asset-rich income-poor pensioner | lien | 30 | 309 | 4.0 | 168 |
| a, one descent | iii asset-rich income-poor pensioner | lien | 60 | 1,905 | 22.0 | 213 |
| a, one descent | iii asset-rich income-poor pensioner | lien | 100 | 1,310 | 43.0 | 571 |
| a, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 141 | 4.0 | 0 |
| a, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | 1,664 | 33.0 | -28 |
| a, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | -255 | 51.0 | -994 |
| a, one descent | iv median earner | sale (central) | 30 | 417 | 2.0 | 0 |
| a, one descent | iv median earner | sale (central) | 60 | 3,547 | 15.0 | 0 |
| a, one descent | iv median earner | sale (central) | 100 | 3,126 | 33.0 | 0 |
| a, one descent | iv median earner | lien | 30 | 585 | 2.0 | 168 |
| a, one descent | iv median earner | lien | 60 | 3,574 | 8.0 | 27 |
| a, one descent | iv median earner | lien | 100 | 2,998 | 21.0 | -127 |
| a, one descent | iv median earner | income (cap 10% of income) | 30 | 417 | 2.0 | 0 |
| a, one descent | iv median earner | income (cap 10% of income) | 60 | 3,537 | 15.0 | -10 |
| a, one descent | iv median earner | income (cap 10% of income) | 100 | 2,089 | 36.0 | -1,037 |
| a, one descent | v high earner | sale (central) | 30 | 508 | 37.0 | 0 |
| a, one descent | v high earner | sale (central) | 60 | 5,424 | 34.0 | 0 |
| a, one descent | v high earner | sale (central) | 100 | 12,347 | 17.0 | 0 |
| a, one descent | v high earner | lien | 30 | 811 | 30.0 | 303 |
| a, one descent | v high earner | lien | 60 | 6,380 | 28.0 | 956 |
| a, one descent | v high earner | lien | 100 | 11,907 | 12.0 | -440 |
| a, one descent | v high earner | income (cap 10% of income) | 30 | 540 | 37.0 | 33 |
| a, one descent | v high earner | income (cap 10% of income) | 60 | 5,069 | 35.0 | -356 |
| a, one descent | v high earner | income (cap 10% of income) | 100 | 10,453 | 22.0 | -1,895 |
| b, fixed | i minimum wage, no wealth | sale (central) | 30 | 3,609 | 0.0 | 0 |
| b, fixed | i minimum wage, no wealth | sale (central) | 60 | 2,730 | 15.0 | 0 |
| b, fixed | i minimum wage, no wealth | sale (central) | 100 | 3,563 | 18.0 | 0 |
| b, fixed | i minimum wage, no wealth | lien | 30 | 3,609 | 0.0 | 0 |
| b, fixed | i minimum wage, no wealth | lien | 60 | 3,004 | 8.0 | 274 |
| b, fixed | i minimum wage, no wealth | lien | 100 | 3,485 | 15.0 | -78 |
| b, fixed | i minimum wage, no wealth | income (cap 10% of income) | 30 | 3,609 | 0.0 | 0 |
| b, fixed | i minimum wage, no wealth | income (cap 10% of income) | 60 | 2,730 | 15.0 | 0 |
| b, fixed | i minimum wage, no wealth | income (cap 10% of income) | 100 | 3,563 | 18.0 | 0 |
| b, fixed | ii minimum wage, owns a home | sale (central) | 30 | 624 | 41.0 | 0 |
| b, fixed | ii minimum wage, owns a home | sale (central) | 60 | -6,585 | 74.0 | 0 |
| b, fixed | ii minimum wage, owns a home | sale (central) | 100 | 1,902 | 47.0 | 0 |
| b, fixed | ii minimum wage, owns a home | lien | 30 | 1,540 | 25.0 | 916 |
| b, fixed | ii minimum wage, owns a home | lien | 60 | -3,463 | 71.0 | 3,122 |
| b, fixed | ii minimum wage, owns a home | lien | 100 | 840 | 46.0 | -1,062 |
| b, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 401 | 44.0 | -223 |
| b, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 60 | -8,763 | 79.0 | -2,178 |
| b, fixed | ii minimum wage, owns a home | income (cap 10% of income) | 100 | -3,476 | 56.0 | -5,378 |
| b, fixed | iii asset-rich income-poor pensioner | sale (central) | 30 | 232 | 49.0 | 0 |
| b, fixed | iii asset-rich income-poor pensioner | sale (central) | 60 | -7,118 | 76.0 | 0 |
| b, fixed | iii asset-rich income-poor pensioner | sale (central) | 100 | 1,369 | 48.0 | 0 |
| b, fixed | iii asset-rich income-poor pensioner | lien | 30 | 1,007 | 31.0 | 775 |
| b, fixed | iii asset-rich income-poor pensioner | lien | 60 | -3,996 | 74.0 | 3,122 |
| b, fixed | iii asset-rich income-poor pensioner | lien | 100 | 307 | 48.0 | -1,062 |
| b, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 58 | 49.0 | -175 |
| b, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | -9,296 | 81.0 | -2,178 |
| b, fixed | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | -4,009 | 57.0 | -5,378 |
| b, fixed | iv median earner | sale (central) | 30 | 2,868 | 17.0 | 0 |
| b, fixed | iv median earner | sale (central) | 60 | -2,401 | 66.0 | 0 |
| b, fixed | iv median earner | sale (central) | 100 | 1,187 | 48.0 | 0 |
| b, fixed | iv median earner | lien | 30 | 3,449 | 8.0 | 581 |
| b, fixed | iv median earner | lien | 60 | -159 | 52.0 | 2,242 |
| b, fixed | iv median earner | lien | 100 | 1,742 | 47.0 | 555 |
| b, fixed | iv median earner | income (cap 10% of income) | 30 | 2,762 | 17.0 | -106 |
| b, fixed | iv median earner | income (cap 10% of income) | 60 | -3,900 | 70.0 | -1,499 |
| b, fixed | iv median earner | income (cap 10% of income) | 100 | -2,454 | 54.0 | -3,641 |
| b, fixed | v high earner | sale (central) | 30 | 2,437 | 44.0 | 0 |
| b, fixed | v high earner | sale (central) | 60 | -5,923 | 58.0 | 0 |
| b, fixed | v high earner | sale (central) | 100 | 12,384 | 26.0 | 0 |
| b, fixed | v high earner | lien | 30 | 5,584 | 29.0 | 3,146 |
| b, fixed | v high earner | lien | 60 | -1,090 | 53.0 | 4,832 |
| b, fixed | v high earner | lien | 100 | 12,408 | 23.0 | 24 |
| b, fixed | v high earner | income (cap 10% of income) | 30 | 857 | 47.0 | -1,581 |
| b, fixed | v high earner | income (cap 10% of income) | 60 | -12,429 | 66.0 | -6,507 |
| b, fixed | v high earner | income (cap 10% of income) | 100 | 11,517 | 34.0 | -866 |
| b, one descent | i minimum wage, no wealth | sale (central) | 30 | 3,609 | 0.0 | 0 |
| b, one descent | i minimum wage, no wealth | sale (central) | 60 | 2,730 | 15.0 | 0 |
| b, one descent | i minimum wage, no wealth | sale (central) | 100 | 3,563 | 18.0 | 0 |
| b, one descent | i minimum wage, no wealth | lien | 30 | 3,609 | 0.0 | 0 |
| b, one descent | i minimum wage, no wealth | lien | 60 | 3,004 | 9.0 | 274 |
| b, one descent | i minimum wage, no wealth | lien | 100 | 3,485 | 15.0 | -78 |
| b, one descent | i minimum wage, no wealth | income (cap 10% of income) | 30 | 3,609 | 0.0 | 0 |
| b, one descent | i minimum wage, no wealth | income (cap 10% of income) | 60 | 2,730 | 15.0 | 0 |
| b, one descent | i minimum wage, no wealth | income (cap 10% of income) | 100 | 3,563 | 18.0 | 0 |
| b, one descent | ii minimum wage, owns a home | sale (central) | 30 | 2,161 | 18.0 | 0 |
| b, one descent | ii minimum wage, owns a home | sale (central) | 60 | -9,842 | 81.0 | 0 |
| b, one descent | ii minimum wage, owns a home | sale (central) | 100 | -2,991 | 52.0 | 0 |
| b, one descent | ii minimum wage, owns a home | lien | 30 | 2,293 | 10.0 | 132 |
| b, one descent | ii minimum wage, owns a home | lien | 60 | -5,441 | 75.0 | 4,401 |
| b, one descent | ii minimum wage, owns a home | lien | 100 | -2,703 | 55.0 | 288 |
| b, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 30 | 2,157 | 18.0 | -3 |
| b, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 60 | -11,433 | 83.0 | -1,591 |
| b, one descent | ii minimum wage, owns a home | income (cap 10% of income) | 100 | -8,742 | 60.0 | -5,750 |
| b, one descent | iii asset-rich income-poor pensioner | sale (central) | 30 | 1,636 | 21.0 | 0 |
| b, one descent | iii asset-rich income-poor pensioner | sale (central) | 60 | -10,375 | 83.0 | 0 |
| b, one descent | iii asset-rich income-poor pensioner | sale (central) | 100 | -3,524 | 53.0 | 0 |
| b, one descent | iii asset-rich income-poor pensioner | lien | 30 | 1,797 | 13.0 | 162 |
| b, one descent | iii asset-rich income-poor pensioner | lien | 60 | -5,974 | 78.0 | 4,401 |
| b, one descent | iii asset-rich income-poor pensioner | lien | 100 | -3,236 | 58.0 | 288 |
| b, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 30 | 1,634 | 21.0 | -1 |
| b, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 60 | -11,965 | 84.0 | -1,591 |
| b, one descent | iii asset-rich income-poor pensioner | income (cap 10% of income) | 100 | -9,275 | 60.0 | -5,750 |
| b, one descent | iv median earner | sale (central) | 30 | 4,061 | 5.0 | 0 |
| b, one descent | iv median earner | sale (central) | 60 | -4,274 | 71.0 | 0 |
| b, one descent | iv median earner | sale (central) | 100 | -951 | 51.0 | 0 |
| b, one descent | iv median earner | lien | 30 | 3,772 | 2.0 | -289 |
| b, one descent | iv median earner | lien | 60 | -1,462 | 62.0 | 2,812 |
| b, one descent | iv median earner | lien | 100 | -1,120 | 52.0 | -169 |
| b, one descent | iv median earner | income (cap 10% of income) | 30 | 4,058 | 5.0 | -3 |
| b, one descent | iv median earner | income (cap 10% of income) | 60 | -4,966 | 72.0 | -692 |
| b, one descent | iv median earner | income (cap 10% of income) | 100 | -6,083 | 59.0 | -5,132 |
| b, one descent | v high earner | sale (central) | 30 | 3,672 | 34.0 | 0 |
| b, one descent | v high earner | sale (central) | 60 | -19,604 | 74.0 | 0 |
| b, one descent | v high earner | sale (central) | 100 | 12,384 | 36.0 | 0 |
| b, one descent | v high earner | lien | 30 | 4,765 | 26.0 | 1,093 |
| b, one descent | v high earner | lien | 60 | -10,048 | 71.0 | 9,556 |
| b, one descent | v high earner | lien | 100 | 12,148 | 36.0 | -235 |
| b, one descent | v high earner | income (cap 10% of income) | 30 | 3,631 | 34.0 | -41 |
| b, one descent | v high earner | income (cap 10% of income) | 60 | -24,731 | 78.0 | -5,127 |
| b, one descent | v high earner | income (cap 10% of income) | 100 | 10,304 | 39.0 | -2,079 |

Households: i = minimum wage, no wealth (decile 2, wealth GBP 0, line D1, liquid share of the line None), ii = minimum wage, owns a home (decile 2, wealth GBP 300,000, line D6, liquid share of the line 0.09300000000000003), iii = asset-rich income-poor pensioner (decile 1, wealth GBP 376,600, line D6, liquid share of the line 0.09300000000000003), iv = median earner (decile 5, wealth GBP 236,500, line D5, liquid share of the line 0.066), v = high earner (decile 10, wealth GBP 932,200, line D9, liquid share of the line 0.128).

