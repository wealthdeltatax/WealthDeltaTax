# 251c: the two headline cases, run directly at 1,000 paths and three seeds

Analysis only; nothing under `model/` changed. Household arm, `median_mid`, the 217c schedule, n 3, p 0.75, o 20 bp, E0, **1,000 paths x 3 seeds** (20261118, 20261125, 20261202; 3,000 paths pooled), x of 1, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 7, 8, 10. Driver `run.py` (the 247c override and the 239c method), tables `tables.py`, study run **47181318012** (Actions, 11 min 38 s, green, **read**: the artifact `headline-cases-results` decoded from the read job's log, sha256 of every decoded file checked against the artifact listing; `tables.md` is byte-identical). Numbers: `tables.md` (everything), `by_s_x.csv`, `boundary.csv`, `growth.csv`, `series_by_decade.csv`, `headline_factors.csv`, `comparison_247c.csv`, `equality.json`, `solve.json`, `quotable.csv`. The per-path and series files (3 MB and 4.5 MB) stay in the artifact and are not committed.

## What "s" means here (read this first)
This run uses the 247c route unchanged: s is the share of the regime yield **added** as a gain on net financial and pension, on top of what the saving rule already retains. **254c (merged) shows that double counts**: with the overlap taken out, 247c's s 50 gives about 0.4 to 0.5% a year of wealth growth (this run, uncorrected: 1.08%) and s 85 about 1.5 to 1.6% (here 2.14%). So **"50% and 85% of the yield" in 247c's sense stand for about 0.5% and 1.6%, not 1.1% and 2.1%**. The cases below are therefore labelled by the growth they reach. Corrected total shares, from 254c (a rerun at 200 paths, one seed, `results/254c-double-count/`): s of about **71** (70.2 to 72.3) for 1.1% and about **100** (98.8 to 99.7) for 2.1%. **This run does not cover those two s**: it ran the 247c route at s 0, 50 and 85, and solved the 247c-sense s that hits the targets (50.2 and 83.3). No run at the corrected s was started (the brief gives one run); a 1,000-path rerun of 254c's `corrected.py` at s 71 and 100 is the follow-up (entry in `project/brief-suggestions.md`).

## Answer: the two-row table, by growth reached
| Case (by growth) | Growth of payer wealth over GDP, median (mean), a year | Boundary x (75% line), this run (95%) | Years to replace a tax at x* | Success at x 5% (95%) | Fund failure at x 5% (95%) | L at zero in year 100, x 5% | s that gives it |
|---|--:|--:|--:|--:|--:|--:|---|
| **About 1.1% a year** | 1.08% (1.15%) | **3.28** (3.18 to 3.39) | 30.4 (29.5 to 31.4) | 55.1% (53.3 to 56.9) | 1.53% (1.15 to 2.04) | 19.8% | 247c route: 50.2 (50 in this run). Corrected (254c): about 71 |
| **About 2.1% a year** | 2.14% (2.20%) | **5.59** (5.39 to 5.76) | 17.9 (17.4 to 18.6) | 79.2% (77.7 to 80.6) | 1.17% (0.84 to 1.62) | 3.4% | 247c route: 83.3 (85 in this run). Corrected (254c): about 100 |
| Reference, s 0 (the 217c point) | -0.06% (0.01%) | 2.26 (2.20 to 2.31) | 44.3 (43.3 to 45.4) | 24.3% (22.8 to 25.9) | 0.73% (0.48 to 1.11) | 66.6% | |

**Boundary range to quote** (252c, merged: the class the growth lands on matters as much as the growth):
- **About 1.1% a year: 3.2 if the growth comes only through net financial and pension, about 5.0 if it reaches all asset classes** (252c at 1.07%: 3.21 and 5.04; 237c, all classes, at 1.1%: 5). This run's 3.28 (3.18 to 3.39) is the net-financial-and-pension end. **The corrected s of about 71 is that end**: the retained yield is a return on net financial and pension only, so it lands on those two classes; 254c's rerun at s 70 to 72 gives a boundary of 3.11 to 3.21 and 54 to 56% success at x 5% (200 paths, one seed), inside this run's interval.
- **About 2.1% a year: 4.7 to 5.1 through net financial and pension (254c's rerun at s of about 99; this run's uncorrected route gives 5.59, higher), and beyond 10 for all classes (237c, `high` case)**. Do not quote 5.59 for the corrected s: 254c finds that at equal growth the 247c route reads 0.3 to 0.9 x too high at 2.1% because the extra gain falls on all lines there and on the lines with least saving (the rich) in the rerun.

**Does the run say the headlines are met?** Realised growth against the target: s 50 gives 1.076% against 1.1% (-0.024 points; the brief's 1.06 is also within 0.02), s 85 gives 2.143% against 2.1% (+0.043; the brief's 2.12 within 0.03). Both are within 0.1 points, so no extra case at the solved s was added. The s that hits each target is solved by secant at seed 1, x 5%, 1,000 paths (`solve.json`): **50.23% gives 1.1006% and 83.30% gives 2.1003%** (247c's linear interpolation said 51 and 85; the three seeds' medians at s 50 are 1.095, 1.033 and 1.097, a seed spread of 0.06 points). All of this is in 247c's sense of s.

## Boundary with an interval (`boundary.csv`)
Pooled political success crosses 75% at (linear between grid points; 95% by a path bootstrap, B 4,000, paths resampled within each seed and jointly across x; every resample crossed):
| s % | x* pooled | 95% | seeds 1 / 2 / 3 | PCHIP |
|--:|--:|--:|--:|--:|
| 0 | 2.256 | 2.203 to 2.311 | 2.323 / 2.214 / 2.239 | 2.26 |
| 50 | 3.284 | 3.184 to 3.387 | 3.396 / 3.210 / 3.264 | 3.278 |
| 85 | 5.588 | 5.388 to 5.763 | 5.793 / 5.439 / 5.544 | 5.593 |

At s 0 this is the 239c result (2.26, 2.21 to 2.31) to the digit. The seed spread (SD about 0.1 at s 50, 0.18 at s 85) is about the bootstrap error of one seed's boundary, as in 239c.

## Political success and fund failure by x
Pooled share of 3,000 paths with Wilson 95% (all 13 x in `tables.md` and `by_s_x.csv`):
| x % | s 0 | s 50 | s 85 |
|--:|--:|--:|--:|
| 2 | 81.8 (80.3 to 83.1) | 92.0 (91.0 to 93.0) | 97.1 (96.4 to 97.6) |
| 3 | 57.8 (56.0 to 59.6) | 79.2 (77.7 to 80.6) | 92.6 (91.6 to 93.5) |
| 5 | 24.3 (22.8 to 25.9) | 55.1 (53.3 to 56.9) | 79.2 (77.7 to 80.6) |
| 7 | 12.4 (11.2 to 13.6) | 36.9 (35.2 to 38.6) | 64.7 (63.0 to 66.4) |
| 10 | 4.5 (3.8 to 5.3) | 19.3 (17.9 to 20.8) | 42.1 (40.3 to 43.8) |

Fund failure (refunds or costs unpaid) is 0 to 1.5% of paths up to x 5% in every case and rises to 3.9% (s 0), 9.8% (s 50, 8.8 to 10.9) and 3.8% (s 85) at x 10. The fill year is 6 (p10 5, p90 8) in every case and at every x.

## P14a to P14d, L and the fund, x 5% (`by_s_x.csv`, `series_by_decade.csv`)
- **Failing paths** (no political success): 75.7% (s 0), 44.9% (s 50), 20.8% (s 85). Among them, years with an unmet commitment (p10 / median / p90): 16 / 46 / 63, 8 / 29 / 53, 4 / 16 / 38; unmet share of what was committed (median): 39%, 23%, 10%; first unmet year (median): 51.5, 55, 55; share of years 71 to 100 unmet (median): 1.0, 0.57, 0.2. Reinvestment shortens and shrinks the shortfall and leaves its timing (about year 51 to 55) where it was.
- **L over GDP** (median, decades 1 / 3 / 5 / 7 / 10, % of GDP): s 0: 19 / 99 / 71 / 0.2 / 0; s 50: 22 / 135 / 183 / 212 / 251; s 85: 24 / 171 / 331 / 628 / 1,147. **L over L\*** (median): s 0: 1.0 / 4.3 / 2.3 / 0.0 / 0.0; s 50: 1.0 / 5.4 / 5.7 / 5.2 / 5.0; s 85: 1.0 / 5.7 / 7.9 / 12.8 / 22.7. At s 0 L is drained to zero (at zero in year 100 on 66.6% of paths, the p10 zero from decade 5); at s 50 it is still 5 times target at decade 10 (at zero on 19.8%, the share of paths at zero peaking at 25.5% in decade 7); at s 85 it is 7.6% at the peak and 3.4% at year 100. At s 85 L is 22.7 times its target at decade 10: the fund is not drained but also far above target (the p10 to p90 spread is 0.6 to 125 times).
- **M1a, D and net M1** (median, % of GDP, decades 1 / 5 / 10): M1a s 50: 4.4 / 3.8 / 6.5; s 85: 5.2 / 7.8 / 13.8; s 0: 3.5 / 1.7 / 1.4. D (the replacement demand): 0.6 / 10.4 / 16.2 at s 50 and 0.6 / 10.5 / 16.2 at s 85 (the same, as D does not depend on s until the shortfall does). Net M1: s 50 0.07 / 0.42 / 0.58; s 85 0.08 / 0.73 / 2.35; s 0 0.06 / 0.18 / -4.5 (negative from decade 7).
- **Rate trace** (`headline_factors.csv`, seed 1, x 5%, median per path, decade 10): wealth over GDP (F1) 4.8, 14.2, 38.1 for s 0, 50, 85; average rate on gains (F2) 8.3%, 17.3%, 36.1%; gain over wealth (F3) 3.4%, 4.9%, 5.9%; net settlement (F4) 1.26, 0.66, 0.20. The identity M1a = F1 x F2 x F3 x F4 holds to 4e-15. Growth raises F1 and F2 (the schedule is progressive) and F4 falls (more of the tax assessed is not received in the year, as 252c finds for these classes).

## 200 paths against 1,000 x 3 (`comparison_247c.csv`)
**200 paths did not mislead on the measured points.** Political success at the nine integer x agrees with the 1,000 x 3 value (exact binomial p of 0.05 or more under the pooled share) at **9 of 9 points for s 0 and 9 of 9 for s 50** (largest gap 5.9 points, s 50 at x 4: 60.0 against 65.9, p 0.086; the others under 4). At s 0 the 247c boundary (2.2) is the 239c one. At s 50 the 247c boundary read 3.2 and the run gives 3.28 (3.18 to 3.39). **The interpolation for s 85 was a little low**: 247c's s 85 (the mean of its s 80 and 90) read a boundary of about 5.3 and 77% success at x 5%; the run gives 5.59 (5.39 to 5.76) and 79.2% (77.7 to 80.6), both just outside the interval, and its success is 2 to 4.7 points under the run at x 3 to 8. The 247c grid is five-point wide in s, so an interpolated case should be read as indicative.

## Equality of s = 0 with the 239c 1,000-path run (`equality.json`)
**0 differences**: 24 points (E0, three seeds, the eight x in common: 1, 2, 2.5, 3, 3.5, 4, 5, 10), 0 headline measures differ, 600 per-path arrays equal bit for bit, 624 series (p10, median, p90) equal. This run is on main after 241c; the one-path difference that 246c found against the stored 217c files (written before 241c) does not appear against the 239c files at these points. I did not test why.

## Limits
- **s is 247c's s, and double counts** (above). The corrected cases (s about 71 and 100) were not run at 1,000 paths; their figures here are 254c's 200-path, one-seed reruns.
- The boundary and its interval carry sampling error only (3,000 paths, interpolation on a 0.5 to 1 wide grid; PCHIP agrees to 0.006), not schedule, calibration or model uncertainty; one schedule, `median_mid`, E0, p 0.75, o 20 bp; the household arm is approximate (216c).
- Growth is the 237c measure (median over paths of ln(R10 / R1) / 90); its mean over paths is 0.07 points higher at s 50 and 0.05 at s 85. The solve is at seed 1 and 1,000 paths; the three seeds' medians differ by 0.06 points.
- The series pooled over seeds are means of the three seeds' quantiles (p10, median, p90 by year), not quantiles of the pooled 3,000 paths.
- The fund's safe return is held at its 217c value (247c); the factors are seed 1 only.
- Not run: other schedules, p, n, o, E1 to E3, the legacy arm, a back-loaded or a payer-only gain (252c did those at 200 paths).

## Reproduce
```
export NPY_DISABLE_CPU_FEATURES=X86_V4
python -I results/251c-headline-cases/run.py --paths 1000 --workers 4 --out DIR      # about 11 min on a 4-core runner (the Actions workflow headline-cases.yml)
python -I results/251c-headline-cases/tables.py DIR
```
