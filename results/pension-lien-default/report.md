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
