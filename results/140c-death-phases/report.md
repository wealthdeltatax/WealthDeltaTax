# 441c report: death-phase timing on the headline

Run 50377739171 (48 runs: 6, 10, 15, 30 phases x situations a, b x paces 10, 30 x 3 seeds, 1,000 paths, 300 years; plus the 8% block on 434c's driver, 200 paths, three seeds). Tables: `tables.md`, `ranges.csv`; raw: `runs.csv`, `series.csv`, `block.csv`.

## Premise correction
The headline already runs **10 phases**, not six (149c set `N_PHASE = 10`; only the legacy arm keeps six). So the baseline is 10 and the comparison is 6, 15, 30. `model-specs/limitations.md` and the assumptions ledger still say six (left for the guru).

Early check: the 10-phase cell (C, a, x 10, seed 20261118) reproduces run 10's base to the digit: L100 1786.2874049195348, breach 0.7, six median 96, nine median 234, never-nine 14.7.

## Result in one paragraph
The convention does not move the headline's levels much, and moves its receipts path a great deal. Medians, never-nine share, fund at year 100 and the unpaid-refund result are inside or near sampling at 10, 15 and 30 phases. The 6-phase count is the outlier on breach. The within-year path of M1a (years 5 to 30) is a sawtooth that is an artefact of how few death cohorts there are: its year-to-year sd is 6.5 points of GDP at 10 phases and 0.16 at 30. The mean M1a also drifts down with the count (heir tax), by 0.14 to 0.21 points from 10 to 30.

## Verdict by the rule (range across counts within 1.5 x the seed range at the 10-phase cell)
| measure | a x 10 | a x 30 | b x 10 | b x 30 |
|---|---|---|---|---|
| breach (300 y) | **no** (0.7 pt, 3.3x; 10/15/30 agree within 0.1) | stands | stands | stands |
| six median | stands (1.3x) | **no** (1.7 yr, seed range 0; monotone 42.3 to 40.7) | stands | stands |
| nine median | stands | stands | stands | stands |
| never-nine share | stands | stands | stands | stands |
| fund y100 | stands | stands | stands | **no** (1.7x; 10 phases is the low cell: 551, 472, 496, 495) |
| covered share y101-200 | stands | stands (1.0x) | stands | **no** (6.7x; 96.2, 94.2, 95.2, 95.6) |
| unpaid refunds, backstop | none, none | none, none | none | none; backstop 0.30, 0.13, 0.03, 0.00 % of paths (inside seed range) |
| M1a mean y5-30 | **no** (7.9x) | **no** | **no** (12x) | **no** |
| M1a swing y5-30 | **no** (59x) | **no** | **no** (101x) | **no** |

Where it fails, the stated effect is the range in `tables.md`: breach 0.7 points (a x 10, all of it from 6 phases); six median up to 1.7 years; b x 30 fund at year 100 up to 17% and covered share up to 2 points (non-monotone, so not a trend I can explain); M1a mean 0.47 to 0.64 points of GDP from 6 to 30 phases, 0.14 to 0.21 from 10 to 30.

## Predictions scored
1. Breach unchanged: **partly wrong**. a x 10 is 1.3 at 6 phases and 0.7 at 10, 15, 30; others inside seed range.
2. Medians within 3 years: right except the a x 30 nine (6.2 years, but its seed range is 28 years, so it is noise). "Identical at x 10": not quite, 1.3 to 1.7 years.
3. Never-nine within 2 points: **right** (max 0.9).
4. Fund y100 within 10%: right in three of four cells; **wrong** at b x 30 (17%).
5. Means equal, swing falls: **half wrong**. Refunds equal (0.02 point), M1b equal, swing falls (sd down 52x at a, 90x at b, more than the 8x predicted). But the mean M1a is not equal: it falls 0.5 to 0.6 points from 6 to 30 phases, mostly the heir-tax line (2.69 to 2.33; 3.37 to 2.92) and the death settlement. I did not trace the mechanism.
6. No unpaid refunds: **right**. Backstop falls with the count at b, under 0.5% of paths.
7. Combined funding unchanged: **wrong** at b x 30 only (covered share).
8. Block: share 92.4 to 94.3 (one household step between 6 and 10 phases, not under 1 point strictly); receipts at the solved scale 7.94 to 8.01, **right**; others-pay rises with the count by 4 to 5% in three shapes, **wrong direction** for b council_logistic (54,459 to 49,701, -9%).
9. Verdict "stands except M1a swing": **wrong in detail** (see table).

## The block at 8% (434c shapes)
Block share of households 92.4 to 94.3 at every count; receipts 7.94 to 8.01. The 6-phase cell is one household step higher in three of four shape rows. The others-pay figure moves 4 to 9% across counts. The block finding stands.

## What this means
- Keep 10 phases for the headline levels; the 6-phase legacy figures are the outlier on breach.
- Any statement about M1a year by year in years 5 to 30 at 10 phases is carrying a phase-count artefact: the range is 8.3 points at a, 12.6 at b, against 0.5 and 1.4 at 30 phases. Quote means or windows, not single years, or run 30 phases (cost: about 4x time, 7.5 GB per 1,000 paths).
- The mean M1a level at 10 phases is 3% (a) to 3% (b) above the 30-phase level. Not a lever; a convention to state.
- Left for the guru: `limitations.md` and the ledger say six phases.
