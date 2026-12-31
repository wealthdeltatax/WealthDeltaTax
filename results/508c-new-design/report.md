# 508c: the new design, rerun in full

Runs 52724716294 (core 999 and central 204 cell-seeds, commit 7e976abb) and 52763818349 (tails, 98 cell-seeds, commit dbfea4ee). Rows: `rows-core.csv`, `rows-central.csv`, `rows-tails.csv`, `series-*.csv.gz`; tables: `tables.md` (`tables.py`). Model results under named scenarios, not forecasts. 534c (lien refunds across routes, units in the base, auction fall) is folded in (author, 2026-12-30).

## Answer

- **The recommendation holds under both new arms: Fast T2 with the band at 40 to 80.** Worst over 37 scenarios, short over 0.5% of GDP (a / b): area 0.30 / 0.20, end-point 0.33 / 0.20, control 0.37 / 0.10. Without the band Fast T2 is short in 4.5 to 6.4% of paths in the three arms.
- **Bounds, 10,000 paths, seven scenarios (95%, one-sided):** worst tier 2 is 4 paths for area (at most 0.092%) and 3 for end-point (at most 0.078%); worst short is 22 (at most 0.314%) and 21 (at most 0.302%). 489c's control rows cover five of the seven; X4-1929-y30-a and W0-a-r5.5-l1 have no control bound, and control's own worst-short scenario (X1-1929-y5-a) is not among the new tails.
- **Light-75 T2** still has no tier 2 path, leaves about 24% of paths unfinished in the worst a scenario (banded Fast 6.5%) and retires about 60 to 75 years later at the latest median.
- **Fund failure** (out of units or cash; the author counts it as a management failure): banded 0.33 / 0.17 to 0.20%; without the band 4.4 to 6.3%. Control has no unit ledger.

## Area against end-point (brief step 9)

| Figure (banded Fast; a / b) | area | end-point |
|---|---|---|
| receipts years 1 to 30, central, % of GDP | 3.74 / 5.37 | 4.14 / 5.94 |
| tier 1, worst scenario, % | 68.8 / 0.6 | 36.1 / 0.2 |
| tier 2, worst scenario, % | 0.03 / 0.00 | 0.03 / 0.00 |
| latest median retirement year | 167 / 113 | 163 / 112 |
| smallest median fund at year 100, % of GDP | 548 / 831 | 597 / 886 |
| written off at the floor, central median, GBP bn | 0.04 / 0.00 | 140 / 4.9 |

- **Declaring high or low** changes what is paid to death by about the same share under both rules (`tables.md`).
- **Not measured:** the gain from bunching a rise, or from declaring high just before a fall. No cell varies the timing of a holder's declaration. It needs its own study before the rule is chosen on this ground.

## What moves the result (area, central scenarios a / b; baseline receipts 3.74 / 5.37)

| Change | receipts y1-30, % of GDP | also |
|---|---|---|
| all Route B bills as liens | 2.96 / 4.35 | tier 1 falls to 3 / 0% |
| refunds as today (also drops floor, cap, units, loan) | 3.28 / 5.07 | tier 1 53 / 7% |
| Route D annual | 3.28 / 4.71 | |
| no fund units | 3.56 / 5.15 | |
| voluntary resets at death or on falls | 3.68 / 5.15 | |
| tau_0 5.5% | 4.30 / 6.18 | gap 0.57 / 0.82 |
| everyone declares twice the true value, 20% hazard | 4.29 / 6.21 | |
| levy phased in as corporation tax retires | 3.85 / 5.54 (levy about 0) | retired 105 / 75 (87 / 67); fund y100 in a 1,112% (1,407%) |
| levy a quarter | 3.83 / 5.46 (levy 0.58 / 0.53) | retired 94 / 72 |

Floor off, forced-reset lien, the cap at receipt, vesting and redemption behaviour move central receipts by 0.02 points or less. Bills in units and the unit share mainly move tier 1 (bills: 21 to 33% in a; share of refunds: 47% with none as units, 0% with all). Path-share gaps of about 0.1 point on three seeds are not distinguishable from noise.

## Declarations

Each cell gives one ratio to every holder; "honest" is the ratio 1 cell at the same hazard. Declaring half the true value lowers what is paid to death by about 7% at a 5% hazard and 4% at 20%; declaring double raises it by about 9% and 6%. So under-declaring pays at both hazards, even with auctions at their worst case.

## Unit refunds sold at a discount

`tables.md`, last table: a holder who sells at (1 - d) gives up d of the units issued; the fund's books do not change. The unit-issued figures are percent of GDP summed over years (the columns are misnamed GDP-years).

**Not measured:** the fund's loss where it refunds after a crash against shares it could not sell. No column carries it.

## Labels

- With `soft5` and `death_waiver any` there is almost no death auction: the declaration cells rest on the yearly auctions, not on what death reveals.
- The auction cells have `auction_fall` on and pick at random: a worst case, not the ruled auction design (551g, ruled after the driver was written, is not modelled).
- Under `reset`, saving enters the basis at the true price for a misdeclarer too.
- Under `annual` with no auctions (the one-lever cell) a corrective auction can lower a value and refund; no holder there declares falsely.
- Windowed rows: Route D reset bills are delayed, unit refunds are not.
- All-`lien` extreme: the lien is not reduced by refunds on other routes.
- "Refunds today" also drops the floor, the lower-of cap, the unit ledger and the loan.
- Every figure outside the levy cells rests on the full corporate levy from year 1.

## Checks

- Control core rows equal the first core run's in every shared cell and column.
- Against 488c (333 control cell-seeds): receipts (M1a), shortfall, tiers, retirement, fund and unfinished are equal. The funding columns (M1c, M1 and their `_own` forms) differ, as expected from 497c, which credits the short reserve at its own rate. A few burden and refund percentiles differ by at most 0.11; cause not traced.
- Area and end-point differ from the first run (I1 and rounding fixes, pension lien cap, unit cap, 534c): `compare.csv`. Eight cell-seeds that failed there completed.

## For the author to rule: defaults to switch

Recommended to switch, as run in both new arms (the evidence is that safety holds with all of them on together; they were not each tested alone for safety):

1. `route_d_timing reset`, `route_d_resets soft5`
2. `death_waiver any`, `settlement_floor on`
3. `lien_refunds on`, `lien_refunds_routes on`, `estate_refund on`
4. `refund_form units`, `refund_unit_share 0.5`, `refund_start low`, `refund_cap_shares lower`
5. `fund_units` (loan of 5% of GDP, 20 years, 1.75%), `unit_holders` as central, `units_in_base on`

Left open: `assessment_rule` (area or end-point; bunching gain not measured). Policy: Fast T2, band 40 to 80, unchanged.
