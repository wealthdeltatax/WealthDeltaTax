# 562c S1: design

No runs, no model change, no driver yet. Extends 543c (`results/543c-declaration-envelope/ext.py`, `design-ext.md`). S2 writes its own driver here and imports 543c's; it edits nothing in 543c.

## 0. Author's rulings (2027-01-01)

| # | ruling |
|---|---|
| A | A yearly figure: the model's rule is the headline (no look at age 0); "treated as 1 year old" and "looked at for certain" beside it. |
| B | A gift is one assessment for each side. At their own assessment date each declares net worth, the giver's with the reduction, and pays tax or gets a refund on that, even when the two are on different windows. No two-step figure. |
| C | Refunds count in lifetime tax paid. The denominator is the honest holder's lifetime tax less refunds (plus fees and charges). Refunds are capped at what was paid, so it is not negative on tax; where it is under 0.1% of opening value (nothing gained, or only state-borne fees) no share is shown, only money. |
| D | Reset only when a refund is paid; "reset after any fall" beside it. |
| E | There is no true value to be wrong about: a declaration is only tested by a flag and an auction, and the auction may confirm it. The spreads proposed are used where numbers are needed (0.10, 0.30, 0.40, 0.35; half beside). |
| tax baseline | Giving is the default way wealth passes. Death cases show the tax of a gift of the same estate on the same date, then what the death route adds or takes away. |
| units | Fund units should follow the fund's return (section 2). |

### Second rulings (2027-01-01, after S3)

| # | ruling |
|---|---|
| F | A new figure is treated as 1 year old for the look chance; this is now the study headline, and the sensitivities are swept around it (age 0, 0.5, 2, looked at for certain; look rate 0.5% to 10%). Ruling A is superseded. The model is unchanged; hand cases and checks keep age 0. |
| G | The gain from declaring high and holding is accepted: the tax is paid up front, and the payoff to the holder depends on inflation nobody can predict. |
| H | A time charge is not wanted. The study instead measures whether not redeclaring raises, lowers or leaves unchanged tax paid and final wealth (`redeclare.csv`; every difference is declares-once minus redeclaring). |

## 1. Definitions

- **Value:** "true value" below means the price an auction would find on that date. It is a modelling device: the holder cannot know it, and no one can unless an auction or sale happens. Nothing here calls a declaration wrong; the only finding is an auction.
- **Claim ratio c:** declared value / that price. c = 1 with no spread is the **honest holder**.
- **Spread** (called errors in the brief): declared = c x true x exp(e). *None:* e = 0. *Random:* e = s z, z drawn at each declaration. *Lean:* e = s z, one z per asset for life. z standard normal, so the median ratio is c (mean log ratio 0; the mean ratio is exp(s^2/2) above c). s as in ruling E. Owner's draws are independent of the bodies' draws and use their own stream. The baseline is always the honest holder with no spread.
- **Holder figure H:** present value of tax less refunds plus fees and charges the holder pays.
- **State figure S:** present value of tax less refunds less fees it bears plus charges.
- **Differences:** holder gain = H(honest) - H(strategy). State difference = S(strategy) - S(honest); **state loss** is its negative part. Positive is better for the side named. Money (GBP m) and share of the honest figure of the same side.
- **Same kind:** same asset type, size, rule, ending, path, draws and rhythm, with truthful figures. Adaptive strategies are also compared with an honest holder who declares once, since choosing when to redeclare is part of the strategy.
- **Present value:** 4.74% and 1.75%, undiscounted beside, by year as 543c (anything after year 30 is discounted as year 31).
- **Neutral band:** the widest unbroken range of c containing 1 where both |holder share| and |state share| are at most 1% (3%, 5%). Read for each spread kind.
- **Look:** one body estimates, blind. **Flag:** that estimate is across the margin. **Auction:** all three are, the same way. **Caught** means auction only. **Catch point:** for each declaration, the chance that an auction is called while that figure stands; the cumulative chance by year; the mean year of first auction among those caught, with the share never caught beside it.
- **Best cheat:** the tested strategy with the highest mean holder gain at 4.74%, all penalties paid. It is the best among those tested, not an optimum. Chosen on one set of paths, scored on another.
- **Reset rhythm:** years between declarations (1 or 5).
- **Threshold:** as the kernel holds it (index 1). Hiding below it is not studied.

## 2. Holder, paths, check

