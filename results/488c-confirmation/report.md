# 488c: the council design, run 4 (the confirmation)

Run 51456549465, 48 of 48 jobs, 333 cell-seeds (3 policies, 37 scenarios, 3 seeds of 1,000 paths), no unsettled path, 12.8 runner-hours against the design's 54. Every walk was stepped; every row ran with the short reserve at 1.46% flat. Rows: `rows.csv` (sha256 336a70cb9431351ffb05a6544b732e5fef0ba230dfb3e5600b6f223eb08f02b4), `series.csv.gz`; tables: `tables.md` (`tables.py`). The job files were read from the job logs (`project/tools/decode_read.py`), each with its sha256; the artifacts, named `488c-cells-<job>-51456549465`, were not downloaded. These are model results under named scenarios, not forecasts.

## Frontier (the author chooses)

Worst over all scenarios of a situation (a: 21, b: 16), column by column.

| policy | short >0.5% GDP %, a / b | tier 2 %, a / b | unfinished %, a / b | retired P50, a / b | fund y100 smallest, % GDP, a / b |
|---|---|---|---|---|---|
| Fast T2 | 4.67 / 5.63 | 0.13 / 0.03 | 6.2 / 0 | 163 / 113 | 573 / 825 |
| **Fast T2, band 40 to 80** | 0.37 / 0.10 | 0.13 / 0 of 3,000 | 6.2 / 0 | 163 / 113 | 573 / 826 |
| **Light-75 T2** | 0.37 / 0.57 | 0 of 3,000 / 0 of 3,000 | 24.1 / 0.5 | 239 / 172 | 573 / 840 |

- **The band confirms.** On three seeds and all 37 scenarios, the 40 to 80 runway band cuts the paths short of Fast T2 in every scenario, with the median retirement year within one year and unfinished shares within 0.1 point. Fast T2 at its old band has nothing to offer over it.
- **Light-75 T2 buys little here.** Against the banded Fast it retires about 55 to 75 years later at the median and leaves four times as much unfinished in the worst a scenario. It has no tier 2 path (the banded Fast has 0.13% at worst in a) and a larger fund in the central scenarios (y100 1,752 against 1,367 % of GDP in a). It is not short less often across the board.
- Recommendation: Fast T2 with the band at 40 to 80. Keep Light-75 T2 only if the last tier 2 paths and the larger central fund are worth the slower retirement.

Tier 1 (L pays a refund, nothing unpaid) is high in every policy in some a scenarios (73% at worst, X5-y30-a; 56 to 65% in resampled history with ten-year blocks). The policies differ little on it.

## The short reserve is in the funding mix twice

The model's M1c credits the whole fund with the long fund's return (`model/model_v3/core/revenue.py:574`), though S earns 1.46% (`core/waterfall.py:234`). M1c and M1 are therefore overstated by `s_gap`: in a central, 0.6% of GDP a year over years 1 to 30 and 1.3 over years 31 to 100 (b: 0.9 and 2.3). `tables.md` prints M1c_own and M1_own, the figures less the gap; `rows.csv` holds both. 495c's funding figures are affected the same way. Not fixed here (no model change); for the guru.

## Read with care

- **Realised over legislated receipts** (`cash_over_assessed`): cash includes death and heir settlements that `assessed` may not, so it is above 1 in some windows and far below in others. It is a baseline for run 13 to difference, not a compliance rate.
- **Release and relief (493c).** The relief here is read from the fund's stock flows (M1c), not from `waterfall_view`'s `R`. `core/record.py:131` counts `release_cut` among the cuts.
- **Burden pair** figures are cumulative over a window, not yearly (473c). The income-equivalent figure of the window ending at year 300 is one year short.
- **Untaxed wealth** does not feel a stress on class gains (X3).
- **Scenarios.** design.md names a count of 36, not a list; the 37 here are this brief's choice (`run.py`, `scenarios()`).
- **Cap binding** (461c R8, `unpaid_B`) is not measured: the model carries it as a lien (balance in `rows.csv`).

## Not in this run

The tolerant zone and the declaration haircut arm (478c) for the recommended policies, after the author chooses. The 10,000-path tail runs (design.md R5) are not this brief.
