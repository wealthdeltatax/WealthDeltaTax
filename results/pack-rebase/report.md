# 389c S2: the grid on the rebased pack, against run 8

By `code`, 2026-12-13. Branch `code/389-s2`. The study is run 8's headline run (`results/292c-headline/run.py`, brief 288c, workflow `headline.yml`) on the pack rebased in S1 (PR 178). **Run 8's records are untouched** (`results/181c-final-run/2026-12-11-run8/`); the new run's files are in `run/` here; `compare.py` made the table below from the two `headline.json` files.

## Runs
- Part 0 as a checkpoint: run 49089376567 (green, 7,113 s). It holds both reference cases (x 10, N1, situations a and b) and read as below before the rest was started.
- The full run: **49103799839**, 4 parts, merge green, 32 of 32 cases, 614 jobs, flow identities exact (0 failed), parts 6,395, 4,094, 4,310 and 5,650 s. Commit `b13a4e25` (branch `code/389-s2`, no model change since S1). Settings as run 8: point 10,000 paths of seed 20261118, grid cells three seeds x 1,000 paths, chunk 1000.
- **Repeated part.** Part 0 of the full run equals part 0 of 49089376567 in every field of `part.json` but the wall time. This is a byte-identity check of one repeated part, not the chunk-2000 pair of run 8 (not run; the identity job was not asked for).
- Two earlier dispatches of parts 1 to 3 one by one were cancelled by the workflow's concurrency group (49103360415, 49103362786, 49103365150) and read nothing.

## What the rebase changes (S1, for the side-by-side)
| | run 8 (old pack) | rebased pack |
|---|---|---|
| nine taxes, % of GDP | 31.46 | **30.958** (OBR EFO October 2026 outturn, National Accounts basis, Table A.5 over Table A.3 GDP £3,070bn) |
| six of phase 1, % of GDP | 8.11 | **7.701** (National Accounts; the cash series 8.110 is named beside it, as the guru ruled) |
| council scenario ceiling (what the council run can retire), % of GDP | 31.46 | 30.958 |
| pace x grid | 5, 10, 20, 30; reference 10 | unchanged; x is a lever and is not re-solved (the relief comes out of the council run on the pack, so it follows the new base; no separate solve) |
| lines on the outturn basis | forecast, March 2023 | income tax 10.726, NICs 6.658, VAT 5.873, corporation tax 3.202, CGT 0.792, IHT 0.277, stamp duty 0.694 (property 0.541, shares 0.153), business rates 1.094, council tax 1.642 |

**Mixed bases (guru: stand, list them).** Five lines of the pack stay `forecast` (March 2023): `paye` 8.83, `self_assessment` 1.97, `fuel_duty` 0.95, `total_hmrc` 31.61, `total_current` 41.20. Eleven lines are `outturn`. PAYE and self assessment stay forecast because the real PAYE 280.5 plus self assessment 54.1 exceeds income tax 329.4 by the table's other-income-tax component of -5.2bn, which would break the parts-of-parent rule. These five are flagged for research (`project/brief-suggestions.md`).

## The move on each failure axis (run 8 / rebased, same seeds and paths, so every difference is the pack)
Reference (x 10, N1, 10,000 paths): political failure **16.5 to 15.8%** (a), **1.2 to 1.0%** (b); fund failure (paths with a government draw) 0.98 to 0.90% (a), 0.07 to 0.07% (b); peak claim median 0.42 to 0.38% of GDP (a), 0.04 to 0.04% (b); six median 95 and 78 (unchanged), nine median 222 to 223 (a) and 195 (b); nine never finish 15.1 to 14.4% (a).

Across the 32 cases: **political failure falls in 27 of the 32 cases and rises in none** (the other five are equal, all at x 5) (a mean of 0.9 points, at most 2.0, at b x 20 N1 41.0 against 43.1 and at b x 20 N2 31.1 against 33.2); the six's median moves by 0 years in every case, the nine's by at most 1 year (b x 30 N3); the nine's never-finish share falls by at most 2.0 points (a x 30 constant 41.5 to 39.4). The direction is what a smaller base predicts: less to retire from, a smaller fund claim. Nothing reverses a reading of run 8: the order of x and of N is the same, the x 5 and x 10 cells stay near zero, and every x 20 and x 30 cell in (a) stays above 40%.