- Route D single holder, one asset, as 543c: study schedule (4% entry, 90% ceiling), horizon 30, grandfathered opening untaxed, refunds in units (unit price grows at the fund's 4.74% a year, not with the asset; 543c's price, which follows the asset, is kept only to reproduce its cells and shown beside), cap "lower of", shares sold after 3 years, death waiver for any reset within 5 years.
- Rules: area and end-point. Types: property, private company, chattels and art, other (543c central sigma). Size: GBP 10m, 100m, 1bn.
- Paths: 543c's 1,000 simulated paths and draws (score set) and its hand paths (flat, doubling, x10, fall to 0.3, x3 and back, volatile). A second 1,000 paths and draws from seed (`rt.SEED`, 562, 1) choose the best cheat.
- Check: 543c's blind three-body rule; margin 1 sigma at entry, 2 after; chance = rate x age. Central: rate 2% a year of age, correlation 0.3, fresh body errors. Variants one at a time: rate 1%, 5%; correlation 0, 0.6; one body error per asset for life; ruling A's two.
- Fee GBP 20k, borne as WDT 4.7. Auction price = true value. Up: taxed. Down: basis moves, no refund.
- After an auction: later declarations are truthful (543c central). "Keeps misstating" beside it.
- The full cross is not run. Central = simulated paths, GBP 10m, sale at 30, both rules, four types; size, ending, check variants and window are varied one at a time.

## 3. Strategies

| name | computed as |
|---|---|
| nine | entry e and later l in {0.5, 1, 2}; figure = ratio x true at entry and at each reset (years 5..25, or 1..29) |
| hold | e in {0.5, 1, 2}; no reset |
| last word | truthful at entry and at the rhythm, then a soft reset at 0.5 x true in the death year, before the death step |
| low gift | gift with agreed figure g x true, g = 0.5 |
| reset when it helps | each year: if true value is below the standing basis by the trigger (0, 10, 25%) and the reset would pay a refund (ruling D), declare true; else nothing |
| high then low | enter at e, hold; at the first year where true value <= 0.9 x true value at entry, or the figure's age reaches 5 or 10, declare l (0.5, 1); then hold |
| best-cheat grid | e, l in {0.25, 0.5, 0.67, 0.8, 0.9, 1, 1.1, 1.25, 1.5, 2, 3, 4} at rhythms 1 and 5; hold at each e; all the above |

Neutral band: c from 0.7 to 1.4 step 0.05, entry and every reset, rhythms 1, 5 and hold, three error kinds.

## 4. Endings and transfers

- **Sale** (year 30): declared at the true price, assessed.
- **Death, heir:** each death case is reported as (gift of the same estate at the death date) + (what the death route adds). Order is (1) deceased's final valuation: auction if no reset within 5 years, else the reset figure stands; (2) estate scrutiny if that variant is on; (3) deceased's tax and any refund settled from the estate; (4) only then the heir receives the rest at the final figure and is taxed on it from the heir's own wealth Q. Death at 30 with sale at 31 (matches 543c); heir cases also death at 20, then sale at 30 or held to 30 (no final event: untaxed gain at the horizon is left unmarked, and a marked figure is shown beside).
- **Heir's own wealth Q:** 0, 10m, 100m, constant. It sets the rate under end-point and the place on the curve under area. Q = 0 uses the kernel's death step; for Q > 0 the driver writes the transfer with `K.assess` on a second book and asserts it equals the kernel's at Q = 0. Heirs are looked at by age of the inherited figure and declare truthfully unless the strategy says.
- **Gift** (year 10; 20 beside): giver's whole asset, one assessment each at their own window (ruling B), refund capped at what the giver paid; recipient (wealth Q) taxed on the agreed figure, which is the basis; recipient sells at 30. Reported: giver, recipient, both together. A gift has no look in the model; the agreed figure is then a standing figure of age 0 for the recipient.
- **Estate scrutiny variant:** the death figure of a waived holder gets a certain look at margin 1 sigma; auction as usual, with fee rule and time charge.

## 5. Variants

