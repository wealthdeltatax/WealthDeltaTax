# 563c: area, end-point and peak side by side

Run [53197955950](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/53197955950) (commit bf1d34c; 153 cell-seeds and the single holders; all 13 jobs passed). Policy model: `rows.csv`, `series.csv.gz`, `tables.md` (`tables.py`). Single holders: `holders.md` (`holders.py`), its csv files and `handover.csv` (`handover.py`, run in the session). Artifact zip sha256, model jobs 0 to 11: d0589cb9..., 08224b1d..., e7372063..., 0b84dea1..., 4a1bec4c..., 0afbe890..., e30e8c9e..., 446e8905..., 01d08643..., 1f5d94f2..., 4bf3994b..., 86ca9b7b...; holders: db6012f9.... Model results under named scenarios, not forecasts. Peak is studied here, not ruled.

**Peak** rates a change at the rate of the higher of the old and new wealth: a rise as end-point does, a fall at the rate it fell from.

## Answer

- **Peak removes most of the loss on a rise and fall, including for smaller fortunes.** With the tax paid from the holding, a holder who doubles and falls back by the same pounds gets back 89% of the bill at GBP 1m under peak, against 44% under end-point and 86% under area.
- **Without gifts it costs little against end-point.** Receipts are level or slightly higher, refunds slightly higher, and retirement is the same within 0.4 years. Tier 1 is the visible cost: up 0 to 6 points.
- **With giving in life it gives up much.** A giver's fall is refunded at the old rate. With whole estates given, tier 1 in the first central case goes from 17% (end-point) to 87% (area: 77%).
- **Without the refund floor, peak can be used to take back earlier tax** by climbing slowly and dropping once. With the refund floor none of the tested cases did.
- Tier 2 stays at or under 0.07% of paths and paths short over 0.5% of GDP at or under 0.33%, under all three rules.

## 1. The policy model, no gifts

First central case (W0-a, 4.74%), mean of three seeds. Other scenarios: `tables.md`.

| | area | end-point | peak |
|---|---|---|---|
| receipts years 1 to 30, % of GDP | 3.74 | 4.14 | 4.14 |
| receipts years 101 to 300 | 3.13 | 2.62 | 2.66 |
| refunds years 31 to 100 | 0.43 | 0.27 | 0.28 |
| tier 1, % of paths | 30.4 | 16.5 | 18.2 |
| retired, year | 87.3 | 84.0 | 84.3 |
| fund year 100, % of GDP | 1405 | 1451 | 1451 |
| written off at the floor, GBP bn | 0.05 | 140 | 141 |
| cash refunds in a crash year, % of GDP | 2.44 | 1.47 | 1.63 |
| the same, a path's worst year, 95th percentile | 13.4 | 8.3 | 9.2 |

- **Worst tier 1** (X5-y30-a): area 70%, end-point 29%, peak 35%.
- **Crash years** (return below -10%, 3.6% of years): cash refunds due at once are about 11% higher than under end-point, and about a third lower than under area.
- **The fund's lowest point** after year 50 (10th percentile path, % of GDP): 186 area, 209 end-point, 208 peak; in X5-y30-a 79, 94, 93.
- **Written off** stays about as under end-point: the floor on a bill keeps the end-point form.
- **Under end-point today a fall to below the threshold refunds nothing.** A GBP 100m holder who doubled and fell to half the threshold paid 88.6m and gets back nothing; peak returns all of it where the tax came from outside the holding. How much this costs across the population was not measured apart.

## 2. Giving in life

561c's cases: share of each estate given before death, death year known, so these are upper bounds.

| tier 1 %, share 0 / 0.5 / 1 | area | end-point | peak |
|---|---|---|---|
| W0-a-r4.74-l1 | 30 / 68 / 77 | 17 / 34 / 17 | 18 / 59 / 87 |
| W0-b-r4.74-l1 | 0.1 / 7 / 15 | 0 / 1 / 0 | 0 / 6 / 29 |
| X5-y30-a | 70 / 96 / 98 | 29 / 48 / 31 | 35 / 73 / 91 |
| res10-a-r5.5 | 61 / 87 / 91 | 39 / 64 / 40 | 43 / 82 / 94 |

- **Whole estates given:** retirement in the first central case is year 89 (end-point 84, area 91), and the fund at year 100 is 1368% of GDP (1453, 1339). The gift's refunds in years 31 to 100 are 4.1% of GDP (end-point 0, area 2.4).
- Share 0.5 sits between area and end-point. At share 1 peak gives back more than area.

## 3. Single holders: rise and fall

