# 538c S2 tables

From 508c's rows (runs 52724716294 and 52763818349; no model run). Written by `backtest508.py`. Model results under named scenarios, not forecasts.

## Core cells, option B, per arm (range over the three screen seeds)

| measure | control | area | endpoint |
|---|---|---|---|
| cells refined, of 111 | 34 to 45 | 37 to 44 | 39 to 47 |
| cell-seeds, of 333 | 179 to 201 | 185 to 199 | 189 to 205 |
| rounds, screen included | 3 | 3 | 3 to 4 |
| recommended policy: worst five found | 5 of 5 | 4 to 5 of 5 | 4 to 5 of 5 |
| most-short scenario found, seeds | 3 of 3 | 2 of 3 | 2 of 3 |
| policy order pairs changed | 0 to 5 of 42 | 0 to 1 of 42 | 0 to 2 of 42 |
| unrefined cells with tier 2 | 4 to 8 | 4 to 9 | 1 to 4 |
| largest fund-failure frontier error, points | 0 | 0.0333 to 0.133 | 0 to 0.167 |
| largest receipts error, unrefined cell, points of GDP | 0.038 to 0.066 | 0.047 to 0.072 | 0.041 to 0.068 |
| largest tier 1 error, unrefined cell, points | 2.03 to 3.67 | 1.6 to 3.13 | 1.1 to 2.13 |

### Frontier (worst over scenarios, 3 policies x 2 situations = 6 values a column): largest error (how many of 6 differ), worst screen seed

| column | control | area | endpoint |
|---|---|---|---|
| tier 2, % of paths | 0.133 (2) | 0.0333 (1) | 0.133 (2) |
| tier 1, % | 0 (0) | 0 (0) | 0.0333 (1) |
| short >0.5% GDP, % | 0.5 (1) | 0.233 (2) | 0.1 (2) |
| unfinished, % | 0 (0) | 0 (0) | 0 (0) |
| retired P50, year | 0 (0) | 0 (0) | 0 (0) |
| retired P90, year | 0 (0) | 0 (0) | 0 (0) |
| fund y100 P50, % GDP (smallest) | 0 (0) | 0 (0) | 0 (0) |

### Largest error of any one unrefined cell, worst screen seed

| column | control | area | endpoint |
|---|---|---|---|
| tier 2, % of paths | 0.133 | 0.167 | 0.2 |
| tier 1, % | 3.67 | 3.13 | 2.13 |
| short >0.5% GDP, % | 1.6 | 1.33 | 1.03 |
| unfinished, % | 2.17 | 2.2 | 2.47 |
| retired P50, year | 6 | 6 | 7 |
| retired P90, year | 22 | 23 | 26 |
| fund y100 P50, % GDP (smallest) | 327 | 349 | 464 |

### Policy statements (488c): scenarios of 37 where each fails, full run, and the extra under B (worst screen seed)

| statement | control | area | endpoint |
|---|---|---|---|
| band short share above Fast | 0 (+0) | 0 (+0) | 0 (+0) |
| band retired P50 over 1 year from Fast | 0 (+5) | 0 (+4) | 0 (+3) |
| band unfinished over 0.1 point from Fast | 0 (+3) | 0 (+2) | 1 (+1) |
| Light-75 not slower than band | 0 (+0) | 0 (+0) | 0 (+0) |
| Light-75 has tier 2 paths | 0 (+0) | 0 (+0) | 0 (+0) |

## Order of the arms on the frontier

| screen seed | arm pairs changed | which (column:situation:policy:arms) |
|---|---|---|
| 20261118 | 5 of 126 | tier2_paths_pct:a:fast-T2-band40-80:area/endpoint tier2_paths_pct:a:fast-T2:area/endpoint tier2_paths_pct:a:fast-T2:control/endpoint tier2_paths_pct:b:fast-T2:control/area tier2_paths_pct:b:fast-T2:control/endpoint |
| 20261125 | 4 of 126 | shortfall_paths_pct_gt_0p5:a:fast-T2:control/area shortfall_paths_pct_gt_0p5:a:light75-T2:area/endpoint shortfall_paths_pct_gt_0p5:b:fast-T2-band40-80:area/endpoint tier2_paths_pct:a:fast-T2-band40-80:area/endpoint |
| 20261201 | 8 of 126 | shortfall_paths_pct_gt_0p5:a:fast-T2-band40-80:area/endpoint shortfall_paths_pct_gt_0p5:a:light75-T2:area/endpoint shortfall_paths_pct_gt_0p5:b:fast-T2-band40-80:area/endpoint tier2_paths_pct:a:fast-T2-band40-80:area/endpoint tier2_paths_pct:a:fast-T2-band40-80:control/area tier2_paths_pct:a:fast-T2-band40-80:control/endpoint tier2_paths_pct:b:fast-T2:control/area tier2_paths_pct:b:fast-T2:control/endpoint |

