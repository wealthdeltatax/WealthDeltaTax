# 543c S1c and S1d: two holders under the check of 2026-12-29, and the state's side

S1d: run 52522258636, commit 2281758, artifact sha256 50b59fb212750d1d3b05db0ab218dd9493eb02b34d9174eca28c48c33ba0ad69; tables `tables-state.md`, every ratio in `state.csv`. S1c (below): run 52516498312. Choices: `design-ext.md`. No model change.

## The state's side at the holder's best ratio (S1d)
S1c central values, 1,000 simulated paths, GBP 10m, one asset at a time. Present value, per cent of the opening value, against an honest holder of the same kind. Positive is better for whoever the column names. Holder's gain is at 4.74%.

| type, holder, ratio | holder gain: owner pays all / fee rule | state, 4.74% | state, 1.75% | state, no discount |
|---|---|---|---|---|
| property, declares once, 1.15 | +1.46 / +1.45 | -1.5 | -0.7 | +0.5 |
| private company, declares once, 1.5 | +5.37 / +5.37 | -5.4 | -4.4 | -2.0 |
| chattels and art, declares once, 1.75 | +7.70 / +7.69 | -7.7 | -7.9 | -6.0 |
| other, declares once, 1.75 | +6.44 / +6.43 | -6.5 | -6.3 | -4.5 |
| private company, every 5 years, 0.85 | +0.33 / +0.34 | -0.4 | +4.4 | +10.7 |
| chattels and art, every 5 years, 0.85 | +0.51 / +0.51 | -0.5 | +4.6 | +11.4 |
| other, every 5 years, 0.85 | +0.44 / +0.45 | -0.5 | +4.5 | +11.1 |

(Property redeclaring every 5 years has no ratio that gains on simulated paths.)

- **Declaring high once:** at 4.74% the state loses about what the holder gains, nearly all of it in tax collected. It gains on only 13 to 17% of paths.
- **Declaring low every 5 years:** at 4.74% a small loss to the state. At 1.75% and undiscounted the state gains on over 90% of paths: it collects less tax early and pays fewer refunds, and the difference in timing favours a state that borrows more cheaply than the fund earns.
- **The fee rule changes the holder's gain by 0.02 points at most** and no best ratio. It saves an honest holder 0.01 to 0.03% of the opening value: most calls on an old figure find the value has moved beyond the margin, so the owner still pays.

## The state and an honest holder: declares once or every 5 years
State position (net tax less the fees the state bears), once less every 5 years, simulated paths.

| discount | property | private company | chattels and art | other |
|---|---|---|---|---|
| 4.74% | +0.1 (no clear difference) | -0.6 (no clear difference) | -0.7 (no clear difference) | -0.6 (no clear difference) |
| 1.75% | +9.6 | +16.2 | +20.4 | +18.3 |
| none | +20.5 | +36.0 | +45.7 | +40.8 |

- On the six hand paths at 4.74% the result differs by type: property +1.1, the others -2.6 to -4.3.
- Tax and refunds are both lower for a holder who never redeclares; the two are listed apart in `tables-state.md`.

## Valuation work (not priced)
An honest holder who declares once takes about 10.5 to 12 valuations per asset over the holding, entry included; one who redeclares, about 3 to 3.7. For the state, the cost per valuation at which the two change places (simulated, both honest, GBP 10m asset):
- 4.74%: none; the difference before valuation costs is within two standard errors, so any material cost favours redeclaring.
- 1.75%: GBP 189k to 321k. Undiscounted: GBP 302k to 521k.
- At each holder's S1c best ratio the figures are lower, and at 4.74% redeclaring is ahead at any cost (`tables-state.md`, both path sets).

No system-wide total: these are single assets under chosen ratios, with no mix of behaviour.

## The holder's side (S1c; owner pays every fee)
Central, 1,000 simulated paths, GBP 10m. Ratio is declared over true; gain is against an honest holder of the same kind, present value, per cent of the opening value.

| type (sigma) | declares once: best | gain | share of paths that gain | bad case (5th percentile) | every 5 years: best | gain | share of paths | bad case |
|---|---|---|---|---|---|---|---|---|
| property (0.10) | 1.15 | 1.5% | 79% | -2.2% | none | | | |
| private company (0.30) | 1.5 | 5.4% | 85% | -4.6% | 0.85 | 0.33% | 56% | -4.6% |
| chattels and art (0.40) | 1.75 | 7.7% | 85% | -4.6% | 0.85 | 0.51% | 59% | -3.9% |
| other (0.35) | 1.75 | 6.4% | 82% | -3.3% | 0.85 | 0.44% | 58% | -4.2% |

- **A holder who redeclares has little to gain by misstating** when the asset is sold at year 30: at most 0.5% on simulated paths and 1.2% on the hand paths.
- **A holder who declares once still gains by declaring high at entry** (`WDT.md` 10.2). The gain rises with sigma, because the margin is a multiple of it.

## Change against S1b
| | sigma | declares once: best over, gain | every 5 years: best under, gain | honest declares once, called later |
|---|---|---|---|---|
| private company | 0.45 to 0.30 | 2, 9.0% to 1.5, 5.4% | 0.8, 0.57% to 0.85, 0.33% | 71% to 88% |
| chattels and art | 0.30 to 0.40 | 1.5, 5.4% to 1.75, 7.7% | 0.85, 0.33% to 0.85, 0.51% | 88% to 77% |