**By fortune size** (the handover's figure: doubles, bill paid from the holding, falls by the same pounds; share of the bill returned):

| GBP | area | end-point | peak |
|---|---|---|---|
| 1m | 86% | 44% | 89% |
| 10m | 83% | 48% | 92% |
| 100m | 96% | 79% | 99% |
| 1bn | 99.5% | 97% | 99.9% |

- **Everything comes back only where the tax is paid from outside the holding and the fall is declared in one figure**, with no refund floor. Paid from the holding, the record is lower after the bill.
- **A fall declared in steps returns less**, because each step is rated at its own higher end. GBP 1m, one jump to 2m, then five steps down, tax from outside: 0.30m back of 0.34m paid (area: all 0.28m of 0.28m).
- **When the fall is a return rather than a number of pounds** (the price doubles, then halves), the bill has left the holding, so less than was paid comes back under every rule. A GBP 10m holder ends at 10.5m under peak and area and 9.7m under end-point, against 10m untaxed (`holders.md`, round trips).
- **The refund floor blocks much of the refund under all three rules** while a gain over the starting figure remains (`holders.md`).
- **Matched paths** (10m to 30m, then 20m, yearly): tax 16.5 peak and end-point, 15.6 area; refunds 3.34, 3.05, 3.48. On paths that only rise peak equals end-point.

## 4. Climb slowly, drop once

The value climbs from W to 2W in 1, 10 or 100 steps and falls back to W in one figure, five times; tax from outside.

- **Cash refunds, no refund floor:** peak refunds more than was paid on the climb, out of earlier tax. GBP 10m, ten steps: 0.34m a cycle, so net tax paid falls from 5.79m after one cycle to 4.43m after five. At 100m it is 0.47m a cycle. At 1m, 0.055m a cycle, and all the earlier tax is gone after four.
- **It stops when the earlier tax is used up:** a refund is capped at what was paid and not had back.
- **With the refund floor** (WDT 5.4) no tested case, at any rule, refunded more than was paid on the climb.
- Area returns exactly the climb's tax; end-point returns less.

## 5. Declarations (562c's drivers)

Share of the honest holder's tax, present value at 4.74%; plus means the holder gains. **Strategies that set a ratio to the true value use a figure no holder knows: their gains are upper bounds.** Catch figures rest on assumed look rates and errors.

| sale at year 30 | area | end-point | peak |
|---|---|---|---|
| property, best cheat from 562c | +2.9 | +3.0 | +2.9 |
| private company, high and hold 1.5 | +8.0 | +8.4 | +8.4 |
| chattels and art, high and hold 2 | +11.1 | +11.5 | +11.5 |
| private company, yearly random spread | -23.7 | -28.0 | -23.2 |
| chattels and art, yearly random spread | -32.1 | -34.9 | -31.2 |

- **High and hold is the same under peak as under end-point.** A noisy yearly declarer pays less than under end-point.
- **Gift at year 10:** a low yearly declarer loses under peak about what he loses under area (art, true at entry then 0.5: -8.6, area -7.7, end-point -1.1).
- **The best cheat was not chosen again under each rule.** The named strategies are 562c's, chosen under area and end-point.

## 6. Where the noisy declarer's extra tax comes from

One yearly random-spread case (private company, GBP 10m), against an honest yearly declarer; means over paths.

| extra over honest, GBP m | area | end-point | peak |
|---|---|---|---|
| tax paid | +8.73 | +6.09 | +8.58 |
| refunds | +8.10 | +5.34 | +8.16 |
| net tax, undiscounted | +0.63 | +0.76 | +0.42 |
| net tax, present value | +1.60 | +1.92 | +1.59 |
| refunds refused by cap or floor | +0.59 | +0.27 | +0.41 |
| bills not collected | 0.03 | 0.05 | 0.05 |
| end wealth, honest / noisy | 14.1 / 7.4 | 13.6 / 5.6 | 13.6 / 7.0 |

- **Each high year is billed at once and comes back later, as units.** That timing is probably most of the present-value cost.
- **Caps and floor refuse part of it for good**: about as much as the undiscounted extra, or less.
- **End wealth falls far more than net tax rises.** The probable reason is that bills leave a holding that grows fast while refunds return as units growing at 4.74%; this was not isolated.

## What peak gives up

- The protection end-point gives against giving in life.
- A little tier 1 room and larger refunds in crash years.
- Resistance to climb and drop, unless the refund floor holds.
- The single rule "the rate is read at the wealth now".

## Limits

- **Unit prices:** the policy model runs the fund's unit ledger (`fund_units`). The single holders of sections 5 and 6 use a unit price growing at 4.74% a year, not the holder's return; sections 3 and 4 hold it at 1.
- Single holders of sections 3 and 4 have one asset assessed yearly, no death; the threshold floor on bills (WDT 3.6) is off there. "Floor" in `holders.md` is the refund floor.
- Crash-year figures are cash refunds only; unit refunds issued in those years are not shown apart.
- The run's `fund_low` columns take every year and show only the fund's first filling; `tables.md` reads the low point after year 50 from the yearly series instead.
- Gifts: one recipient, and the gift is assessed at the death step (561c's limits).
- Every policy cell ran the rule asked for (asserted in `run.py`). Area and end-point receipts match 508c's where compared (years 1 to 30, first central case: 3.74 and 4.14).