Largest full-run gap between two arms whose order changes on any screen seed: 0.2 point of paths.

## The recommended policy

Worst short share over scenarios (a / b), % of paths, full run and under B on each screen seed.

| arm | policy | full | seed 20261118 | seed 20261125 | seed 20261201 |
|---|---|---|---|---|---|
| control | fast-T2 | 4.67 / 5.63 | 4.67 / 5.63 | 4.17 / 5.63 | 4.67 / 5.63 |
| control | fast-T2-band40-80 | 0.37 / 0.10 | 0.37 / 0.10 | 0.37 / 0.10 | 0.37 / 0.10 |
| control | light75-T2 | 0.37 / 0.57 | 0.37 / 0.57 | 0.37 / 0.57 | 0.30 / 0.57 |
| area | fast-T2 | 4.47 / 5.10 | 4.47 / 4.87 | 4.47 / 5.10 | 4.47 / 5.10 |
| area | fast-T2-band40-80 | 0.30 / 0.20 | 0.23 / 0.20 | 0.30 / 0.17 | 0.30 / 0.13 |
| area | light75-T2 | 0.47 / 0.50 | 0.47 / 0.50 | 0.40 / 0.50 | 0.47 / 0.50 |
| endpoint | fast-T2 | 4.73 / 6.43 | 4.73 / 6.43 | 4.63 / 6.43 | 4.73 / 6.43 |
| endpoint | fast-T2-band40-80 | 0.33 / 0.20 | 0.33 / 0.20 | 0.33 / 0.20 | 0.30 / 0.20 |
| endpoint | light75-T2 | 0.47 / 0.53 | 0.47 / 0.53 | 0.43 / 0.53 | 0.43 / 0.53 |

## Levers: 34 variants (28 on area, 6 on end-point), against the arm's central, two scenarios pooled

| screen seed | variants that move (full) | refined | movers missed | refined but do not move | cell-seeds, of 204 |
|---|---|---|---|---|---|
| 20261118 | 2 | 5 | none | decl2-h20@endpoint, decl2-h5, tau0-5p5 | 88 |
| 20261125 | 2 | 7 | none | decl0p5-h20@endpoint, decl0p5-h5@endpoint, decl2-h5, refunds-today, tau0-5p5 | 96 |
| 20261201 | 2 | 3 | none | tau0-5p5 | 80 |

### Every variant: full three-seed difference; refined on seed 20261118?