Peak claim moves in a few cells by more than rounding (a x 10 N3 0.29 to 0.20; b x 20 N2 0.82 to 0.51): the median of a heavy-tailed quantity over the few paths that draw at all.

| case | political fail % old / new | fund draw % old / new | peak claim median % GDP old / new | six median old / new | nine median old / new | nine never % old / new |
|---|---|---|---|---|---|---|
| a|10|N1 | 16.5 / 15.8 | 0.98 / 0.90 | 0.42 / 0.38 | 95 / 95 | 222 / 223 | 15.1 / 14.4 |
| a|10|N2 | 9.7 / 9.2 | 0.25 / 0.21 | 0.37 / 0.37 | 95 / 95 | 224 / 224 | 8.6 / 8.0 |
| a|10|N3 | 5.9 / 5.5 | 0.11 / 0.10 | 0.29 / 0.20 | 95 / 95 | 225 / 225 | 5.1 / 4.6 |
| a|10|constant | 4.2 / 4.0 | 0.00 / 0.00 | - / - | 95 / 95 | 225 / 225 | 4.3 / 4.0 |
| a|20|N1 | 64.1 / 62.8 | 16.87 / 16.16 | 0.73 / 0.71 | 54 / 54 | 114 / 114 | 48.3 / 47.0 |
| a|20|N2 | 52.6 / 51.0 | 9.55 / 9.16 | 0.64 / 0.62 | 54 / 54 | 115 / 116 | 36.7 / 35.1 |
| a|20|N3 | 42.2 / 40.6 | 5.98 / 5.58 | 0.52 / 0.52 | 54 / 54 | 117 / 117 | 26.4 / 25.0 |
| a|20|constant | 42.3 / 40.8 | 0.08 / 0.08 | 1.55 / 1.55 | 53 / 53 | 117 / 117 | 26.0 / 24.4 |
| a|30|N1 | 84.0 / 83.0 | 29.34 / 28.80 | 0.98 / 0.97 | 41 / 41 | 79 / 79 | 62.4 / 60.7 |
| a|30|N2 | 76.4 / 75.0 | 20.25 / 19.71 | 0.86 / 0.84 | 41 / 41 | 81 / 81 | 50.9 / 49.1 |
| a|30|N3 | 67.7 / 66.2 | 14.48 / 14.04 | 0.71 / 0.71 | 41 / 41 | 82 / 82 | 39.8 / 38.0 |
| a|30|constant | 69.9 / 68.3 | 0.28 / 0.22 | 1.85 / 1.83 | 40 / 40 | 81 / 82 | 41.5 / 39.4 |
| a|5|N1 | 1.5 / 1.4 | 0.01 / 0.01 | 0.04 / 0.04 | 175 / 175 | - / - | 100.0 / 100.0 |
| a|5|N2 | 1.0 / 1.0 | 0.00 / 0.00 | - / - | 175 / 175 | - / - | 100.0 / 100.0 |
| a|5|N3 | 0.9 / 0.9 | 0.00 / 0.00 | - / - | 175 / 175 | - / - | 100.0 / 100.0 |
| a|5|constant | 0.0 / 0.0 | 0.00 / 0.00 | - / - | 174 / 174 | - / - | 100.0 / 100.0 |
| b|10|N1 | 1.2 / 1.0 | 0.07 / 0.07 | 0.04 / 0.04 | 78 / 78 | 195 / 195 | 0.0 / 0.0 |
| b|10|N2 | 0.8 / 0.7 | 0.03 / 0.03 | 0.03 / 0.03 | 78 / 78 | 194 / 194 | 0.0 / 0.0 |
| b|10|N3 | 0.6 / 0.5 | 0.02 / 0.02 | 0.03 / 0.03 | 78 / 78 | 194 / 194 | 0.0 / 0.0 |
| b|10|constant | 0.1 / 0.1 | 0.00 / 0.00 | - / - | 78 / 78 | 194 / 194 | 0.0 / 0.0 |
| b|20|N1 | 43.1 / 41.0 | 0.35 / 0.31 | 0.82 / 0.79 | 45 / 45 | 103 / 103 | 3.7 / 3.0 |
| b|20|N2 | 33.2 / 31.1 | 0.13 / 0.10 | 0.82 / 0.51 | 45 / 45 | 103 / 103 | 1.4 / 1.0 |
| b|20|N3 | 25.0 / 23.3 | 0.02 / 0.02 | 0.03 / 0.03 | 45 / 45 | 102 / 102 | 0.4 / 0.3 |
| b|20|constant | 24.2 / 22.3 | 0.00 / 0.00 | - / - | 44 / 44 | 102 / 102 | 0.6 / 0.4 |
| b|30|N1 | 71.1 / 69.4 | 2.13 / 2.00 | 0.75 / 0.73 | 34 / 34 | 77 / 77 | 10.1 / 8.8 |
| b|30|N2 | 62.1 / 60.4 | 1.19 / 1.10 | 0.66 / 0.69 | 34 / 34 | 76 / 75 | 5.2 / 4.4 |
| b|30|N3 | 53.8 / 52.1 | 0.63 / 0.50 | 0.89 / 0.90 | 34 / 34 | 75 / 74 | 2.3 / 1.9 |
| b|30|constant | 54.6 / 52.8 | 0.03 / 0.03 | 1.67 / 1.67 | 33 / 33 | 74 / 74 | 3.6 / 2.9 |
| b|5|N1 | 0.3 / 0.3 | 0.07 / 0.07 | 0.04 / 0.04 | 147 / 147 | - / - | 100.0 / 100.0 |
| b|5|N2 | 0.3 / 0.3 | 0.03 / 0.03 | 0.03 / 0.03 | 147 / 147 | - / - | 100.0 / 100.0 |
| b|5|N3 | 0.3 / 0.3 | 0.02 / 0.02 | 0.03 / 0.03 | 147 / 147 | - / - | 100.0 / 100.0 |
| b|5|constant | 0.0 / 0.0 | 0.00 / 0.00 | - / - | 147 / 147 | - / - | 100.0 / 100.0 |

