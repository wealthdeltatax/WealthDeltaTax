# 539c S1: where a path's decision reads across paths

Found by searching `model/model_v3/core/` and `runner/` for means, medians, quantiles and sorts, then reading each hit; study use by the drivers that name the lever and by the `target` column of the stored rows. Line numbers at main 6532073. Checked again 2026-12-31 at main 329f3dd: the four files are unchanged, and the newer model code adds no read across paths that a search of its added lines finds.

## In the model: four
| # | where | what is read across paths | later years too | on when | studies |
|---|---|---|---|---|---|
| 1 | `core/council_policy.py:86-87` (`see`) | median of the year's return and of GDP growth; the last k = 3 such gaps give p in the T2 goal | no | `council_target` form T2 (default off) | 478c, 484c, 486c, 487c, 488c, 489c, 495c, 496c, 498c, 499c, 500c, 503c, 505c, 506c (through 478c), 507c, 510c, 511c; 508c, 537c and 540c (timing runs on 508c cells), 549c, 554c |
| 2 | `core/fund_gap.py:36,41` (`rates`), read by the `fund_cap_gap` hook and `BreakEven` | the same two medians, for p | no | `fund_cap_gap` or `gate_basis break_even` (default off) | 450c, 456c, 487c |
| 3 | `core/fund_size.py:45-48` (`stress`), read by the `fund_size_rule` hook and the ring-fence (`core/architecture.py:63`) | a quantile over paths of the fund's loss and of refund claims over the next h years, and the two medians | **yes** | `fund_size_rule` or `ringfence` (default off) | 426c, 431c, 436c, 450c, 456c |
| 4 | `core/architecture.py:66` | one median of GDP growth over all paths **and all years**, for the gate's spread | **yes** | `sustain_gate` (default off) | 431c, 436c, 450c, 456c, 487c |

Only read 1 is in the recommended cells. Held constant, it leaves no other dependence between paths in the two cells tried by 538c.

## Not a decision that reads other paths
- `core/record.py`, the tables and the drivers' own summaries: figures taken after the walk.
- Means over households (`core/burden.py`, `core/support.py`, `runner/line_*.py`) and over years of one path (`core/replacement.py:313`, `core/fund_gap.py:59-60`).
- Draws keyed by the path (`core/scenarios.py`, resampled history) and constants from the pack (`runner/runner.py:161`).
- `runner/flow_switches.py` `gdp`: draws shaped to the whole run, so slicing may not reproduce them; it is a draw, not a read. Not tested.

## The driver (`run.py`)
488c's recommended cells (37 scenarios, 3 seeds of 1,000 paths) three ways, read 1 patched in memory: `now`; `own` (the path's own r - g, same 3 years); `fixed` (register mean return 4.74% less the run's central GDP growth, one figure for every scenario, so in the 3.5% and 5.5% cells the council is wrong about the return).

`--check` (8 paths, 100 years, 2 cells, under 2 minutes): the patch given the model's own p equals the model in all 30 per-path columns. Columns differing between 8 paths and 4 + 4:

| cell | now | own | fixed |
|---|---|---|---|
| W0-a-r3.5-l3 | 8 | 0 | 0 |
| res10-a-r4.74 | 15 | 0 | 0 |

**So with `own` or `fixed`, runs of fewer paths add up.** 8 paths say nothing about how far the figures move; that is S2.

## For S2
- 13 runner-hours (*est.*: 333 cell-seeds at 488c's 141 s), 48 jobs, after 508c's runs.
- **`now` reproduces the stored cells: met** (run 52943605513, commit 5e9c95da; `reproduce.py`; 2 scenarios x 3 seeds of 1,000 paths). Against 508c's control rows all 358 shared columns are equal, cost columns left out. Against 488c's rows 37 differ: 36 funding columns (M1, M1c and their `_own` forms; 497c's change to the short reserve, as 508c's report found) and one payment percentile by 0.000003. So S2 compares with 508c.
- Which way to recommend waits for the figures. Both `own` and `fixed` are things a council could see; `now` is not. `own` rests on three years of one path, so expect p to reach its 1% floor often: S2 should report how often.