Property and other do not move. The honest entry call rate does not move (3.4%). The high values changed for property (0.15 to 0.17) and private company (0.60 to 0.50): the property entry gain at high sigma goes from 2.3% to 2.7%, the private-company one from 13.8% to 10.5%. Both path sets are in `tables-ext.md`.

## Honest holders
| | property | private company | chattels and art | other |
|---|---|---|---|---|
| called at entry | 3.4% | 3.4% | 3.4% | 3.4% |
| declares once: called later at least once | 99% | 88% | 77% | 83% |
| every 5 years: called later at least once | 25% | 1.5% | 0.7% | 1.0% |
| declares once, pays (PV, % of opening) | 67.8 | 67.0 | 66.8 | 67.0 |
| every 5 years, pays | 67.6 | 67.5 | 67.5 | 67.5 |

- **Quiet holding ends for property, less so for wider-spread assets.** An honest property holder who never redeclares is almost surely called and pays slightly more than one who redeclares. The others are called less and pay slightly less by holding (hand paths: private company 47.8 against 50.3, chattels 45.7 against 50.0).
- **At entry** the honest share called is 0.6% with no correlation, 3.4% at 0.3, 8.4% at 0.6, 14.6% at the 0.8 stress.
- A redeclaring property holder is still called about one time in four over 30 years, on a figure a few years old in a moving market.

## Flags and valuations
An honest holder, central, simulated paths. The first body flags far more often than an auction follows.

| | property | private company | chattels and art | other |
|---|---|---|---|---|
| entry: flagged / auction | 31.7% / 3.4% | 31.7% / 3.4% | 31.7% / 3.4% | 31.7% / 3.4% |
| declares once, per later look | 64% / 52% | 37% / 19% | 31% / 14% | 34% / 16% |
| every 5 years, per later look | 39% / 24% | 10% / 1.3% | 7.8% / 0.6% | 8.8% / 0.8% |
| valuations at entry | 1.6 | 1.6 | 1.6 | 1.6 |
| valuations after entry, declares once | 8.9 | 9.7 | 10.2 | 9.9 |
| valuations after entry, every 5 years | 2.1 | 1.4 | 1.4 | 1.4 |

- At entry about one honest holder in three is flagged, and about one flag in nine ends in an auction.
- An asset declared once takes about 4 to 7 times as many later valuations as one redeclared.

## A holder who keeps misstating
Redeclaring every 5 years at the same ratio even after an auction, against "truthful after any call":

| type | truthful after: best under, gain | keeps misstating: best under, gain |
|---|---|---|
| property | none | 0.95, 0.12% |
| private company | 0.85, 0.33% | 0.8, 0.61% |
| chattels and art | 0.85, 0.51% | 0.8, 0.77% |
| other | 0.85, 0.44% | 0.8, 0.72% |

Carrying on pays a little more, still under 1% of the opening value. Over-declaring does not pay either way.

## Later entrants (S1b)
Wealth entering later (from abroad, or by crossing the threshold) gets the same 1 sigma check. Its figure is priced as the opening one above, **assuming** it too starts untaxed. No separate run.

## What moves it
- **Correlation** (0 to 0.8) lowers the entry gain as it rises (chattels 8.8% to 5.7%) and raises honest entry calls (0.6% to 14.6%).
- **Ended by death** instead of sold: a redeclaring holder gains by declaring low (best 0.7 to 0.925; property 0.6%, private company 3.2%, chattels 4.5%, other 3.8%). The "little to gain" above is for a sale.
- **Entry margin** at 2 sigma roughly doubles the entry gain (property 2.8%, chattels 13.9%).
- **Look rate** (1% to 5% a year of age) moves the best gains little and the honest calls a lot: redeclaring property 14% to 52%.
- **Later margin** moves honest calls: redeclaring property 41% at 1 sigma, 12% at 3 sigma.
- **One error draw for life** moves the best entry gain by about 1 point at most.
- **A price of 0.8 of true** lowers the entry gain (property 1.5% to 0.7%).

## Limits
- Looks by age stand in for a priority queue with limited capacity.
- No dispute or appeal route is modelled, so a false call's cost here is not the taxpayer's final cost.
- Declaring low to stay under the threshold, and so never meeting an entry check, is not priced (`WDT.md` 11.4).
- The look rate (2% a year of age) is confirmed for study, not measured. Correlation 0.3 is provisional and not measured (no direct estimate exists; 0, 0.6 and 0.8 are in the tables). Sigma is judgement from proxies, not measurement.
- Simulated paths are returns on wealth as a whole; a single asset varies more, which would mean more honest calls on old figures.
- One asset, sold at year 30 (a death case is in the tables).
- **Auction fee:** the S1c sections charge the owner on every call; S1d applies the rule of `WDT.md` 4.7. S1d was run at the central values only, with the price equal to the true value.
- **Taxing a correction** (`WDT.md` 4.7, 2026-12-29) has not been checked against the kernel for the end-point case.