| variant | tier 2, % of paths | short >0.5% GDP, % | unfinished, % | retired P50, year | fund y100 P50, % GDP (smallest) | receipts y1-30, % GDP | tier 1, % | fund failure, % | moves on | refined |
|---|---|---|---|---|---|---|---|---|---|---|
| bills0 | +0 | +0.0667 | +0 | -1 | -32.9 | +0.044 | -3.32 | -0.1 | - | no |
| bills1 | +0 | +0 | +0 | +0 | +5.61 | -0.00393 | +2.68 | +0 | - | no |
| cap-received | +0 | +0 | +0 | +0 | -0.005 | +8.33e-06 | +0.0333 | +0 | - | no |
| d-annual | +0 | -0.133 | +0 | +0.5 | -33.2 | -0.555 | -8.35 | -0.133 | - | no |
| decl0p5-h20 | +0 | -0.05 | +0 | +0 | -6.38 | -0.168 | +0.817 | -0.0667 | - | no |
| decl0p5-h20@endpoint | +0 | -0.133 | +0 | +0 | +2.69 | -0.187 | +0.65 | -0.133 | - | no |
| decl0p5-h5 | +0 | -0.0667 | +0 | +1 | -24.2 | -0.31 | +0.617 | -0.0667 | - | no |
| decl0p5-h5@endpoint | +0 | -0.15 | +0 | +1 | +1.98 | -0.349 | +0.683 | -0.15 | - | no |
| decl1-h20 | +0 | -0.0333 | +0 | +0 | -1.08 | +0.00102 | +1.12 | -0.0333 | - | no |
| decl1-h20@endpoint | +0 | -0.0333 | +0 | +0 | +7.42 | +0.00355 | +0.85 | -0.0333 | - | no |
| decl1-h5 | +0 | +0.0333 | +0 | +0 | -12.4 | -0.000292 | +0.267 | +0.0333 | - | no |
| decl1-h5@endpoint | +0 | -0.05 | +0 | +0 | +5.18 | +0.000593 | +0.267 | -0.05 | - | no |
| decl2-h20 | +0 | +0.0833 | +0 | -2 | +24.5 | +0.698 | +1.65 | +0.0833 | - | no |
| decl2-h20@endpoint | +0 | +0.1 | +0 | -1 | +30.5 | +0.693 | +2.15 | +0.1 | - | yes |
| decl2-h5 | +0.0167 | +0.15 | +0 | -2 | +14.5 | +0.576 | +1.32 | +0.15 | - | yes |
| decl2-h5@endpoint | +0 | +0.0833 | +0 | -1.5 | +41.6 | +0.602 | +1.75 | +0.0833 | - | no |
| floor-off | +0 | +0 | +0 | +0 | +0 | +0 | +0 | +0 | - | no |
| forced-lien | +0 | +0 | +0 | +0 | +0 | +0 | +0 | +0 | - | no |
| levy-coupled | +0 | -0.117 | +0.0667 | +13 | -188 | +0.147 | +1.87 | -0.0833 | retired P50 | yes |
| levy-quarter | +0 | +0.117 | +0 | +6 | +41.5 | +0.0961 | +1.48 | +0.0833 | retired P50 | yes |
| redeem-all | +0 | +0 | +0 | -0.5 | -5.64 | +0.00091 | -0.1 | +0 | - | no |
| redeem-none | +0 | +0 | +0 | +0 | +2.41 | -0.00239 | +0.483 | +0 | - | no |
| redeem-rush | +0 | +0 | +0 | +0 | -1.56 | -0.00111 | +0.117 | +0.0167 | - | no |
| refunds-today | +0.0167 | +0.167 | +0 | +2 | -55.8 | -0.375 | +16.5 | -0.167 | - | no |
| resets-death | +0 | -0.0833 | +0 | +0 | -5.15 | -0.138 | +0.1 | -0.0833 | - | no |
| resets-fall | +0 | -0.0833 | +0 | +0 | -5.12 | -0.138 | -1.98 | -0.0833 | - | no |
| routeB-lien | +0 | -0.117 | +0 | +1 | -45.8 | -0.898 | -12.3 | -0.117 | - | no |
| share0 | +0 | -0.0167 | +0 | +0 | -1.49 | -0.00873 | +9.8 | -0.0333 | - | no |
| share1 | +0 | +0.0333 | +0 | -0.5 | -6.85 | +0.0142 | -13.8 | +0.05 | - | no |
| tau0-5p5 | +0 | +0.233 | +0 | -3 | +18.4 | +0.691 | -1.38 | +0.25 | - | yes |
| units-off | +0 | +0.1 | +0 | +1 | -32.6 | -0.196 | +2.8 | -0.167 | - | no |
| vest0 | +0 | +0.05 | +0 | -1 | -15.4 | +0.0125 | -2.23 | +0.0667 | - | no |
| vest10 | +0 | +0 | +0 | +0 | +0.22 | -0.00186 | +0.333 | +0 | - | no |
| waiver-none | +0 | -0.0167 | +0 | +0 | -5.13 | +0.0177 | +0.267 | -0.0167 | - | no |

### Variants never refined on seed 20261118: largest error of their screen difference

| column | largest error | variant |
|---|---|---|
| tier 2, % of paths | 0.0167 | refunds-today |
| short >0.5% GDP, % | 0.0833 | routeB-lien |
| unfinished, % | 0 | bills0 |
| retired P50, year | 0.5 | decl2-h5@endpoint |
| fund y100 P50, % GDP (smallest) | 49 | decl2-h5@endpoint |
| receipts y1-30, % GDP | 0.00642 | refunds-today |
| tier 1, % | 0.7 | share0 |
| fund failure, % | 0.0833 | routeB-lien |

## Tails: each arm's worst six of the recommended policy

| arm | worst six, full three seeds | B, screen 20261118: not in full six | B, screen 20261125: not in full six | B, screen 20261201: not in full six |
|---|---|---|---|---|
| control | X2-y30-a X5-y30-a res10-a-r5.5 res10-a-r4.74 res10-a-r3.5 res3-a-r5.5 | - | X4-1929-y30-a | - |
| area | X2-y30-a W0-a-r5.5-l1 X5-y30-a res10-a-r5.5 res10-a-r4.74 res10-a-r3.5 | - | X4-1929-y30-a | res3-a-r4.74 |
| endpoint | X2-y30-a res10-a-r5.5 res10-a-r4.74 res10-a-r3.5 X5-y30-a X4-1929-y30-a | res3-a-r5.5 | - | res3-a-r4.74 res3-a-r5.5 |

B union on screen seed 20261118: 8 scenarios; missing from the full union: none; added: none.

B union on screen seed 20261125: 6 scenarios; missing from the full union: W0-a-r5.5-l1 res3-a-r5.5; added: none.

B union on screen seed 20261201: 7 scenarios; missing from the full union: W0-a-r5.5-l1 X4-1929-y30-a; added: res3-a-r4.74.

