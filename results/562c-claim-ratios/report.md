# 562c: How far a declaration can sit from value, and what the best cheat gains

Run [53134103480](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/53134103480) (jobs 0 to 7; the checks job failed on a one-line fault in the matched-path table and was re-run in the session). Design and the author's rulings: `design.md`. All tables: `tables.md`. Raw rows: `cells.csv.gz`, `redeclare.csv.gz`, `catch.csv`, `handpaths.csv.gz`, `matched.csv`.

A new figure is looked at as if it were 1 year old (the author's ruling F; the model itself gives it no look). Sensitivities are swept around that.

## In short

1. **Not redeclaring: more tax in money, about the same in present value, more wealth at the end.** An honest owner who declares once and then leaves it, against redeclaring every year, pays GBP 3.5m to 6.0m more tax on 10m, the same within 0.1m at 4.74%, and ends GBP 1.0m to 1.5m richer (sale at year 30).
2. **That wealth gain depends on the ending.** Through death it is about nil (declared to the end) or negative (death at year 20, heir keeps the asset).
3. **For property, cheating gains little:** the best tested (1.1 x at entry, 0.9 x every 5 years) gains 2.9% of lifetime tax at 4.74% and loses at 1.75%.
4. **For the harder assets, the best cheat is to declare high once and hold:** +8.0% (private company, 1.5 x), +9.2% (other, 1.5 x), +11.1% (chattels and art, 2 x). It gains at all three discount rates. The author accepts this (ruling G).
5. **The yearly low declarer depends heavily on the look at a new figure** for property: 0.5 every year goes from +3.1% (no look) to -0.8% (1 year old) to -9.9% (always looked at).
6. **Area against end-point makes little difference.** This study does not settle the choice.
7. **Estate scrutiny closes most of the last-word gain.**

Throughout: one asset of GBP 10m held 30 years and then sold, area rule, present value at 4.74%, look rate 2% a year of age. "Value" means the price an auction would find. "Share" is the difference as a share of the honest holder's lifetime tax less refunds plus fees. Figures are averages over 1,000 paths and 4 draws.

## Not redeclaring

Truthful figures. Declares once, MINUS redeclares every k years, GBP m on 10m, sale at year 30 (`tables.md` T12).

| type | against | tax paid | tax, PV 4.74% | tax, PV 1.75% | final wealth | 5th / 95th | paths ending richer |
|---|---|---|---|---|---|---|---|
| property | every year | +3.5 | +0.05 | +1.7 | +1.0 | -0.7 / +2.8 | 91% |
| property | every 5 | +2.1 | +0.02 | +1.0 | +0.4 | -0.4 / +1.6 | 86% |
| private company | every year | +5.1 | -0.03 | +2.3 | +1.4 | +0.0 / +3.2 | 95% |
| private company | every 5 | +3.6 | -0.06 | +1.6 | +0.7 | -0.1 / +2.0 | 93% |
| chattels and art | every year | +6.0 | -0.05 | +2.7 | +1.5 | +0.0 / +3.5 | 95% |
| chattels and art | every 5 | +4.6 | -0.07 | +2.0 | +0.9 | -0.1 / +2.2 | 94% |
| other | every year | +5.5 | -0.03 | +2.5 | +1.5 | +0.0 / +3.3 | 95% |
| other | every 5 | +4.1 | -0.06 | +1.8 | +0.8 | -0.1 / +2.1 | 94% |

- **Why both rise:** the tax is paid later, mostly at the sale, so more money stays invested meanwhile. The later bill is larger in money and worth about the same at 4.74%, the rate the units grow at. At a lower discount rate the state's extra money is worth something (1.75% column).
- **Leaving it is not the same as never being assessed.** The figure ages, gets looked at more often and may be auctioned. A higher look rate shrinks the gain: property +1.6 at 0.5% a year, +1.0 at 2%, +0.4 at 10%.
- **Falls reverse it.** On a path that triples and comes back, the owner who declares once pays more tax and ends poorer (property -3.6, private company -1.6), probably because an auction near the peak taxes the rise and the refund comes late (T12d). On a steady rise he pays more and ends slightly richer.
- **Through death** (T12c), against every year: death at year 30, property -0.1, art 0.0; death at year 20 with the heir never selling, property -0.4, art -0.5. A gift at year 30: property +0.4, art +0.2.
- **Window of 5 years:** the wealth gain is larger (property +1.5, art +2.0) and the present-value tax slightly lower.
- Other ratios and owner's spreads: T12b.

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
| property | 1.1 at entry, 0.9 every 5 years | +2.9% | -2.2% | -5.1% | -0.30 / +0.89 | 14.7 / 15.6 |
| private company | 1.5 at entry, held | +8.0% | +3.5% | +1.1% | -0.46 / +2.21 | 15.5 / 17.9 |
| chattels and art | 2.0 at entry, held | +11.1% | +6.5% | +3.9% | -0.20 / +3.38 | 15.6 / 18.9 |
| other | 1.5 at entry, held | +9.2% | +4.1% | +1.4% | -0.64 / +2.42 | 15.5 / 18.3 |

- **The yearly low declarer is only deferring tax.** At 4.74%, true at entry then 0.67 every year gains 1.0% for property and about 3.6% for the others; at 1.75% it loses 9% to 12%.
- **Declaring high and holding** raises the basis, so later growth up to that figure is untaxed. Only a downward auction removes it. For art, 27% are never auctioned.
- **A low opening figure does not pay.** The opening value is untaxed, so declaring it low adds to the taxable rise later (declaring half and holding: about 12% to 13% worse).
- **Adaptive strategies add little.** A holder who stays quiet has paid nothing and has nothing to reclaim.
- **Size** (yearly, true then 0.5): property goes from -0.8% at 10m to -3.9% at 1bn. The art high-and-hold gain stays about 11% to 12%.

## Catch point

Only an auction counts. Looks and flags are routine.

| | property | private company | chattels and art | other |
|---|---|---|---|---|
| honest opening figure: flagged by one body / auctioned | 32% / 3% | 32% / 3% | 32% / 3% | 32% / 3% |
| opening figure 2 x, held: auctioned by year 1 | 100% | 92% | 73% | 83% |
| 0.85 declared once: ever auctioned; mean year if caught | 100%; 5 | 93%; 14 | 86%; 17 | 90%; 16 |
| true at entry, 0.5 every 5 years: ever auctioned | 70% | 45% | 25% | 34% |
| true at entry, 0.5 every year: ever auctioned | 46% | 19% | 9% | 13% |

Per-declaration chances and cumulative chances by year: `tables.md` T4 and `catch.csv`.

**Sweeps** (`tables.md` T8), best or named strategy, share of honest tax:

| | new figure age 0 | 0.5 | 1 (headline) | 2 | always looked at | look rate 0.5% to 10% | correlation 0 to 0.6 |
|---|---|---|---|---|---|---|---|
| property, 0.5 yearly | +3.1% | +1.0% | -0.8% | -3.6% | -9.9% | +2.0% to -7.2% | -0.9% to -0.8% |
| art, 0.5 yearly | +3.1% | +2.8% | +2.5% | +1.9% | -7.9% | +2.9% to +0.5% | +2.8% to +2.0% |
| art, 2 x held | +11.1% | +11.1% | +11.1% | +11.1% | +11.1% | +12.1% to +9.2% | +13.1% to +9.0% |

## Death and gifts

Each death case is shown as a gift of the same estate on the same date plus what the death route adds (`tables.md` T6). For property, an honest holder declaring once pays 6.90m (present value) by gift and 1.88m more through death.

- **Last word** (truthful yearly, then a low reset just before death): +5.5% (GBP 0.47m). Declared once and then reset low at the end: -0.4% for property, +1.5% for art, because the death auction it avoids is often the same correction.
- **True at entry, 0.5 yearly, ending in death:** +6.4% (property) to +12.2% (art).
- **Low gift figure** (half of value, year 10): for property and art the recipient gains 4.8% to 5.4% at 4.74%, 8% to 9% if the recipient already holds 100m, and the giver nothing. Undiscounted it costs them 14% to 20% more tax: deferral again.

## Area against end-point

Shares differ by about a point or less in most cells (`tables.md` T5). End-point is slightly harsher on low declarers (property, yearly 0.5: -1.1% against -0.8%) and slightly kinder to high-and-hold (art: +11.5% against +11.1%). On the matched paths (10m to 20m), both rules tax a steady rise less the oftener it is assessed: an asset assessed every 7 years pays 6.59 against 5.57 yearly under area, and 6.80 against 5.60 under end-point.

## Estate scrutiny

A certain look at the death figure, margin 1 sigma: the property last-word gain goes from +5.5% to -0.4%, art from +5.5% to +2.2%. True at entry, 0.5 yearly goes from +6.4% to -1.6% (property) and from +12.2% to +4.5% (art). The time charge is not wanted (ruling H) and is left out; its columns remain in `cells.csv.gz`.

## Checks

- Claim ratio 1 with no spread gains exactly zero (asserted).
- 543c: equal line by line on 1,000 paths with 543c's unit price; 112 of 112 `state.csv` figures match.
- The five hand cases in `design.md` are asserted in the driver, at the model's look rule (new figure age 0). Case 5 was corrected in S2 (units are assessed every year).
- The split death step equals the kernel's `step_death` when the heir has no other wealth.
- Each CSV row carries median, 5th and 95th percentiles and the share of paths where the holder gains and the state loses.

## Limits

- One holder, one asset, no portfolio, fund behaviour or borrowing. Units grow at a fixed 4.74%.
- A bill larger than the holding is recorded and not collected. It is zero for every strategy in the best-cheat and not-redeclaring truthful tables; check `unpaid_share` before quoting a high-ratio or yearly-spread row.
- The look rate, the sigmas and the owner's spread are judgements, not measurements.
- Strategies are fixed rules. Gifts have no look. Timing a gift to a fall, and hiding below the threshold, are not studied.
- `matched.csv`, `check543c.csv` and `hand.txt` come from the session re-run of the checks job; everything else comes from the run.
