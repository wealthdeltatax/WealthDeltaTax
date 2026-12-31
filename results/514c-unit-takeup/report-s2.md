# 514c S2: what a unit is worth, and what each lever costs

Run 53048672188 (brief 514c, commit fa82ae84, branch code/514-study): 508c's end-point central arm on the two central scenarios with 554c's defaults (5% loan, lower-of cap), 3 seeds, 126 of 126 cell-seeds, none unsettled. Rows: `rows.csv`; all cells: `tables.md`. Figures are means over seeds. Model results under named scenarios, not forecasts. Take-up is an input; the model cannot say how many holders would take units.

**Levers as run.** The author set no sizes, so the smoke entries' values were used: redemption cap 10% of vested units a year, closed when the year's return is below -10%; dividend 2% of unit value a year; premium 5% when a unit pays a bill; return-only price; vesting 0 or 10 years (base 5).

**Value.** v = what 1 pound of refund taken in units is worth at the end of the holding, over what the same pound grows to at the path's market return. Cash is 1. "At least 1" is the author's test, on the certainty equivalent. Grid: issue years 1, 10, 30; held 5, 10, 20; CRRA 0, 2, 5; five cash-need cases; both scenarios; half of refunds in units.

## Value to the holder
| cells with value at least 1 | of | base | cap | dividend | premium | return | vest0 | vest10 |
|---|---|---|---|---|---|---|---|---|
| all | 270 | 149 | 147 | 167 | 149 | 48 | 215 | 104 |
| no cash need | 54 | 43 | 42 | 46 | 43 | 48 | 43 | 43 |
| need 10% a year, loses 25% | 54 | 28 | 28 | 32 | 28 | 0 | 43 | 18 |
| need 25% a year, loses 25% | 54 | 11 | 11 | 14 | 11 | 0 | 43 | 4 |
| CRRA 0 | 90 | 74 | 74 | 78 | 74 | 16 | 80 | 56 |
| CRRA 2 | 90 | 51 | 51 | 62 | 51 | 16 | 75 | 32 |
| CRRA 5 | 90 | 24 | 22 | 27 | 24 | 16 | 60 | 16 |
| held 5 years | 90 | 37 | 35 | 40 | 37 | 18 | 60 | 22 |
| held 20 years | 90 | 59 | 59 | 64 | 59 | 15 | 80 | 49 |

- Base: a unit passes in about half the grid. It fails when held 5 years from year 1 (about 0.7 to 0.76) and mostly passes at longer holdings without a cash need.
- **The gain above cash comes from receipts lifting the price.** With the return-only price the value is 1.00 with no cash need and below 1 with any, because the fund earns the market return on these paths.
- Vesting matters most to a holder who may need cash: with none, more cells pass than under any other lever; with 10 years, fewer.
- The dividend adds passing cells. The premium raises the value of paying a bill with a unit by 5%, which does not change the redemption value.

## Cost to the fund
| measure | scenario | base | cap | dividend | premium | return | vest0 | vest10 |
|---|---|---|---|---|---|---|---|---|
| tier 1 paths, %, no refunds in units | W0-a | 32.8 | 32.9 | 32.8 | 32.9 | 32.9 | 31.3 | 33 |
| tier 1 paths, %, no refunds in units | W0-b | 0.267 | 0.267 | 0.4 | 0.267 | 0.267 | 0.533 | 0.267 |
| tier 1 paths, %, half | W0-a | 16.6 | 17 | 16.3 | 16.7 | 16.6 | 12.7 | 17.1 |
| tier 1 paths, %, half | W0-b | 0 | 0 | 0.0333 | 0 | 0 | 0.0333 | 0 |
| tier 1 paths, %, all | W0-a | 0 | 0.0333 | 0 | 0 | 0.0667 | 0 | 0.0333 |
| tier 1 paths, %, all | W0-b | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| management failure paths, %, half | W0-a | 0.2 | 0.2 | 0.2 | 0.2 | 0.533 | 0.2 | 0.167 |
| management failure paths, %, half | W0-b | 0.2 | 0.2 | 0.2 | 0.2 | 0.333 | 0.267 | 0.2 |
| management failure paths, %, all | W0-a | 0.2 | 0.167 | 0.2 | 0.2 | 7.4 | 0.2 | 0.167 |
| management failure paths, %, all | W0-b | 0.2 | 0.2 | 0.2 | 0.2 | 0.967 | 0.233 | 0.2 |
| state share of units at its low, median, half | W0-a | 0.959 | 0.957 | 0.959 | 0.959 | 0.714 | 0.983 | 0.957 |
| state share of units at its low, median, half | W0-b | 0.983 | 0.983 | 0.983 | 0.983 | 0.793 | 0.994 | 0.982 |
| state share of units at its low, 95th bad path, all | W0-a | 0.708 | 0.705 | 0.708 | 0.708 | 0.0019 | 0.871 | 0.705 |
| state share of units at its low, 95th bad path, all | W0-b | 0.848 | 0.848 | 0.848 | 0.849 | 0.345 | 0.928 | 0.848 |
| retirement year, median, half | W0-a | 84 | 84 | 84 | 84 | 84.3 | 83.3 | 84.3 |
| retirement year, median, half | W0-b | 65.7 | 65.7 | 65.7 | 65.7 | 65.7 | 65.7 | 65.7 |
| receipts, % of GDP, years 1 to 30, half | W0-a | 4.14 | 4.14 | 4.14 | 4.14 | 4.14 | 4.16 | 4.14 |
| receipts, % of GDP, years 1 to 30, half | W0-b | 5.94 | 5.94 | 5.94 | 5.94 | 5.94 | 5.95 | 5.94 |

