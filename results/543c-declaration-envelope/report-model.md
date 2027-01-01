# 543c S2: the check in the household model

Run 53032524166 (commit 4b77688c): 48 cells, 3 seeds of 1,000 paths, 144 jobs, 0 failed. Tables: `model-tables.md`. Driver `model.py`.

## What was run
508c's two new arms (area, end-point) on the two centrals, with 554c's two lien levers. `declaration_check` is a new lever, off by default: each year a Route D figure is looked at with chance 2% x its age, and the chance that a look calls the auction rises with how far it is from the true value (S1c's three-body rule, margins 1 sigma at entry and 2 after, correlation 0.3). Sigma 0.10 and 0.30. Ratios are S1c's best: 1.15 at 0.10; 0.85 and 1.5 at 0.30. `entry` is the first holder only, `later` is from year 1 with an honest opening, `both` is both.

## Results (range over both rules and both centrals; against an honest holder under the same check)
| | declares high (1.15, 1.5) | declares low (0.85) |
|---|---|---|
| receipts years 1 to 30, points of GDP | +0.02 to +0.34 | -0.13 to -0.02 |
| net tax years 91 to 100, points of GDP | -0.35 to -0.00 | +0.00 to +0.11 |
| fund at year 100, points of GDP | -2.7 to +17.6 | -13.6 to +12.4 |
| median retirement year, years | -1.3 to +0.7 | 0 to +0.3 |
| tier 1 paths, points | -0.07 to +0.63 | -0.33 to +0.27 |
| short over 0.5% of GDP and fund failure, points | -0.10 to +0.17 | -0.10 to +0.07 |

- **The check on honest holders changes little:** receipts unchanged to 0.001 points, fund within 2.2 points, retirement year within 0.3. It does move bases: at sigma 0.10, 9,400 to 13,300 bn raised per path over 300 years, mostly stale figures catching up.
- **Declaring high raises early receipts and lowers late net tax.** The figure is taxed at each reset, and the check moves part of it back down with no refund.
- **The opening figure matters little here:** `both` less `later` (the opening figure's own effect) is small beside `later` against honest.
- **Declaring low moves receipts the other way, by less.**

## Read these with care
- Every holder resets every 5 years (`soft5`), so S1's holder who **declares once and holds** is not represented. The sign for the state here is not S1d's.
- `entry` is the first holder's figures, resets included, not the opening figure alone.
- A call is an expected share re-priced, not a drawn event: no memory, the holder misstates again at the next reset, no fee.
- One sigma for all of Route D; sigma is judgement from proxies and the 2% look rate has no source.
- The fund, retirement-year and tier differences are a few paths or less than a year; their signs differ between cells.
