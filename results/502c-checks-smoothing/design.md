# 502c S1: check rates and smoothing, design

No run and no model change. Plan: `run.py --plan`. S2 starts after 499c.

## Question
How much do the chance of a check and the freedom to spread a jump favour a self-declared asset over a priced one?

## Method
One holder, one asset, run through the model's kernel (not the whole economy): 5m at entry, one true jump in year 1, then flat (and, for overstatement, one fall in year 10), 30 years to death. Study schedule, threshold index 1.

**Checks are drawn as years, not as shares.** The kernel's `lam` reveals a share of the asset each year, which on one holder under a curved schedule is not the same as a chance. So each cell runs the holder once for each first-check year (1 to 30, and never) and the results are weighted by p(1-p)^(k-1). After a check the holder declares honestly. Check rate, catch chance and cost are then weights on the same runs.

**Kept apart**

| | values | in the code today |
|---|---|---|
| chance of a check, p | 0, 1, 2.5, 5, 10, 20% a year | 5% (I-D14a, I-D14b), as the share revealed |
| chance it catches the misstatement, d | 50, 100% | not modelled (100%) |
| cost when caught, on top of the tax | 0, 25, 50% of the tax short | none |
| sure revelation | death; sale in year 10; neither | death (A, B, D). Route C is **not** checked at death in model runs |

With d below 1 a check that misses does not end the strategy: the first *successful* check arrives at rate p x d. That treats checks as independent, which is an assumption (the review says so too).

**Strategies.** Honest (the control); the jump declared evenly over 2, 3, 5, 7 or 10 years; held at the old value until shown; overstated before a known fall. Route A is priced: honest only. Route D under `reset` timing has no yearly bill, so its strategy is the reset year.

**Windows.** 1, 2, 3, 5, 7 years, `window_base delta`, for every route including A, because a household elects one window for its whole portfolio. So the table separates two things: what a window gives everyone, and what self-declaration adds to it (self-declared minus priced at the same window). Route D is not windowed.

**Rules.** `endpoint`, `area`, and `area` with 499c's cap and floor (S2 only).

## Measure
Gain = present value of net tax when honest minus under the strategy, weighted over check years, as a share of the honest tax; at 2.40% (safe) and 4.74% (fund). Report: gain by check rate, route, jump and window; and the check rate at which each gain reaches zero.

Under `area` without caps the sum of assessments is the same however a rise is split, so smoothing should only move payments in time. The table shows whether that holds once caps, the window rule and discounting apply.

## Checks by route (GOV.B §G; replaces the table above where they differ)

**Route D: the corrective auction.**
- It fires only for an outlier: one body flags and both others, blind, find the gap over a trigger. So a gap under the trigger is never caught; triggers 10, 25, 50% (the paper leaves it unset). `p` is the yearly chance an over-trigger gap is flagged, `d` that both corroborate.
- The auction price is taken as the true value (no-bid and thin bidding not modelled).
- **Not symmetric.** Under-declared: tax on the rise in that year. Over-declared: the basis falls with **no refund**. The kernel's `verify_down='reset'` is this rule; no run sets it.
- No penalty, fees at cost. Once the two estimates are sealed a reset cannot get out of it.
- Death always auctions (symmetric refund) unless a recent reset waives it. A voluntary hard reset is symmetric, so an over-declarer's way out is to reset before being flagged.

**Route C: can be auctioned** (author, 25 December, in session; the paper says otherwise). As Route D, except that a part of the holding can be sold, the asset being fungible. S2 takes the auction price to set the value of the whole holding, with the same trigger and no-refund rule (both assumed). If it rebased only the part sold, the check would be weaker.

**What the model of the whole economy does.** `lam_D` reveals a share of D each year, but every run declares D honestly, and under `reset` timing neither is read. So no run so far contains the corrective auction. That is harmless for honest-declaration runs and no evidence about misdeclaration.

**To test, not assume.** Under `area` the tax on a rise adds to the same total however it is split, so a caught under-declarer should pay what an honest holder paid, only later: with no charge the auction may not deter under-declaring at all. GOV.B §G.4 argues the lump sum costs more, which belongs to the end-point rule. Caps, the threshold index and interim falls can break the equality.

## Author's rulings (25 December, in session)
- A corrective auction that raises a value makes the tax due **that year**: a new basis is set. This holds for Route D's reset timing too.
- A part-auction of Route C sets the value of the whole holding.
- A council-set time levy or fee on the auction is likely, for time value and threshold drift, calibrated later. Optional and low priority in S2: sweep it as a yearly rate on the tax caught, 0, 1, 2, 4%.
- Tax lost to collection is an accepted risk: a holder can only escape it by ending up poorer, which is intended. S2 reports it and does not count it as a flaw.

## Choices made here (change before S2 if wrong)
1. A single holder, not the whole economy: the question is the holder's incentive. Revenue effects are 478c's.
2. Catch chances and triggers are scenario values with no source. A cost when caught above 0 is not in the design (GOV.B §G.6) and is shown only as a what-if.
3. The holder knows the future jump and fall (the most favourable case for strategy).
4. No penalty beyond the cost above, and no targeted checks: a targeted rate is read off the higher p rows.

## Needs from 499c
The cap, the floor and the refund form, which set what an overstatement before a fall can gain.