`-` is a case where fewer than half of the paths finish or none draws (no median).

## Sensitivity (labelled, not a pack change): the outstanding forecast lines against the real series
Two notes found differences between the pack's forecast lines and the October 2026 EFO. Neither changes the pack or this run; they size what a later rebase of those lines could move.
- **OA-20261213-01** (supersedes OA-20261212-18; repository commit 749646d; read 2026-12-13). The six outturn lines reproduce Table A.5 to rounding (income tax 329.3, NICs 204.4, VAT 180.3, CT 98.3, CGT 24.3, IHT 8.5 £bn over £3,070bn). The three forecast lines do not: PAYE pack 271.08 against 280.5 (+9.42 £bn, +0.31% of GDP), self assessment 60.48 against 54.1 (-6.38, -0.21%), fuel duties 29.17 against 24.6 (-4.57, -0.15%). PAYE and self assessment together are +3.04 £bn (+0.10% of GDP). The note's two aggregates are **not like-for-like** (pack `total_hmrc` 970.43 against National Accounts taxes 1,105; `total_current` 1,264.84 against current receipts 1,231) and are not read as forecast errors. Whether Table A.5 is gross or net of tax credits is not stated there, and the pack has no field for it; the November 2026 databank workbook was not opened by the author of the note.
- **OA-20261212-10** (on main): the workbook's 2025-26 forecast column does not match the old register values (PAYE 8.83 resembles 2024-25; NICs 6.5238 against 6.53; VAT 6.156 against 6.22; CT 3.548 against 3.37; the Table 5 National Accounts basis differs). This supports the research flag on the five forecast lines; it is not a measurement of them.
- **Size of the exposure.** The forecast lines that remain feed the `six of phase 1` only through the parts that the register keeps as forecast; I did not re-run with them replaced, so **no effect on a failure axis is claimed**. The comparison above (31.46 to 30.958, a -0.5 point move of the base) moved political failure by about 0.9 points on average; a change of the same order or smaller (the PAYE and self assessment gap is 0.1% of GDP, fuel duty 0.15%) would be expected to move the axes by less, but that is arithmetic by proportion, not a result.

## Confirmations the guru gave (2026-12-13), stated for the change report
The six's basis is National Accounts 7.701 (cash 8.110 named). The legacy digest recapture (`test_legacy_digest.py --capture`, run once locally under the brief's re-pin instruction) and the two edited tests (`test_fund_cap[replace]` threshold 0.9 to 0.6; `test_runner` tornado reads I-D5a at the short horizon) are confirmed by the guru. The mixed bases stand and are listed above.

## Not done here
The dashboard Comparator view and the paired comparator on the new pack are not part of 389c. The chunk-2000 identity pair was not run. No setting is chosen.
