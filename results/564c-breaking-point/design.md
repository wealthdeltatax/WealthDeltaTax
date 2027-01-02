# 564c S1: the breaking point, design and cost

Brief 564c. Nothing full size has been run. No size below is claimed likely: each loss is pushed until a threshold is crossed or it is total.

## The two thresholds (author, 2027-01-01)
A point fails when more than 5% of paths are short by over 0.5% of GDP in any year (`shortfall_paths_pct_gt_0p5`), or more than 10% have not retired all nine taxes by year 300 (`unfinished_paths_pct`). Each is read per scenario and rule, as the mean of the three seeds.

## Where the control stands
From 560c's rows (`results/560c-baseline/rows-core.csv`, `rows-peak.csv`), % of paths, short / unfinished:

| scenario | area | end-point | peak |
|---|---|---|---|
| W0-a-r4.74-l1 (central a) | 0.20 / 0.03 | 0.20 / 0.03 | 0.20 / 0.03 |
| W0-b-r4.74-l1 (central b) | 0.13 / 0.00 | 0.20 / 0.00 | 0.20 / 0.00 |
| W0-a-r3.5-l3 (low return) | 0.10 / 4.33 | 0.10 / 3.83 | 0.10 / 3.83 |
| X1-1929-y30-a (1929) | 0.13 / 0.03 | 0.03 / 0.03 | 0.03 / 0.03 |

The nearest threshold is completion in the low-return scenario: about 6 points away. The shortfall threshold is at least 4.8 points away everywhere.

## Cells
560c's cells, untouched for the control (Fast T2, band 40 to 80; 3 seeds of 1,000 paths; 300 years), under the ruled rating rule. The driver (`run.py`) takes `--rule area|endpoint|peak`. Sizes are a fixed ladder, all full runs (538c).

| line | what is set | size means | ladder |
|---|---|---|---|
| control | nothing | 12% lost at launch (`I-D5a`) | |
| launch | `I-D5a` | % of each payer holder's wealth gone at launch (replaces the 12) | 30 to 90 by 10, 99 |
| exit | `effect_exit_pct` | % of the holders paying at launch gone from year 1, on top of the 12; those who stay unchanged | 10 to 90 by 10, 99, 100 |
| rate | `effect_erosion_pct` | % of the base lost at a 1% effective rate, on top of the 12 | 10 to 90 by 10, 99, 100 |
| migration | `effect_migration_pct` | % of the top band (Rich List lines) gone a point of effective rate | 5, 10, 20, 30, 40, 60, 80, 100 |
| rate-off, migration-off | the same without the household side | 496c's form | 40; 5 |
| pair | any two, `--pair` | | see below |

## The pair (guru, 2027-01-02)
The two lines that cross a threshold with the least base actually lost (`taxed_base_pct_gdp_*` against the control), since ladder sizes of different lines are not comparable; if fewer than two cross, fill with the line that moves the nearer threshold most. Run them together at a quarter, half and three quarters of each crossing size: one dispatch, `--pair "a:s1,b:s2;..."`.

## The household side
**Departures at launch** (`exit`, guru 2027-01-02) use the same switch: a fixed share of each launch payer line is gone from year 1. It is the launch loss that can be set beside the other lines; `launch` shrinks each holder, which also lowers their rate.

**Launch needs no change.** `I-D5a` scales the holder's wealth itself, so the lost part is absent from households, fund and council alike. It shrinks each holder, which also lowers their rate and can take them under the threshold; its size is therefore not the same unit as a share of holders leaving.

**Rate and migration did not.** 496c's factor cut tax, cash refunds, death receipts, the state's ledger and the lien, but not the fund units. Under today's defaults refunds are paid in units and bills can be paid with them, so the fund would still have issued units to a base that had gone. The new lever `effect_erosion_household` (off by default) reads the lost share as holders who are no longer there. Each remaining holder is walked as before (same wealth, same rate), and the line counts for less:

- assessed tax, taxed wealth, payer and entry counts take the year's share;
- units issued take the year's share; redemptions, bills paid in units, dividends and units held take the share of the line's units that was ever there, so the claim is conserved and never goes below zero;
- the council reads only these records, so it sees the same base as the fund.

It also widens the two loss levers to -100 (off: -50 and -5, as 496c).

**Hand case** (`hand.py`, asserted in `test_erosion_household.py`): 100 of units issued with 80% there is 80; then 100 more with 50% there gives a holding 65% there; 40 redeemed takes 26; held 104 = 80 + 50 - 26. In the walk with no council, a constant share of 0.6 gives every record at 0.6 of the run without loss, and the receipts equal 496c's form.

## What stays outside
- The corporate levy and the replaced revenue do not shrink with the base.
- Concealed wealth and departed wealth are treated alike: untaxed, unrefunded, gone from the records. Hidden wealth would really stay with households; this changes concentration, not either threshold.
- Concentration, burden and per-holder wealth columns are read from per-holder flows with the launch weights. In rate and migration arms they are **not** the households' position after the loss and are not to be quoted.
- A launch loss of 100% cannot run (the household arm needs some non-pension wealth), so 99 is the top.
- A share once gone from the units stays gone; a later recovery in the share (a falling rate) applies to new flows only.

## What is reported
Per line, scenario and rule: the first ladder size that crosses, which threshold, and the year (`short_fail_year`: first year by which over 5% of paths have been short; for completion, year 300, with the median retirement year beside it). A line that never crosses is "not reached", with the largest size run. `taxed_base_pct_gdp_*` gives how much base was really left, since a rate line's size is not the loss realised.

## Cost (S2, one rule)
41 arms x 4 scenarios x 3 seeds = 492 cell-seeds. 560c's cells took 210 to 385 s each, two to a runner: about 24 runner-hours, 32 jobs of about 45 minutes, 19 at once, about 1.5 to 2 hours of clock. The loss arms' time at full size is not measured. The pair dispatch (three sizes and the control) adds 48.

## Ruled
The guru answered S1's two questions (brief 564c, last section): the pair as above; departures at launch built.
