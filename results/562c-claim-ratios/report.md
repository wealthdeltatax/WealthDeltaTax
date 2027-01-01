# 562c: How far a declaration can sit from value, and what the best cheat gains

Run [53122060307](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/53122060307) (commit `8ad1e18d`, nine jobs; each job log prints its artifact sha256). Design and the author's rulings: `design.md`. All tables: `tables.md`. Raw rows: `cells.csv.gz`, `catch.csv`, `handpaths.csv.gz`, `matched.csv`.

## In short

1. **For property, cheating gains little.** An opening figure far from value is auctioned at once. The best tested cheat (true at entry, then 0.67 of value every year) gains 3.7% of lifetime tax (GBP 0.25m on 10m) at 4.74%, and loses at 1.75%.
2. **For the harder assets, the best cheat is to declare high once and hold:** +8.0% (private company, 1.5 x), +9.2% (other, 1.5 x), +11.1% (chattels and art, 2 x). It gains at all three discount rates. The state loses about the same.
3. **A yearly figure is never looked at** under the modelled rule (look chance rises with the figure's age). The yearly low declarer depends on this: give a new figure any real chance of a look and the gain mostly or wholly goes.
4. **Area against end-point makes little difference** to either boundary. This study does not settle the choice.
5. **The time charge, as specified, falls hardest on honest owners who declare once and leave it**, because their figures go stale. On 10m it is GBP 4.1m to 6.3m (on the total), against 6.7m of tax.
6. **Estate scrutiny closes most of the last-word gain.**

Throughout: one asset of GBP 10m held 30 years and then sold, area rule, present value at 4.74%, look rate 2% a year of age. "Value" means the price an auction would find. "Share" is the difference as a share of the honest holder's lifetime tax less refunds plus fees. Figures are averages over 1,000 paths and 4 draws.

## Neutral band

The widest unbroken range of claim ratios in which holder and state both stay within the level. No spread; `+` and `-` mark the edge of the tested grid (0.70 to 1.40).

| type | declares | within 1% | within 3% | within 5% |
|---|---|---|---|---|
| property | every year | 0.90 to 1.15 | 0.85 to 1.40+ | 0.80 to 1.40+ |
| property | once | 1.00 only | 0.90 to 1.40+ | 0.85 to 1.40+ |
| private company | every year | 0.80 to 1.10 | 0.70- to 1.25 | 0.70- to 1.40+ |
| private company | once | 1.00 only | 0.90 to 1.10 | 0.85 to 1.20 |
| chattels and art | every year | 0.75 to 1.10 | 0.70- to 1.25 | 0.70- to 1.35 |
| chattels and art | once | 1.00 only | 0.90 to 1.10 | 0.85 to 1.20 |
| other | every year | 0.75 to 1.10 | 0.70- to 1.25 | 0.70- to 1.35 |
| other | once | 1.00 only | 0.90 to 1.10 | 0.85 to 1.20 |

- Property's band is open on the high side because a high opening figure is auctioned back to value at once.
- **A declaration that scatters around value is not neutral when made every year.** With a median exactly on value and the owner's spread as assumed, the holder pays more: property 4.0%, private company 24%, chattels and art 32%, other 28% of lifetime tax. Each high year is taxed at once and comes back later, in units and only up to the cap. For the last three, some bills exceed the holding (private company 2%, other 7%, art 14% of lines), which the model does not collect, so those costs are understated.
- With one spread held for life (`lean`), the yearly cost is 0.5% to 3%. Declared once, it is under 1%.

## Best cheat

Chosen on one set of paths, scored on another. It is the best among the strategies tested (ratios 0.25 to 4, and the adaptive ones), not an optimum. The state loses what the holder gains, to within 0.1 of a point.

| type | strategy | gain 4.74% | 1.75% | undiscounted | 5th / 95th percentile (GBP m) | end wealth, honest / cheat (GBP m) |
|---|---|---|---|---|---|---|
| property | true at entry, 0.67 yearly | +3.7% | -11.7% | -22.6% | -0.66 / +1.00 | 14.1 / 15.6 |
| private company | 1.5 at entry, held | +8.0% | +3.5% | +1.1% | -0.46 / +2.21 | 15.5 / 17.9 |
| chattels and art | 2.0 at entry, held | +11.1% | +6.5% | +3.9% | -0.20 / +3.38 | 15.6 / 18.9 |
| other | 1.5 at entry, held | +9.2% | +4.1% | +1.4% | -0.64 / +2.42 | 15.5 / 18.3 |

- **The yearly low declarer is only deferring tax.** What is deferred stays invested and is taxed when it grows. So it pays more tax in money and still ends richer; its gain depends entirely on the discount rate.
- **Declaring high and holding** raises the basis, so later growth up to that figure is untaxed. Only a downward auction removes it. For art, 27% are never auctioned.
- **A low opening figure does not pay.** The opening value is untaxed, so declaring it low adds to the taxable rise later (declaring half and holding: about 12% to 13% worse).
- **Adaptive strategies add little.** A holder who stays quiet has paid nothing and has nothing to reclaim. High-then-low and reset-when-it-helps add little to simply holding high (property: high at 1.25, low at year 5, gains 1.0%).
- **Size:** the property yearly cheat shrinks from 3.7% at 10m to 1.3% at 1bn. The art high-and-hold gain stays about 11% to 12%.
- **Window of 5 years:** the yearly cheat falls (property 3.7% to 2.0%); high-and-hold is unchanged.

## Catch point

Only an auction counts. Looks and flags are routine.

| | property | private company | chattels and art | other |
|---|---|---|---|---|
| honest opening figure: flagged by one body / auctioned | 32% / 3% | 32% / 3% | 32% / 3% | 32% / 3% |
| opening figure 2 x, held: auctioned by year 1 | 100% | 78% | 52% | 64% |
| the same: ever auctioned | 100% | 92% | 73% | 83% |
| 0.85 declared once: ever auctioned; mean year if caught | 100%; 5 | 93%; 14 | 86%; 17 | 90%; 16 |
| true at entry, 0.5 every 5 years: ever auctioned | 67% | 43% | 24% | 33% |
| true at entry, 0.5 every year: auctioned after entry | never | never | never | never |

Per-declaration chances and cumulative chances by year: `tables.md` T4 and `catch.csv`.

**Check variants** (`tables.md` T8): look rate 1% or 5%, correlation 0 or 0.6, and body errors fixed for life move the property and yearly results by under a point and the art high-and-hold gain between +9% and +13%. The exception is the new figure: treated as one year old, the property cheat falls from +3.7% to +1.0%; looked at for certain, it becomes -5.6%.

## Death and gifts

Each death case is shown as a gift of the same estate on the same date plus what the death route adds (`tables.md` T6). For property, an honest holder declaring once pays 6.90m (present value) by gift and 1.88m more through death.

- **Last word** (truthful yearly, then a low reset just before death): +5.5% (GBP 0.47m). Declared once and then reset low at the end: -0.4% for property, +1.5% for art, because the death auction it avoids is often the same correction.
- **Yearly 0.5 throughout, ending in death:** +13.3%. The heir is worse off and the deceased much better.
- **Low gift figure** (half of value, year 10): for property and art the recipient gains 4.8% to 5.4% at 4.74%, 8% to 9% if the recipient already holds 100m, and the giver nothing. Undiscounted it costs them 14% to 20% more tax: deferral again.

## Area against end-point

Shares differ by about a point or less in most cells (`tables.md` T5). End-point is slightly harsher on low declarers (property, yearly 0.5: +2.7% against +3.1%) and slightly kinder to high-and-hold (art: +11.5% against +11.1%). On the matched paths (10m to 20m), both rules tax a steady rise less the oftener it is assessed: an asset assessed every 7 years pays 6.59 against 5.57 yearly under area, and 6.80 against 5.60 under end-point.

## Time charge and estate scrutiny

Charge paid, present value, GBP m on 10m (area):

| holder | property: yearly / total / half | art: yearly / total / half |
|---|---|---|
| honest, declares once | 1.29 / 4.13 / 1.75 | 1.70 / 6.34 / 2.43 |
| honest, every 5 years | 0.09 / 0.41 / 0.16 | 0 / 0 / 0 |
| honest, every year | 0 / 0 / 0 | 0 / 0 / 0 |
| declares half, once | 0.84 / 2.70 / 1.14 | 1.73 / 4.63 / 1.85 |

- *Yearly* accrues on each year's shortfall; *total* on the whole extra tax for all the years since proof; *half* is the total with half the years. For those who declare once, total is about 2.7 to 3.7 times yearly.
- **Does it stop "declare low and wait"?** It bites the every-5 low declarer (property: -0.14m becomes -1.23m yearly, -2.43m total). It does nothing to the yearly low declarer, who is never auctioned after entry. A low entry figure is auctioned at once, so it accrues nothing.
- **It raises the relative gain from declaring high** (art 2 x: +0.74m becomes +1.37m yearly), because the honest comparator pays it and the high declarer does not.
- The unchallenged entry declaration is used as the starting point although nobody verified it. No window interest is charged by the model, so nothing is charged twice.

**Estate scrutiny** (a certain look at the death figure, margin 1 sigma): the property last-word gain goes from +5.5% to -0.4%, art from +5.5% to +2.2%. The yearly 0.5 declarer goes from +13.3% to -0.8% (property) and +5.0% (art).

## Checks

- Claim ratio 1 with no spread gains exactly zero (asserted).
- 543c: equal line by line on 1,000 paths with 543c's unit price; 112 of 112 `state.csv` figures match.
- The five hand cases in `design.md` are asserted in the driver. Case 5 was corrected in S2 (units are assessed every year).
- The split death step equals the kernel's `step_death` when the heir has no other wealth.
- Each CSV row carries median, 5th and 95th percentiles and the share of paths where the holder gains and the state loses.

## Limits

- One holder, one asset, no portfolio, fund behaviour or borrowing. Units grow at a fixed 4.74%.
- A bill larger than the holding is recorded and not collected. It is zero for every strategy in the best-cheat table; check `unpaid_share` before quoting a high-ratio or yearly-spread row.
- The look rate, the sigmas and the owner's spread are judgements, not measurements.
- Strategies are fixed rules. Gifts have no look. Timing a gift to a fall, and hiding below the threshold, are not studied.
- `charge_levels.csv` was made in the session (seconds), with the runner's seeds; everything else comes from the run.

## For the author

1. **A new figure is never looked at.** Whether any new declaration should carry a small look chance decides the yearly low cheat.
2. **High-and-hold is the larger cheat** for hard-to-value assets, and nothing tested removes it (the charge raises it; estate scrutiny acts only at death).
3. **A time charge would need a way not to hit stale honest figures**, or it mainly taxes people for not redeclaring.
