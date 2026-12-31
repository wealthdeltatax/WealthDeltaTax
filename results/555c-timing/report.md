# 555c: what a holder gains by timing a declaration, area against end-point

Run 52924454842 (brief 555c, commit 400ccb94; sha256 of `gains.csv` cbd9559393b9d743..., of `tables.md` 4dce5bece3ff4b85...). Tables: `tables.md`; every strategy, size and path: `gains.csv.gz`; strategies and choices: `design.md`; hand cases: `hand.md`. Model results under named paths, not forecasts.

Figures are per cent of the opening value against an honest holder, GBP 10m on 1,000 market paths, unless said. "With checks" (sigma 0.30) is the central answer; "without" is the bound. PV is tax less refunds and owner fees at 4.74%.

## Answer
**Which rule rewards timing more depends on the measure, and at GBP 10m the difference between the rules is small beside the gap between the measures.**

| best strategy needing no foresight | area | end-point | more under |
|---|---|---|---|
| PV, with checks | +1.89 | +2.39 | end-point, by 0.5 |
| PV, without checks | +2.02 | +2.52 | end-point, by 0.5 |
| end wealth, with checks | +23.6 | +22.2 | area, by 1.4 |
| end wealth, without checks | +81.4 | +74.5 | area, by 6.9 |

(End wealth is per cent of the honest holder's wealth after the sale in year 60, not of the opening value.)

- **In present value**, the best is declaring only on rises, against a five-yearly holder: the only sizeable gain. Against a yearly holder it is +0.36 (end-point) and -0.46 (area). Holding, or declaring once on a set date, loses under both rules (-2.7 to -3.3 against yearly; -0.4 to -1.2 against five-yearly).
- **In end wealth**, bunching pays under both rules: holding to the sale ends 23.6% (area) and 22.2% (end-point) ahead of declaring yearly, with checks. The share of paths that gain in PV is only about half.
- **Strategy by strategy** (22 timing strategies), area gives the higher gain (or the smaller loss) in 18 in PV and 19 in end wealth.
- **Why the measures differ** (`hand.md`): tax paid later is paid on a larger sum, so it is more in PV at 4.74%, while the money kept grew faster than 4.74% on many paths.

## Declaring high just before a fall
- **On market paths it does not pay under either rule, even knowing the peak:** best -0.64 (area), -0.69 (end-point), at 1.25 times in the peak year; at twice, -12.5 and -12.8. About one path in four gains.
- **On a hand path it can:** "fall, recover" gives +13.1 and +13.8 with foresight. "Jump, held, fall" loses 54 and 40. These are single paths, not probabilities.

## By size and path (no foresight, PV, with checks)
| | area | end-point |
|---|---|---|
| GBP 0.5m | +1.02 | +3.65 |
| GBP 2m | +1.28 | +2.74 |
| GBP 10m | +1.89 | +2.39 |
| GBP 100m | +1.95 | +2.00 |
| GBP 1,000m | +1.96 | +1.96 |
| rise x2, fall back | +20.3 | +24.3 |
| jump, held, fall | +83.3 | +103.7 |

- The rules converge as the holder grows: both sit near the ceiling rate.
- Without checks at GBP 0.5m the order reverses (area +6.0, end-point +3.8).

## The checks
- They barely move the PV figures and cut the end-wealth gain from holding by two thirds or more (81 to 24 under area).
- The three sigmas (0.10, 0.30, 0.40) keep the order of the rules on the headline PV figure.

## The state's side
- At 4.74% the state loses about what the holder gains (best PV strategy: -1.89 area, -2.39 end-point).
- At lower discount rates it loses far more on that strategy: -19 and -18 at 1.75%, -49 and -45 undiscounted. The holder's undiscounted gain is of the same size; a few very large paths weigh in it.

## Low or high at entry, later, or both (not timed)
Yearly declarers, with checks, PV over 60 years (30 years and undiscounted in `tables.md`):

| | area | end-point |
|---|---|---|
| 0.5 at entry, then honest | -2.6 | -2.8 |
| honest, then 0.5 | +2.5 | +2.9 |
| 0.5 throughout | -1.2 | -1.3 |
| 2 at entry, then honest | -0.1 | -0.1 |
| honest, then 2 | -7.3 | -6.6 |

- **The gain from a low figure sits after entry**, not at entry: a low entry figure makes the return to the truth a taxed rise.
- Without checks, 0.5 throughout gains (+2.4 area, +2.8 end-point); with them it loses, the entry check catching it.
- A high entry figure with honest later declarations is close to nothing in PV for a yearly declarer.

## A paper fall from an honest entry figure
The basis falls to the low figure in full. The refund is capped at tax paid and not had back, and by the floor, so after a grandfathered entry nothing is refunded and the return to the truth is taxed again. The cap agrees with `WDT.md` 5.3. Section 5 does not say whether the basis moves by the whole fall when the refund is capped (4.7 says so for an auction). Under end-point the code's floor is `(X - start) x tau(X)`, not the area formula of 5.4. Detail: `design.md`.

## What a holder would need to know
- **Declare on rises, on falls, after a turn:** the past only.
- **Hold, or declare once on a date fixed in advance:** nothing, but the gain is in end wealth and varies widely (5th percentile of PV about -35% of the opening value for holding, with checks).
- **Declare at the peak, or high just before a fall:** the peak, which is not known. These are upper bounds.

## Limits
- One Route D asset, sold in year 60; no death or heir. Declaring in any chosen year assumes the annual window (accepted by the guru, 2026-12-31).
- 543c ran the refund floor from the entry figure and without the threshold floor; this run uses the earlier low and the floor, so the two are not like for like.
- "Best" is the best of the strategies listed, picked on the same paths it is measured on; a holder could do better with another rule.
- Standard errors of the headline PV gains are about 0.2; the error of the difference between rules (same paths and draws) was not computed.
- Over the first 30 years alone holding looks far better, because the tax still to come is not counted.
- Why declaring only on rises gains against the five-yearly holder was not traced.
