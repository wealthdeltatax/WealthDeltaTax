# 433c S1: why the assessed tax falls with the pension-gain lien on

Run 49794475437 (`433c lien default study`, 1,000 paths, seed 20261118, situation a, productivity none, years 91 to 100, billions a year). Outputs: `tables.md`, `cells.csv`, `meta.json` here (sha256 of `tables.md` e490c1d3…, `cells.csv` 94e5ba6d…, `meta.json` 8af9bec3…). Early check passes exactly: off cell assessed 699.1, charged to no route 294.0, breach 22.7%.

## The table

| cell | assessed off | on | change | unit-free lines off → on | change | units-on-a-route lines off → on | base share of the unit-free drop | rate share |
|---|---|---|---|---|---|---|---|---|
| threshold indexed to GDP per head (425c) | 699.1 | 625.1 | -10.6% | 294.0 → 219.9 | -25.2% | 405.1 → 405.2 | 51% | 49% |
| threshold held in pounds | 1,278.2 | 1,012.7 | -20.8% | 810.5 → 544.0 | -32.9% | 467.7 → 468.8 | 66% | 34% |

## Verdict: a mechanism the model has by design, not an error

1. The whole drop sits in the lines that hold no units on any route (a pension-only line). Lines with units on a route do not move (+0.0% and +0.2%).
2. For a unit-free line the tax the routes cannot pay (`ex`) goes to `arm.carry`, which adds it to the lien `PL` and to its kernel part `PK` and takes it off the kernel's pension. The next assessment reads that netted pension as the line's wealth. This is the same netting the B route's lien already does (`W_new - LB`). So the line's wealth falls (D5 -10.6% to D10b -30.5% in the first cell) and its effective rate falls with it (0.426 → 0.365). Assessed tax is rate times positive delta, so both fall.
3. No double count and no lost line: tax assessed less tax carried on the unit-free lines is 0.0 in both cells. Refunds fall (204.6 → 192.4; unit-free 84.2 → 71.9) with the lower basis; none is paid on the lien.
4. The lien accrues and settles in step with the netting: `PK` accrues at the same deferral rate as `PL` (arm.py, `pre`) and both are cleared at the settlement (death, `settle`). The wealth gap (on minus off) therefore follows the cumulated carried tax net of settlement, not the ledger alone (first cell, years 91 to 100: gap -4,109 against 4,436 carried since year 1 and a ledger balance of 3,379 at year 100). I did not find a second-order inconsistency.

## What S1 does not show

- The lien stock is still rising at year 100 and the drop grows with it (assessed on unit-free lines -5% in years 31 to 40 to -33% in years 91 to 100, threshold-in-pounds cell). The steady state is not reached inside the horizon, so the S4 base table's years 91 to 100 are a point on a path.
- One seed, situation a only. Situation b and the three seeds are S4.
- The size of the drop depends on the threshold (-10.6% against -20.8%), so S4's two cells will differ a lot.

## For the guru

S1 finds no error, so `kernel.py` stays unchanged and S2 (flip the default to on) can go ahead on your reading of this table. Say if you read the by-design netting differently.

# 433c S4: the base restated

Run 50026491357 (`433c lien base study`, tree 259f50c9 on `code/433-lien-default`, merged with main at d992544 and later; 1,000 paths, 300 years, 72 cells and 6 neutral units, wall 18 minutes). Outputs: `base-tables.md`, `base-cells.csv`, `base-meta.json` here (sha256 of `base-tables.md` starts 26c4f436). Cells: the headline cell of 288c (household arm, levy N1), situations a and b, x 10 and 34, three seeds (20261118, 20261125, 20261201), the unreactive council and the proactive one (base control, lag 1), at three lien settings: **off** (421c's world), **net** (on; the default since 433c) and **gross** (`lien_netting` gross). Billions a year, mean over paths and years 91 to 100 and over the three seeds. Early check met exactly: lien off gives 15.1% (a) and 0.5% (b) for the 423c cell and the neutral counts 212/2 (a) and 184/0 (b).

## The headline numbers, before (off) and after (net, the default)

| situation | WDT receipts off | net | assessed off | net | lien stock y100 % GDP, net | breach %, unreactive x 10 (off, net) | x 34 (off, net) | years to nine p50, proactive x 34 (off, net) |
|---|---|---|---|---|---|---|---|---|
| a | 278.9 | 368.0 (+32%) | 657.1 | 600.3 (-8.6%) | 28.7 | 14.8, 14.8 | 88.7, 87.3 | 281.2, 224.3 |
| b | 1,064.8 | 1,227.0 (+15%) | 1,790.9 | 1,654.0 (-7.6%) | 61.6 | 0.6, 0.6 | 78.1, 75.9 | 109.0, 109.0 |

- **Receipts rise, the assessed tax falls.** The lien collects, at death, a tax that was charged to nothing (the S1 finding); the assessed tax falls because the lien nets the base. Cash collected during life is unchanged (230.9 and 654.2). Nothing is written off (0.00).
- **The failure axes barely move.** Breach with the unreactive council is unchanged at x 10 (14.8 and 0.6%) and falls 1.4 points (a) and 2.2 points (b) at x 34. The proactive council's breach is 0.7% (a, x 10) and 0.0 to 0.1% elsewhere under every setting. The fund at year 100 (median, % of GDP) does not move at the printed precision (1,675 and 2,888 at x 10): the lien's receipts arrive late and are small against it, as 425c found (there +1.1% in a different cell). Years to six do not move (96.3, 37.0, 78.7, 31.0). Years to nine move by 0 to 7 years, except in one cell (a, x 34, proactive): 281.2 off against 224.3 net, a 57-year change in a median that sits near the 301 censoring; I did not trace it.
- **The ordering survives.** The proactive council's breach is at or below the unreactive council's in 4 of 4 cells at each of the three settings, and the six's median differs by 0.0 years between the two councils in every cell.

## The 423c cell and the neutral counts

| cell | off | net | gross |
|---|---|---|---|
| 423c cell, a (breach %) | 15.1 | 15.1 | 15.0 |
| 423c cell, b (breach %) | 0.5 | 0.5 | 0.5 |
| neutral counts, a (political / fund failures) | 212 / 2 | 212 / 2 | 212 / 2 |
| neutral counts, b | 184 / 0 | 184 / 0 | 184 / 0 |

Both run the household arm and neither moves with the default (the 423c cell by 0.0 points; gross by 0.1 in a). The neutral counts of run 10's base check stay 212/2 and 184/0.

## How much more gross collects

| | WDT receipts net | gross | gross - net | assessed net | gross | gross - net | lien stock y100 % GDP net | gross |
|---|---|---|---|---|---|---|---|---|
| a | 368.0 | 384.5 | +16.5 (+4.5%) | 600.3 | 625.4 | +25.1 (+4.2%) | 28.7 | 31.2 |
| b | 1,227.0 | 1,262.2 | +35.2 (+2.9%) | 1,654.0 | 1,715.4 | +61.4 (+3.7%) | 61.6 | 67.8 |

Gross is an upper bound on receipts: the lien is collected, accrued and settled as under net and the assessment reads the gross pension, so the base and the rate do not see the lien. Cash collected during life and the failure axes are the same at the printed precision (breach differs by at most 0.1 point; years to nine by at most 1.5). `lien_netting` is a council decision (author, 2026-12-16): no default change and no recommendation here.

## Limits

One headline cell per situation (levy N1), three seeds; the lien stock is still rising at year 100 (28.7% and 61.6% of GDP, net), so years 91 to 100 are a point on a path; the S1 finding of the unit-free lines' drop and the reconciliation hold at the same settings (above).

