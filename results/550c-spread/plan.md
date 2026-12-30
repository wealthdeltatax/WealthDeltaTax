# 550c S1: plan, spread sources, cost

## Method
- The model's 14 lines (D1 to D9, D10a, D10b, RL1 to RL3), household arm, default point (median saving, mid regime), today's lever defaults, under end-point and area. Schedule: entry 4%, ceiling 90%, k 1, threshold half the median house price (WDT.md 3.3, 3.5).
- A household is a column of the walk's path axis (`revenue.run_lines`). Each line is walked by N households with the same opening balances and the same mean return in every year. No model change: the driver adds the household's deviation to the hook's property, net financial and physical gains. Pension is pooled and keeps the group's gain.
- Backdrops: `fixed` (the arm's scenario gains; the representative never has a loss) and `market` (the model's AR(1) market paths on top, as `paths: true`).
- Zero spread is checked in `run.py --smoke` against the model's own walk (equal array for array, fixed gains; to 1e-12, market paths).
- Windows: years 1 to 30 (19 §4.3's horizon) and 31 to 100.

## Spread sizes (SD of the return, points a year)
| arm | SD | source |
|---|---|---|
| persistent | 3.0 | register I-W2a: P10 to P90 of the individual fixed effect 7.7 points, read as a normal SD |
| persistent | 5.5 | register I-W1d: SD of the persistent component (5 to 6) |
| persistent | 7.0 | register I-W1a high: P10 to P90 gap of average return 18 points, read as a normal SD |
| dynasty | 5.5 | as I-W1d, the heir keeps the whole draw: an upper bound, no source |
| yearly | 4, 8, 12 | **no source**: a sweep |

- A persistent household's heir draws `0.13 x parent + noise` (register I-W2b, the slope of a child's return fixed effect on the parent's).
- All are Norwegian, 2005 to 2015 (Fagereng and others), foreign for the UK.
- 19 §4.3's four tiers (-4.55 to +3.45 points) are differences between wealth levels, not within one, and are not used.
- The draws are independent of wealth. The sources say returns rise with wealth; the groups here keep one mean.

## Cost
Measured in the session: 100 households (market: 10 paths x 10) take 2 s a cell, 28 cells 60 s. The full run (1,000 households; market 40 paths x 100; a doubling check) is past the local limit and goes to Actions (`550c-spread.yml`), estimated 15 to 30 minutes.

## Second pass: equal total wealth (guru, 2026-12-30)
- Lasting differences compound, so equal mean yearly returns give the group more wealth than its representative. Each arm with a spread is run twice: as in S2, and with "equal wealth".
- Equal wealth: an untaxed walk lowers each line's return (property, net financial, physical; debts still earn 0%) by one amount a year, per death phase and market path, until the households' mean wealth equals the untaxed representative's. The taxed walk uses the same amounts. The step is linear in the return, so one difference solves it; the driver checks the match to 1e-6 in every year.
- Total wealth is reported for every arm, untaxed and taxed, at years 30 and 100.
- One study run, one job (about four times S2's 13 minutes, an estimate).
