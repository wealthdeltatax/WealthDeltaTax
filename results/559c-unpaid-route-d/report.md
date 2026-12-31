# 559c: the unpaid Route D balance

**Answer.** It is a fault, confined to the default `route_d_timing annual`. Route D bills add up, in cash, from one death to the next. At death and at the horizon `settle_D` takes Route D units for them and nothing else; what the units cannot pay goes to `unpaid_D` and is never collected, although in every such case the same family's pension could pay it in full. WDT 3.10 takes the tax from the estate, and 4.9 makes tax a pension cannot pay a lien. Every other route's excess already goes to the pension lien (`_cap`, 133c). 508c found the same cause (`project/progress/done/508c.md`).

**Reproduced** on main (738f32d2) with `run.py`: 550c's representative household, 40 market paths, year 100.

| GBP bn | end-point | area |
|---|---|---|
| unpaid at year 100 | 1,991 | 1,617 |
| at a death / at the horizon | 1,603 / 388 | 1,347 / 270 |
| fixed returns | 0 | 0 |

- **Cause.** One: bills larger than the units held. In the largest case (D10a, path 13, a death in year 72) the bill built up since year 42 is 3.70 and the Route D units are worth 0.29, while the pension is 11.82 (GBP m per adult). Single late years bill more than the whole Route D holding.
- **Period.** Nothing before year 51; 4 bn in years 51-60, then 127, 415, 604, 843 by decade (end-point).
- **Paths.** Only market paths, and only 6 of 40: the largest carries 59% (area 63%), the largest three 93% (95%). The GBP 2,000bn is a mean set by a few strong-return paths.
- **Groups (end-point).** D10a 727, D9 567, D8 276, D7 128, D10b 124, D6 89, D5 51, D4 22.

**554c.** On `code/554-defaults` (d90fae09: reset timing, soft5 resets, waiver any) the balance is 0 in all four cells: nothing accrues, and each bill is met when it arises, the excess going to the pension lien.

**Fix** (separate pull request, `code/559-route-d-excess-lien`): `settle_D` hands the excess to the pension lien, as `_cap` does. Same case, years 31-100, GBP bn a year:

| | end-point | area |
|---|---|---|
| receipts, main | 197.8 | 197.8 |
| receipts, fixed | 223.7 | 218.6 |
| unpaid at year 100, fixed | 0 | 0 |

**Which published figures include it.** Every run at annual timing with market paths: they show receipts too low and family wealth too high late in the century. 550c's market rows; 508c's old-rule control rows (`unpaid_D_bn`; its new arms have none). Rough central run (20 paths), main against the fix, only the long horizon and year 100 move:

| Output (schedule S_central unless said) | main | fixed |
|---|---|---|
| O1a, WDT net of refunds, long, % GDP | 1.99 | 2.03 |
| O1c, fund income net of retention, long, % GDP | -0.28 | -0.31 |
| OP6, public wealth at year 100, % GDP | 52.8 | 53.7 |
| O1a, long, S_high | 2.75 | 5.67 |
| OP6, year 100, S_high | 114 | 140 |
| O1f, share of paths with negative net revenue, long, S_high | 0.95 | 0.80 |
| OP3, cumulative shortfall, S_high | 197 | 173 |

Also moved, mostly in S_high: O2, O2b, O2c, O2d, O3, O5, OM1, OP4, OR1, OS1, OW3. Fixed-return figures and the first 50 years do not move. Not measured: retirement years (replacement switch off), the tier 1 tornado, `full` size.