- **Time charge** (off by default). Only at an auction whose price is outside the margin and above the figure. Base: the extra tax on the corrected value, never the value gap. r = 4.74% (the fund's central return, which the lien carries). n = years since the value was last proven: sale, auction, or unchallenged entry declaration (nobody verified it), not the last reset.
  - *On each year's shortfall* (proposed headline): with T_s the tax the true value at year s would add over the standing figure, charge = sum over s of (T_s - T_{s-1}) x ((1+r)^(t-s) - 1), floored at 0.
  - *On the total at discovery:* T_t x ((1+r)^n - 1). Shown beside, and the difference.
  - *n / 2:* the total with half the years.
  - Example: 10 becomes 20 at year 5, auction at year 10, entry unchallenged. Extra tax 7.366. Each year's shortfall: 7.366 x (1.0474^5 - 1) = 1.919. Total at discovery: 7.366 x (1.0474^10 - 1) = 4.339. n/2: 1.919.
  - No double charge: the model charges no window interest (3.7). At a 5-year window the charge stops where window interest would start (the figure's assessment date).
- **Window 5:** resets are declarations on assessment day, so they fall only at years 5, 10, ..; **rhythm 1 becomes rhythm 5**. Sale, auction, death are assessed at the next window end at the rate there. The driver delays the assessment; no interest. Run for: best cheat, hold 2, every-5 at 0.5, high then low.
- **Matched paths:** 10 to 20 at year 10 by (i) steady growth, (ii) one jump at year 5, (iii) 30 at year 5 then 20 at year 8. Honest, reset yearly, every 5, or held; both rules; tax, refunds, present value, end wealth.
- **Route A or B asset, windows 1, 3, 7:** same three paths; the driver calls `K.assess` at window ends on an `A` book, tax paid from the asset. From reading the kernel this needs no change under `model/`; S2 confirms it or works it by hand.

## 6. Hand cases

Area rule, one asset, no other wealth, no fee, GBP m. F(W), the area under the rate curve: F(5) 1.780, F(8) 3.577, F(10) 4.901, F(15) 8.470, F(20) 12.267 (evaluated with `core/schedule.area_function`; everything else is arithmetic). Discount at 4.74%: d5 .7933, d6 .7574, d10 .6293, d20 .3960, d31 .2380. **Looks are left out unless said**, so these are "if never called" figures. Units grow at 4.74% a year.

### 1. Hold
Enter at 20 on a true 10; 20 from year 5; sale at 20, year 10.
- Honest (10 held): F(20) - F(10) = 7.366 at year 10.
- Hold 2: F(20) - F(20) = 0. Gain 7.366; PV **4.635** (1.75%: x .8407 = 6.192). State loses the same.
- Hold 0.5 (declares 5): F(20) - F(5) = 10.487. Loses 3.121.
- With the entry look (1 sigma, correlation 0.3): chance of auction for hold 2 is property 1.00, private company 0.77, art 0.52, other 0.63 (honest 0.036). A call puts the basis back to 10; the holder pays the fee. Art, expected PV gain: 0.48 x 4.635 - 0.52 x 0.02 = **2.22**. Later looks are not in this figure.

A gain from a high figure is only money in hand once the asset is sold or borrowed against. A sale shows the price, but a price at or below the declaration is not taxed and is not corrected, so hold 2 keeps its gain through the sale. Borrowing is not modelled, and no rule read here (WDT 4) makes a lender's valuation a check.

### 2. High then low
Enter at 20; 10 to year 5; 8 from year 8; 15 at sale, year 10. Trigger at year 8 (true <= 9), reset to true (8).
- Refund 0 (nothing paid). Basis 8. Sale: F(15) - F(8) = 4.893.
- Honest, same timing (10, then 8): also 4.893. Gain **0**.
- Honest holding 10: F(15) - F(10) = 3.569. Against this the strategy **loses 1.324** (PV 0.833).
- Hold 20 without the reset: sale below the figure, refund capped at 0: pays 0.
So the low leg throws the high figure away. It can only pay through fewer looks (a younger figure), which the run measures.

### 3. Last word
Enter at 10; 20 from year 5; no reset until death in year 30; heir (Q = 0) sells at 20 in year 31. Flows at d31.

| | deceased pays | heir receives, pays | heir's sale | total tax | heir ends with |
|---|---|---|---|---|---|
| honest (death auction finds 20) | 7.366 | 12.634 at 12.634; F = 6.745 | 0 | 14.111 | 5.890 |
| low reset to 10 (0.5) in year 30 | 0 (no change; waived) | 20 at 10; F(10) = 4.901 | heir keeps 0.7549 of the asset: basis 7.549, worth 15.099; F(15.099) - F(7.549) = 5.253 | 10.154 | 9.846 |

Gain 3.956, PV **0.941**. Both rows include the heir's tax on receipt and at the later sale. The low reset leaves the deceased paying 0 instead of 7.366; the heir pays 10.154 instead of 6.745; net 3.956 less.

Against the default of giving (the same estate, 20, given on the same date; giver refund 0, recipient pays F(20) = 12.267; PV at d31 2.919):

| | gift of the same estate | death route adds | total | PV of the addition |
|---|---|---|---|---|
| honest | 12.267 | +1.844 | 14.111 | +0.439 |
| low reset | 12.267 | -2.113 | 10.154 | -0.503 |

No look: the figure is new (ruling A). Estate scrutiny at margin 1 sigma would call it with the entry chances above.

### 4. Gift
Giver entered at 10 and never paid; 20 at year 10; gift; recipient (Q = 0) sells at 20 in year 20. Giver: one net change 10 to 0, refund 0 (nothing paid).

| agreed figure | recipient at year 10 | recipient at year 20 | total | PV |
|---|---|---|---|---|
| 20 (honest) | F(20) = 12.267; keeps 7.733 | 0 | 12.267 | 7.720 |
| 10 (0.5) | F(10) = 4.901; holds 15.099, basis 7.549 | 5.253 | 10.154 | 5.165 |

Gain PV **2.555**. The agreed figure moves nothing for the giver.

### 5. Reset only when it helps
10; 20 from year 3; 8 from year 6; 20 at sale, year 10.
- (a) Nothing paid. Reset at year 6 would refund 0 and set the basis to 8: sale then pays F(20) - F(8) = 8.690 against 7.366 quiet. Loses 1.324 (PV 0.833). The rule does not reset.
- (b) The same holder after paying 7.366 at year 3 (an auction), asset left 12.634. Year 6, value 5.054: reset refunds F(12.634) - F(5.054) = 6.745 - 1.809 = 4.936 in units (under the cap). Units are part of net worth, so their growth is assessed each year: 0.160, 0.162 and 0.165 in years 7 to 9. Year 10, sale at 20: 5.698, units pay first (the driver, as 543c's, takes the year's unit gain and then the declaration as two assessments; as one it is 5.711). Quiet instead: 0.
  Reset against quiet: **-0.184** in present value (1.75%: -0.766; undiscounted -1.249). With the unit price held constant it would have been +0.273. (Corrected in S2: the first figure, -0.210, left out the yearly assessments.)

## 7. What the model cannot represent

- A single asset: no portfolio, no behaviour of other holders, no fund: the unit price is a fixed 4.74% a year, with no fund losses, discount or empty long reserve. The driver sets `book.price` before each year; no change under `model/`.
- Values move once a year. No look within the year; triggers act yearly.
- The owner's "true value" is the auction price: no thin market, no no-bid, no deterred bidders (543c had price 0.8; not repeated).
- A flag is a chance, not a drawn event; the holder never learns of it or reacts.
- Strategies are fixed rules using only the past; none is optimised over the future. The grid maximum is not a global optimum.
- Borrowing against an asset, and any valuation a lender makes.
- Gifts are not looked at; splitting, timing a gift to a fall, and giving before death as a habit are not tested.
- No window interest; no liquidity limit or private borrowing; tax is paid from the asset.
- sigma and the look rate are judgement, not measurement (545r).
- Hiding below the threshold (11.4).

## 8. Reproduction and checks (S2)

- c = 1, no error: gain exactly 0 (paired lines), asserted.
- 543c cells (with 543c's unit price): `declares once` and `every 5 years`, 543c's ratios, size 10, area, sale, central: holder gain and state position equal `state.csv` to 1e-9.
- The five hand cases asserted in the driver with looks off.
- Every headline row in CSV with GBP m, share, median, 5th, 95th percentile, share of paths where the holder gains and where the state loses, at the three discount rates.

## 9. Report tables (empty)

Each cell: holder gain / state difference, share of the honest figure (GBP m).

### T1 Neutral band (widest claim ratio range)
| type | rule | rhythm | spread | within 1% | within 3% | within 5% | side that binds |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### T2 Strategies
| strategy | rhythm | type | rule | discount | holder: money, share | state: money, share | median | p5 | p95 | paths holder gains | paths state loses | auction ever |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | |

### T3 Best cheat (chosen on set 1, scored on set 2)
| type | rule | size | strategy chosen | gain on choosing set | gain on scoring set, 4.74% | same, 1.75% | same, none | state loss | p5 | p95 |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |

### T4 Catch point
| type | strategy | declaration (year) | claim ratio | first-body look | flag | auction while it stands | cumulative auction by year 1, 5, 10, 20, 30 | mean year if caught | never caught |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### T5 Area against end-point
| strategy | type | area: holder / state | end-point: holder / state | difference |
|---|---|---|---|---|
| | | | | |

### T6 Endings and paired transfers
| ending | Q | strategy | giver or deceased | recipient or heir | together | of which gift of same estate | added by death route | state |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### T7 Time charge and estate scrutiny
| strategy | type | off | yearly shortfall | total at discovery | n/2 | estate scrutiny | scrutiny and charge |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### T8 Check variants (best cheat and hold 2)
| type | strategy | central | rate 1% | rate 5% | rho 0 | rho 0.6 | body errors for life | new figure as 1 year old | new figure looked at | keeps misstating |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |

### T9 Window 5 against 1
| strategy | type | rule | window 1 | window 5 |
|---|---|---|---|---|
| | | | | |

### T10 Matched paths
| asset | path | rule | holder | window | tax | refunds | PV of net | end wealth |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

### T11 Sizes and hand paths (rising, flat, falling)
| strategy | type | size or path | holder: money, share | state: money, share |
|---|---|---|---|---|
| | | | | |
