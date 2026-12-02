# 227c: does population change the 217c boundary? (sensitivity test, no model change)

**EXPLORATORY. Not an official run. No model file touched.**

## Block 1: adult population at four dates (held ONS file)

**Source and read mark.** Read directly from the held workbook `data/uk-wealth-tables/098r/gb1/gb_ppp_machine_readable.xlsx`, sheet `Population` (ONS 2024-based national projections, published 28 April 2026, **Great Britain**, **principal projection**), single year of age, both sexes, by `results/population/block1.py` (run `python -I`). Read mark: **R** = read from the held file; **n/h** = not held. The workbook reaches 2124, so all four dates are read. Age cells are single years to 104, then `105 - 109` and `110 and over` (summed; lower bound used). Dates are mid-year. Shares use the 16+ denominator unless stated.

| Date (mid-) | Total pop | Adults 16+ | Adults 18+ | 65+ | 80+ | 65+ share of 16+ | 80+ share of 16+ | 65+ share of 18+ | 80+ share of 18+ | Mark |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|:-:|
| 2024 | 67,353,582 | 55,142,140 | 53,529,934 | 12,812,472 | 3,498,312 | 23.2% | 6.3% | 23.9% | 6.5% | R |
| 2049 | 70,501,303 | 60,250,156 | 58,941,518 | 17,351,218 | 6,479,198 | 28.8% | 10.8% | 29.4% | 11.0% | R |
| 2074 | 69,673,441 | 60,601,904 | 59,374,625 | 20,832,982 | 8,397,621 | 34.4% | 13.9% | 35.1% | 14.1% | R |
| 2124 | 63,387,658 | 55,380,454 | 54,316,086 | 21,567,439 | 10,192,465 | 38.9% | 18.4% | 39.7% | 18.8% | R |

**Migration variants: n/h.** Only the principal (`ppp`) workbook is held. The other variants (high `pph`, low `ppl`, zero net `ppz`, and the rest listed in `gb1/NPP codes.txt`) were recorded in 098r as living on branch `brief/098r-was-tables-population`; that branch is not on origin, so no variant figure is given here and none is invented. GB is not UK: the UK totals in `research/notes/226r-uk-adult-population-evidence.md` are larger (Northern Ireland) and are not mixed in.

Read: adults 16+ grow 9% to 2049, flat to 2074, then fall to about the 2024 level by 2124; the 65+ share rises from 23% to 39% and the 80+ share triples (6% to 18%). Ageing is the large movement; adult headcount is not.
