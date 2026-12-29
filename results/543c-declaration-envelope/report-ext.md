# 543c S1 extension: two holders under the check of 2026-12-29

Run 52494659290, brief 543c, commit c63dac0, artifact sha256 01682da76453fd57c5ea4d4f9bc821d8efeb6c64b11f761c3c96c36ee06750cd. Full tables: `tables-ext.md`; choices: `design-ext.md`. No model change. **This replaces S1's answer (`report.md`) as the central case.**

## Answer
Central, 1,000 simulated paths, GBP 10m. Ratio is declared over true; gain is against an honest holder of the same kind, present value, per cent of the opening value.

| type | declares once: best | gain | share of paths that gain | bad case (5th percentile) | every 5 years: best | gain | share of paths | bad case |
|---|---|---|---|---|---|---|---|---|
| property | 1.15 | 1.5% | 79% | -2.2% | none | | | |
| private company | 2 | 9.0% | 85% | -2.8% | 0.8 | 0.57% | 57% | -5.8% |
| chattels and art | 1.5 | 5.4% | 85% | -4.6% | 0.85 | 0.33% | 56% | -4.6% |
| other | 1.75 | 6.4% | 82% | -3.3% | 0.85 | 0.44% | 58% | -4.2% |

- **A holder who redeclares has little to gain by misstating:** at most 0.6% on simulated paths and 1.2% on the hand paths, with a bad case of -4% to -7%.
- **A holder who declares once still gains by declaring high at entry** (`WDT.md` 10.2). The 1 sigma entry margin trims it: property at 2 sigma would be 1.2 and 2.8%, at 1 sigma 1.15 and 1.5%.

## Honest holders
| | property | private company | chattels and art | other |
|---|---|---|---|---|
| called at entry | 3.4% | 3.4% | 3.4% | 3.4% |
| declares once: called later at least once | 99% | 71% | 88% | 83% |
| every 5 years: called later at least once | 25% | 0.5% | 1.5% | 1.0% |
| declares once, pays (PV, % of opening) | 67.8 | 66.8 | 67.0 | 67.0 |
| every 5 years, pays | 67.6 | 67.5 | 67.5 | 67.5 |

- **Quiet holding ends for property, not for wide-spread assets.** An honest property holder who never redeclares is almost surely called and pays slightly more than one who redeclares. A private-company holder is called less and still pays less by holding (simulated 66.8 against 67.5; hand paths 44.5 against 49.9).
- **At entry** the honest share called is 0.6% with no correlation, 3.4% at 0.3, 8.4% at 0.6.
- A redeclaring property holder is still called about one time in four over 30 years, on a figure a few years old in a moving market.

## What moves it
- **Look rate** (1% to 5% a year of age) moves the best gains little and the honest calls a lot: redeclaring property 14% to 52%.
- **Later margin** moves honest calls: redeclaring property 41% at 1 sigma, 12% at 3 sigma.
- **One error draw for life** changes little here.
- **A price of 0.8 of true** halves the property entry gain.

## Limits
- The look rate is assumed; so are most of the sigma values (`design.md`).
- Simulated paths are returns on wealth as a whole; a single asset varies more, which would mean more honest calls on old figures.
- One asset, sold at year 30 (a death case is in the tables).
