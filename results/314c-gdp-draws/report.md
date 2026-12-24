# 314c: GDP draws in the council cells

Run 47998385202 (study, four stages, all green), brief 314c, commit 24124b50. Seeds 20261118 to 20261120, 200 paths each. Full tables: `tables.md` (check, study i); the 308c tables of each leg are in `run-47998385202/cmp_constant/` and `cmp_history/`.

## What the lever is
`gdp_draw: constant | history` is a switch of this study's driver, not of the model. `constant` passes the council's own GDP array (1.57% a year on every path). `history` passes the existing 146r draw (`gdp_paths=hist`): GDP growth with mean 1.57%, SD 2.68 points, lag-1 0.28, correlation 0.37 with the real return, Gaussian. The council cells call `core_run` directly and never reached that function; this is the first time they do. There is no wage draw: the pack has no wage series. Nothing under `model/` changed.

## Checks
- `constant` unchanged: the `cmp_constant` leg (308c rerun) matches the stored 308c run 47897900858 in every one of the 32 marks rows and all 688 cells.csv rows (0 differing fields; only the row order differs). The identities of 308c's spec section 2 hold to 0.0 in both legs.
- Mean GDP growth under `history`: 1.535, 1.558, 1.596% for the three seeds (se 0.02 to 0.04); 1.561% (se 0.013) on 1000 paths. Equal to 1.57% within sampling error.
- Correlation of a draw's GDP growth with its real return: 0.374, 0.368, 0.377 (1000 paths: 0.372). The sample's own is 0.367 (se 0.087, 117 years, 1896 to 2019). SD 2.66 to 2.68 points and lag-1 0.26 to 0.28 against 2.68 and 0.28.
- Under `history` 28% of path-years have negative GDP growth; the lowest is -9.7%.

## Study (i): the council base cell (fixed threshold)
| situation | GDP | six median | nine never | fund fail | political fail |
|---|---|---:|---:|---:|---:|
| a | constant | 46 | 94% | 33.8% | 26.8% |
| a | history | 45 | 93% | 30.8% | 22.8% |
| b | constant | 22 | 10% | 9.0% | 24.7% |
| b | history | 22 | 7% | 11.2% | 18.7% |

The nine's median time is 93 (a) and 49 (b) in both modes; the six's never-share is 2%/1% (a) and 0% (b). GDP noise moves the council's results by a few points, in both directions: political failure falls (a by 4, b by 6 points), fund failure falls in a and rises in b. The refund promise is broken on the same share of paths as the fund fails (30.8% a, 11.2% b under `history`). The 310c severity (`refund_total`, over failing paths) has median 0.00 in all four rows; the maximum rises from 6.4 to 22.4 (a) and from 0.02 to 15.6 (b) under `history`: the worst single path is much worse when GDP can fall. The per-path severity lines were not printed, so this is all the run gives.

## Study (ii): the 308c comparator under `history`
Nine taxes, R2, scenario none, fixed threshold (share of paths with any gap year / with a run over 10 years / P90 largest gap, pp of GDP):
| situation | system | constant | history |
|---|---|---|---|
| a | WDT | 78% / 45% / 14.7 | 75% / 40% / 14.4 |
| a | current | 79% / 44% / 3.4 | 75% / 39% / 3.1 |
| b | WDT | 36% / 4.5% / 23.6 | 31% / 5.2% / 21.8 |
| b | current | 16% / 0.0% / 0.2 | 17% / 0.3% / 0.25 |

Under the shocks and the unfunded-pace scenarios the picture is the same, with two exceptions, both in the WDT's disfavour. Under A3 (wealth growth 0.5% for forty years) the run over 10 years rises in situation a from 63% to 68% for the WDT but falls from 71% to 63% for the current system; in situation b from 47% to 71% (WDT) against 4% to 16% (current), the P90 largest gap 11.0 to 17.7 against 0.5 to 1.9. Under A1 in situation a the WDT's P90 rises from 12.7 to 14.8 while the current system's is flat (4.4 to 4.3).

## How the 308c verdict changes
It does not. 308c's finding was that the WDT is worse than the current system in situation b and in the tails of situation a, and no worse in the body of situation a. Under a GDP that moves, the current system's risk is not larger than 308c showed: in situation a its gap shares fall (79% to 75%) and in situation b they rise by one or two points from a low base (16% to 17%). The WDT stays worse in b (31% against 17%), and under A3 the gap widens. The hypothesis that the constant GDP understated the current system's exposure is not supported at this level; the WDT's tail disadvantage under A1 and A3 grows, not shrinks. The result is a sensitivity of a comparator, not a forecast; the GDP draw has the pack's moments only (no fitted model, no wage series).