- **Return-only price with all refunds in units:** the state runs out of units on more paths (management failure about 7% on W0-a, 1% on W0-b, against 0.2%), and its share of units falls much further.
- Cap, dividend and premium at these sizes move the fund measures shown very little.
- Vesting 0 lowers tier 1 paths on W0-a at half take-up (16.6 to about 12.7%).

## What cannot be stated
- **The cap's cost to a holder.** A holder free to redeem could also wait, so the value under the cap is taken as no more than the free value. Waiting usually gains here, so the measure barely moves. It does not price the loss of certainty to a holder who needs out at a set date.
- **Risk-averse cells touched by paths with no price.** About 0.1 to 0.3% of paths have no unit price in some year. Under CRRA 2 or 5 one such path at the end of the holding takes that seed's certainty equivalent to 0 (for example issue year 30, held 10). Read those cells as dominated by that tail, not as a typical loss.
- Deferred redemptions are not in v; no path had one. A holder who cannot redeem before vesting ends is represented only by the cash-need cases.

## Against 507c's starting figures
507c (area rule, older model) had tier 1 paths on W0-a at 27.6, 11.6 and 0% with none, half and all refunds in units. This run (end-point, today's defaults) has 32.8, 16.6 and 0%. The direction holds; the levels moved.

## Artifacts
- group 0: `d75f527decfc79a7c11bf737ff14e10fbac118ffde00ceb32044f35a389062fe`
- group 1: `e8e4b029d011bb16163be2da9ede7741e9b667f978c4a0a601fe55e2805e3f34`
- group 2: `92d034c92be8cf8570901d4034c3e4558173d9b5a7b6a9ae3f43259551a71e76`
- group 3: `179cdb7c7b29764b559ef173b779504706995f6727f22a7b59e69fae2b49ea05`
- group 4: `5aa4911db03d0fff8009001a0aff79a830a331ee886ac212a36100cf78d3f83b`
- group 5: `dfc4aa2a52f9e61b131b3bcdd3cb0e7f889a1a0910fdbf614b550e80dcd01ccc`
- group 6: `b2059a32404d233e6ee25f61db9928f1d3e8e57e7d804413fd400e15356f0841`
- group 7: `6dd1c5e98596a25171e62b1ef24037bc304eb4f2ce4edf2619c9e3e414c29254`
- group 8: `8611c9c182362306647e00abbce3d5a3ab652c51c77bcd3bf3d627276573312d`
- group 9: `d1fa0f0d815980967e5873ab943ffb137d222d0a5bf113edf7418c0743e6871d`
- group 10: `f42cf26b90a4d663a8cf1ae25f81e11d79e7cb87d9fafd83791d2e94f86ad511`
- group 11: `973340f97fd425c7f93f52a946c039d876afc59e5b8648856065c55eaff4037f`
- group 12: `b0bc0854d5730de5bbdd64bd6aa92041f98d479d2382dd674ea1d6c1a08f9ac7`
- group 13: `68b157e9da83c29473a646d866f5fcbe979ef8fc4425de38ae18aafa5d312ebf`
- group 14: `f9aa4c4e3877b5875025e7d5e55e36cb945ba39563550393eb277602ccb7f3ca`
- group 15: `9a16ed93f267a5b59a8773e86a73464cee1653a13b283768f1a6607edbe80e11`
- group 16: `962df1b864e8deb1f0c8b0296f8277f8c6678394780a238ba37f1991a90f152b`
- group 17: `deb00342be7e14bb4719db6afb5eb5853ff618f76e696e7a8c20344ac60a3bbc`
- group 18: `5159de344744734930ad91141dfa10bb4e5cc26f844dc2ca324aaaf82db0f377`