489c's ten-seed control rows cover: X1-1929-y5-a X2-y30-a X5-y30-a res10-a-r3.5 res10-a-r4.74 res10-a-r5.5. In the ruled union without control rows: W0-a-r5.5-l1 X4-1929-y30-a res3-a-r5.5.

Union over the three arms (8): W0-a-r5.5-l1 X2-y30-a X4-1929-y30-a X5-y30-a res10-a-r3.5 res10-a-r4.74 res10-a-r5.5 res3-a-r5.5.

508c ran (7, union of area and end-point): W0-a-r5.5-l1 X2-y30-a X4-1929-y30-a X5-y30-a res10-a-r3.5 res10-a-r4.74 res10-a-r5.5. In the ruled union and not run: res3-a-r5.5.

### The seven scenarios 508c ran: paths with the event, three seeds against ten

| scenario | arm | event | three seeds | ten seeds | by seed |
|---|---|---|---|---|---|
| W0-a-r5.5-l1 | area | tier 2 | 1 of 3,000 | 3 of 10,000 | 1 0 0 0 0 0 0 0 1 1 |
| W0-a-r5.5-l1 | area | short >0.5% | 6 of 3,000 | 15 of 10,000 | 3 2 1 1 2 0 0 1 4 1 |
| W0-a-r5.5-l1 | endpoint | tier 2 | 0 of 3,000 | 1 of 10,000 | 0 0 0 0 0 0 0 0 0 1 |
| W0-a-r5.5-l1 | endpoint | short >0.5% | 10 of 3,000 | 21 of 10,000 | 4 4 2 0 4 1 1 1 3 1 |
| X2-y30-a | area | tier 2 | 1 of 3,000 | 4 of 10,000 | 0 0 1 0 1 0 2 0 0 0 |
| X2-y30-a | area | short >0.5% | 7 of 3,000 | 22 of 10,000 | 3 2 2 4 1 2 3 1 4 0 |
| X2-y30-a | endpoint | tier 2 | 1 of 3,000 | 1 of 10,000 | 0 1 0 0 0 0 0 0 0 0 |
| X2-y30-a | endpoint | short >0.5% | 6 of 3,000 | 14 of 10,000 | 3 2 1 2 0 1 1 0 4 0 |
| X4-1929-y30-a | area | tier 2 | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| X4-1929-y30-a | area | short >0.5% | 4 of 3,000 | 7 of 10,000 | 0 2 2 1 0 1 1 0 0 0 |
| X4-1929-y30-a | endpoint | tier 2 | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| X4-1929-y30-a | endpoint | short >0.5% | 1 of 3,000 | 2 of 10,000 | 0 0 1 1 0 0 0 0 0 0 |
| X5-y30-a | area | tier 2 | 0 of 3,000 | 3 of 10,000 | 0 0 0 2 0 1 0 0 0 0 |
| X5-y30-a | area | short >0.5% | 0 of 3,000 | 3 of 10,000 | 0 0 0 2 0 1 0 0 0 0 |
| X5-y30-a | endpoint | tier 2 | 0 of 3,000 | 3 of 10,000 | 0 0 0 1 0 0 1 1 0 0 |
| X5-y30-a | endpoint | short >0.5% | 2 of 3,000 | 9 of 10,000 | 2 0 0 2 0 2 2 1 0 0 |
| res10-a-r3.5 | area | tier 2 | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r3.5 | area | short >0.5% | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r3.5 | endpoint | tier 2 | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r3.5 | endpoint | short >0.5% | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r4.74 | area | tier 2 | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r4.74 | area | short >0.5% | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r4.74 | endpoint | tier 2 | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r4.74 | endpoint | short >0.5% | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r5.5 | area | tier 2 | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r5.5 | area | short >0.5% | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r5.5 | endpoint | tier 2 | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r5.5 | endpoint | short >0.5% | 1 of 3,000 | 2 of 10,000 | 0 0 1 0 0 0 0 1 0 0 |

## Cost

508c's own jobs:

| block | jobs | runner-hours | cell-seeds | seconds a cell-seed |
|---|---|---|---|---|
| core | 42 | 35.5 | 999 | 128 |
| central | 9 | 9.8 | 204 | 173 |
| tails | 7 | 4.0 | 98 | 147 |

| block | full run cell-seeds | ruled rules | full run runner-hours | ruled rules (est.) |
|---|---|---|---|---|
| core | 999 | 569 to 587 | 35.5 | 20.2 to 20.8 |
| central | 204 | 80 to 96 | 9.8 | 3.9 to 4.6 |
| tails, two new arms | 98 | 112 | 4.0 | 4.6 |
| all, control tails reused | 1301 | 767 to 795 | 49.3 | 28.9 to 30.1 |

Control tails run afresh would add 56 cell-seeds (not timed: the tail jobs ran only the new arms).
