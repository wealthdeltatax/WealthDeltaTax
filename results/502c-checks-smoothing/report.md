# 502c: check rates and smoothing

`run.py` (local, under a minute, no model change) → `tables.md`, `results.csv`. One holder, one asset of 5 through the kernel, one true jump in year 1, 30 years, study schedule. Gain is over an honest holder, as % of the honest holder's tax on the rise, at present value 4.74% unless said. `q` is check rate × catch chance, % a year.

## Headline
- **Declaring the old value until shown is the big gain.** Route C, and Route D under reset timing: 73.9% of the honest tax with no checks, 43.5% at q 5, 28.6% at q 10, 15.3% at q 20 (the same at every jump size and under both assessment rules). At 2.40% discounting: 49.7% and 27.3% at q 0 and 5.
- **A check alone does not remove it.** A check only makes the holder pay, late, what an honest holder paid in year 1. The gain reaches zero only if every year's check is certain. A charge when caught does end it: at q 15.5 with a 25% charge, q 8.5 with 50%, q 23.2 with a levy of 4% a year on the tax caught.
- **The sure revelation matters as much as the check rate.** Shown by a sale in year 10: 34.1% (q 0). Shown at death in year 30: 73.9%. Never checked at death (Route C as the runner has it): 100% with no checks.
- **Spreading a jump gains little under the area rule, but not nothing.** Route C over 10 years, q 5: 11.1%, 6.2% and 0.2% at jumps of 1.6, 3 and 10 times (end-point rule: 15.6, 13.0, 5.3). Shares paid at a low declared price cost more of the holding, which offsets the delay, and at large jumps can outweigh it.
- **Route D with a yearly bill gains nothing by holding the old value.** Its bill is already deferred to death without interest. A check makes the bill due early, so holding then loses (q 5: −116%). Spreading gains a little only under the end-point rule with no checks (4 to 8%).

## Overstating before a known fall (a new finding)
Declared twice the true value in year 9; the value falls back to 5 in year 10; no check.

| Route C, jump 3x | today, end-point | today, area | area with units, cap and floor |
|---|---|---|---|
| Present value | −23.0% | −20.8% | −10.9% |
| Wealth at year 30 | −7.8% | 0.0% | **+14.9%** |

- Under 499c's rules the holder ends richer than an honest one. Checked separately with 499c's `hand.run`, true values 5, 15, 15, 5: honest ends at 5.86, declaring double just before the fall ends at 6.85; under today's area rule both end at 5.00.
- The holder pays in shares just before they fall and gets the refund back in fund units at the value the shares had when received. 499c's grid spiked without a later fall, so did not include this case.
- Present value is negative because it charges the shares at their price on the day they were paid, although they would have fallen anyway. Wealth at year 30 is what the holder has.
- It needs knowledge of the fall. A corrective auction reduces it (wealth gain 14.9% at q 0, 9.8% at q 10) but does not remove it.
- Route D (yearly bill) never gains by this. It can end with a bill larger than the asset (tax on the overstated rise, no refund after an auction, or under the end-point rule a refund smaller than the tax). That part is not collected.

## Windows
| Window, years | 1 | 2 | 3 | 5 | 7 |
|---|---|---|---|---|---|
| Priced asset, gain from the window itself: end-point | 0 | 18.6 | 22.3 | 29.1 | 35.4 |
| Priced asset: area | 0 | 4.5 | 8.8 | 16.9 | 24.3 |
| Route C holding the old value, extra over honest at the same window, area, q 5 | 43.5 | 40.8 | 38.0 | 32.0 | 25.4 |

The window gains are for everyone and are large because the deferral charge and window levy are set to 0 (not calibrated). Self-declaration adds less the longer the window. Over longer windows spreading the jump no longer helps (negative).

## Trigger
The corrective-auction trigger (10, 25, 50%) barely matters: holding the old value leaves a gap over all three. It matters only for slow spreading of small jumps.

## How this departs from the design
- Under the area rule the window only moves the yearly amounts (`window_base overlay`). `delta` would tax the whole window at one rate and undo the rule. The end-point rows use `delta`, as designed.
- The denominator is the honest tax on the rise, so the fall cases have a non-zero scale.
- Wealth at year 30 was added for the overstatement cases.
- Cases: death is a final-year declaration of the true value, with no heir tax. A sale shows the value and the holding continues. Fund units keep a constant value.
- Route D refunds are units only in the kernel; the ruling that the holder may choose cash after a sale or death is 507c.
- Catch chances, triggers and charges are scenario values with no source. The holder knows the future. Collection shortfall arises only in the Route D overstatement case above.

## For the guru
1. The overstate-before-fall gain under units, cap and floor: accept, or a rule (for example, refund no more than the tax the declared rise paid at true value)?
2. Holding until shown is ended by a charge when caught, not by check rate. GOV.B §G.6 has none.
3. Route C is not checked at death in model runs; with no checks that is a 100% gain.
