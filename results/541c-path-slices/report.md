# 541c: can a study cell be split across a runner's cores?

**So far (S1, small sizes): yes for the numbers. The speed and memory are not measured, so there is no go or no-go yet.** 508c's cells at `2828ece3`, seed 20261118, agent's session.

## The early check
r and gdp worked out from the draws (`common.from_draws`, no walk) equal what `council_policy.Policy.see` receives, bit for bit, in all 120 years at 12 paths: central, resampled history, W4, and X1 to X5 (`early.py`). The first try failed for the 3.5% cells (W4, X5): run 10 adds the cell's mean return shift in its own wrapper round `waterfall_fund`.

## What crosses paths
### (a) During the walk
| read | where | treatment in a split | in 488c's and 508c's cells |
|---|---|---|---|
| median return and GDP growth of the year (T2 goal) | `council_policy.see` | worked out from the draws | yes |
| the same medians | `core/fund_gap.py` (`fund_cap_gap`, `gate_basis break_even`) | the same two series would serve; **refuse** until tested | no |
| quantiles over paths, years ahead | `core/fund_size.py` (`fund_size_rule`, `ringfence`) | **refuse** | no |
| median GDP growth over all paths and years | `core/architecture.py` (`sustain_gate`) | **refuse** (could be worked out; not tried) | no |
| draws shaped to the whole run | `flow_switches` `gdp_paths` | **refuse** | no |
| return that depends on fund size | `return_size_effect` | **refuse**: not known before the walk | no |
| safe-asset share `I-D14f` above 0 | the fund's return | **refuse**: not worked out here | no |
| a loop that stops when no path's level moves | `runner.core_run`, `_controlled`, without `council_stepping` or with threshold `triggered` | **refuse**: `passes` would be the slice's | no (the cells step) |

The list of reads is 539c's search (`results/539c-council-reads/reads.md`) plus the pass loops; levers marked "no" were read in the code, not run. The batched walk (up to 150 paths) walks one slice's phases together and reads nothing across paths; the cells here step the fund and walk unbatched, so it was not exercised.
### (b) After the walk
Every row and series statistic (means, percentiles, shares of paths) is taken over paths. All are **gathered and computed once**: the walk's arrays are joined on the path axis (or the line axis, lines being path-major) and the existing code runs on them. Nothing else differs between slices: the join flagged no place in any cell below.

## The prototype
`split.py`: the parent works r and gdp out from the whole draw and saves them; each slice process walks `run_cell` on its own paths with `see` handed the whole series; the parent walks slice 0, loads the others' arrays from files (`merge.py`) and lets the engine make row and series. Patched in memory; nothing under `model/` or a merged driver changes.

`check.py`, every column of rows and series but the three cost ones:
| cells | paths, slices, years | result |
|---|---|---|
| central, W4, res10, X1 to X5, end-point, control, declaration (`decl2-h20`), coupled levy, quarter levy, annual Route D | 12 as 5 + 7, 120 | identical, 14 of 14 |
| central, X5, declaration, control | 24 as 3 + 5 + 7 + 9, 300 | identical, 4 of 4 |

Negative control (central, 5 + 7, no handover): 151 row columns and 111 series columns differ.

## Open for S2 (points 3 to 5)
- **Slice sizes.** `merge.py` finds the path axis by the slices having different sizes. Equal slices (250 each) need a named axis for each place, or sizes such as 248 to 252.
- **Memory is the risk.** Four slices walk side by side, then the parent holds the joined whole. Joining writes out the zero death records that 540c leaves untouched, and unpickling holds a second copy for a moment. Measure first; write the slices' arrays as files read in place if it does not fit.
- **Serial part:** setting up and drawing before the walk, the join, and the statistics. Not timed: at 12 paths it says nothing.
- Not run: 1,000 paths; an end-point W4; levers outside these cells.
