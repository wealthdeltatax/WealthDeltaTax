# 489c: the council design, Run 5 (the tails)

Run 51540750982, 60 of 60 jobs, no unsettled path, every walk stepped, short reserve 1.46% flat; 2.3 runner-hours in the cells (3.0 in job time, setup included). Policy: Fast with T2, council runway band 40 to 80 (author, 2026-12-24). Each scenario: ten seeds of 1,000 paths. Rows: `rows.csv` (sha256 dadfb92776f407c5ee573d2fac1e2406e0252da5776d245929bfa9cdce8ea1c1), `series.csv.gz`; tables: `tables.md`. The job files were read from the job logs, each with its sha256. These are model results under named scenarios: the bounds are about this model's paths, not the world.

## The breach bound

Tier 2 (S and L cannot pay), 95% one-sided upper limit on the share of paths. Short: replacement shortfall over 0.5% of GDP in some year.

| scenario | tier 2 | short >0.5% GDP | tier 1 | unfinished at 300, paths of 10,000 |
|---|---|---|---|---|
| X2-y30-a | 11 of 10,000 (at most 0.182%) | 19 of 10,000 (at most 0.279%) | 39.8% | 5 |
| X5-y30-a | 4 of 10,000 (at most 0.092%) | 6 of 10,000 (at most 0.118%) | 72.5% | 690 |
| X1-1929-y5-a | 0 of 10,000 (at most 0.030%) | 26 of 10,000 (at most 0.361%) | 26.7% | 3 |
| res10-a-r5.5 | 0 of 10,000 (at most 0.030%) | 1 of 10,000 (at most 0.047%) | 65.4% | 0 |
| res10-a-r4.74 | 0 of 10,000 (at most 0.030%) | 0 of 10,000 (at most 0.030%) | 63.5% | 1 |
| res10-a-r3.5 | 0 of 10,000 (at most 0.030%) | 0 of 10,000 (at most 0.030%) | 56.8% | 163 |

- **Worst breach share: X2-y30-a, at most 0.18%.** Worst shortfall share: X1-1929-y5-a, at most 0.36%.
- **X5-y30-a has tier 2 paths that 488c did not show** (0 of 3,000 there; all 4 are in the seven new seeds).
- **Tier 1 is common:** in 27 to 73% of paths L pays a refund in some year with nothing left unpaid. design.md section 1 calls tier 1 a design failure; it is not the breach.
- The seven new seeds alone (7,000 paths, not used to choose the scenarios) agree: `tables.md`.
- When a path is short it is usually short by over 2% of GDP as well (X2: 18 of 19).

## Scenario choice

The first five are the worst of 488c's 37 for this policy by the author's order (tier 2, then tier 1, then short >0.5%; `run.py`, `worst()`). `X1-1929-y5-a` was added (author, 2026-12-24): it had 488c's most paths short, and it is the worst here on that measure. The other 31 scenarios were not run at 10,000 paths, so these bounds do not cover them.

## Checks on the run

- The 18 cell-seeds shared with 488c equal its rows in every shared column except the cost columns (`tables.py`, `reproduces()`).
- The cells, the short-reserve wrap and the stepped record are 488c's (`results/488c-confirmation/run.py:72-137`), loaded by `run.py`; tier 1 and tier 2 are defined at `model/model_v3/core/record.py:30-32`; the bound is `tables.py`, `upper()`.
- Run 51539655664 failed in all 50 jobs at startup (the loaded 488c driver was not registered for `--fresh`); fixed in f6b7784, no numbers from it.
