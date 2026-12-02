# Provisional results dashboard (228c, v2 230c)

`index.html` is one self-contained page (HTML, CSS, JS, inline SVG; no network, no library). `python -I results/dashboard/build.py FOLDER [--commit C]` writes its data between the `DATA` markers; same input, same bytes. Built from `results/screening/`: 448 household points, commit `a9fc1a7`, seed 20261118, 200 paths. Glossary source: `glossary.json` (the builder fails when a required term, or a term the page names with `G('term')`, has no entry).

## v2 changes (230c)
- **Household arm only.** No legacy point, label or legend in any view or in the embedded data (a test checks the page text); the builder skips legacy files. Page size 9.5 MB before, 8.3 MB after the legacy arm went (it made up more than half), because the page now also carries M1a to M1c, the fund readout, the corrected coverage and the tax heads (medians only). The header says the household arm is approximate (216c).
- **Glossary.** 37 entries (name, definition, reference). Every listed term on the page gets a dotted underline and a hover or keyboard-focus note; extra-cut cases read "E0 · no extra cut", "E1 · all surplus (limit case)", and so on. The Glossary button opens a searchable side panel that pushes the page left (it does not cover the chart) and closes with Escape. Screenshots: `hover_*.png`, `glossary_*.png`.
- **Fund balance tab.** S, L and S plus L over 100 years, percent of GDP or real pounds (median GDP of each year), the median fill year and the median start of cuts marked, and a readout at years 10, 25, 50, 100 with the change from year 50 to 100 and the share of paths higher at year 100 than at 50 (five full-path points only; other points say so). S plus L is the sum of the two medians except on the five full-path points, where the readout percentiles come from the paths.
- **Revenue tab.** M1 with its band and its parts M1a, M1b, M1c; D against relief; refunds due, paid and unpaid.
- **Refund coverage and Tax mix tabs.** 231c and 233c landed on `main` while this brief was open, so both tabs are live on all 448 points. They stay placeholders ("needs the series from 231c and 233c") for a folder without the files; a test copy with invented series switches both on. Coverage reads `cover_S_fix` and `cover_SL_fix` from the `_series3` files: 233c found that the 231c `cover_S` is really (S + L) over refunds due and `cover_SL` is wrong, so the builder ignores those two. Tax mix stacks the median of each `tax_*_pct_gdp` head (positive above zero, negative below), the seven largest by size and the rest as `other`; the line is the total.

## Fund view check, x5 n3 E0 p0.75 o20 (page readout equals the saved series)
| Balance | Year 10 | 25 | 50 | 100 |
|---|---|---|---|---|
| S median (p10 to p90), % of GDP | 68.8 (44.0 to 109) | 122 (39.6 to 256) | 80.8 (10.6 to 532) | 16.1 (10.9 to 1710) |
| L | 48.1 (27.9 to 81.1) | 101 (25.1 to 231) | 64.5 (0 to 511) | 0 (0 to 1650) |
| S plus L (paths) | 117 (71.2 to 190) | 223 (64.6 to 487) | 147 (10.6 to 1040) | 16.1 (10.9 to 3360) |

Median change year 50 to 100: S -64.7, L -64.5, S plus L -131. Share of the 200 paths higher at year 100 than at year 50: S 49%, L 26%, S plus L 48%. The median falls while the p90 rises: the paths split. **P6 cross-check:** P6 (fund assets over GDP at years 10, 25, 50, 100) is not saved as a sweep measure in `results/screening/`, so there is no sweep value to compare with; the check is the page against the series file (above), and S plus L at the years is the P6 reading.

## Coverage and tax mix check, same point (page equals the saved series)
Coverage S median at years 10, 50, 100: 18.3, 21.2, 19.6 years; S plus L: 52.8, 144, 52.5 (equal to the 233c report: 18.3, 34.4 (year 25, not on the thinned grid), 21.2, 19.6 and 52.8, 224, 144, 52.5). Total tax over GDP median 41.3, 41.4, 37.0; wealth tax head 1.14, 0.696, 4.64 (equals M1a).

## Revenue view check, same point (page equals the saved series, medians then p10 to p90 at year 10, 25, 50, 100)
M1: 0.132, 0.252, 0.173, -4.16 (year 100 p10 -7.93, p90 3.40). M1a: 1.14, 0.821, 0.696, 4.64. M1b: 2.82 at all four. M1c: -2.08, 4.40, 5.65, -1.68. Percent of GDP.

## Decisions and limits
- Page ids are stage plus family plus key (a key repeats between stage 1 and a stage 2 family).
- Political success has no p10 to p90 band: the data holds only a share.
- Series thinned to years 2, 4, ..., 100 and to 3 significant digits; the readout years are taken unthinned.
- Pounds on the fund view use the median GDP of each year (percentiles of the product need the paths).
- The effect view prints the largest change across n, p and o; n moves household fund failure at x=5, E0 (1% to 0.5% at n=5).
- Nothing timed, so no ledger entry.
