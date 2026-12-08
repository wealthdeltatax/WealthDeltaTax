# Lever register

Written by the guru 2026-12-08 at the author's request: every lever the model has, what kind it is, its default, the range tried, the brief that built it, and what evidence stands behind it. It is the checklist for the **hand-picked evidence point** of the final presentation (below) and the contract 288c must satisfy so that presentation work can read the run. A lever is a value the model is told to take; an input is a number read from the pack. Nothing here is a forecast.

**Kinds.** *Environment*: the world the system runs in; real data stands behind it (the input register rows are named). *Policy*: a design choice of the council or the legislature; it can be justified and shown, not evidenced. *Effect*: an assumed consequence of the WDT; no data exists; zero is the evidence-backed value and a non-zero value is a labelled sensitivity. *Judgement*: a constant the model needs and no source fixes; stated so it can be argued with.

**Status.** built (merged), flight (a brief is underway), parked (written, not queued), none (not modelled).

## 1. Environment (the world)
| Lever | Default / cases | Range tried | Built | Evidence |
|---|---|---|---|---|
| Situation | (a) wealth growth 1.1% a year, net financial and pension wealth reinvested (s 68.64%); (b) 2.1%, all four classes reinvested | the two cases are the band (author: (b) closer to current UK reinvestment) | 255c, 268c | UK wealth over GDP cases 0, 1.1 and 2.1% a year (note OA-20261202-03 / 236r); the choice between them is the author's reading of the data |
| Real asset returns | the JST history bootstrap, mean `I-D1a`, SD `I-D1b`, lag-1 `I-D1b2` | fixed by the pack | built | I-D1a to I-D1g; sourced |
| Crash scenario | none; A1 to A4 (the council's named crashes); stalls ng5, ng10, ng20 | each run on its own | 268c, 308c | named scenarios, judgement on size (I-D1f for the UK break) |
| GDP | constant 1.57% (default) or `history` (SD 2.68 points, lag-1 0.28, correlation 0.37 with return) | driver switch | 314c | the pack's own moments, one series; no wage series |
| Wealth stock, distribution | I-D4a to I-D4k (wealth over GDP, share above £150,000, the tail) | fixed by the pack | built | sourced (ONS WAS Round 8, Rich List); the pension valuation break and the Round 9 gap are noted in the register |
| Income and liquid assets by wealth band | I-D9a to I-D9h | fixed | built | sourced; no joint income-by-wealth table (independence ruled, 305c uses Table 2.6 as an approximation) |
| Route shares, lien rate | Route B 25% by sale, Route D 17% by auction (I-D13a to e); `r_def` (I-D1m) | scenario ranges | built | I-D13; I-D1m scenario range |
| Pension and account rates | `r_pension`, `r_financial`, `r_physical`, `pen_in`, `pension_cap`, `PROPERTY_GAIN` (I-D1h to I-D1o) | scenario ranges | built | scenario assumptions, not estimates (the register says so) |
| Tax shares of GDP and incidence by decile | retired taxes' receipts, decile shares (I-D6, I-H1) | `incidence: proportional` (default) or `etb` | built; `etb` in flight (315c) | sourced; proportional is a fallback for income tax, NICs and VAT |

## 2. Policy (the design)
| Lever | Default | Range tried | Built | Note |
|---|---|---|---|---|
| Rate ceiling `tau_m` | 0.9 | 0.5, 0.7, 0.9; 1.0 to 1.5 (relaxed cap); above 1.0 is the redistribution regime, a separate region | 249c, 294c | ceilings 3.5 to 7.3% of wealth a year |
| Steepness `k_ln` | 1 | 0.5, 1, 2 | built | |
| Anchor `tau_0` | 0.04 | fixed | built | |
| Threshold ratio | 0.5 of median house price per adult (about £150,000) | 0.25, 0.5, 1.0; 75k to 600k | built | I-D4b: the share of adults above it |
| Threshold path | `fixed` | `descending`: start £1m to £10m, 20 to 200 years, three shapes, end to "all adults" | 298c; map 319c in flight | |
| Retirement order, scope, horizon | one at a time, six first then three; horizon 100 | horizon 100 to 300 | built | the six first is the author's ruling |
| Pace `x` | solved by the council (23.7 a, 49.4 b) | 5 to 100 | built | steps at x = 100/n until 312c |
| Smooth pace rule `pace_carry` | off | off, on | flight (312c) | |
| Corporate levy | constant 2.82% of GDP (to become `tranche`) | `tranche` N 1, 2, 3; `credited`; phase-in P years | 293c, 301c | author: `tranche` is the default, the constant a labelled comparator; evidence rows I-D7e to I-D7j |
| Fund reserves | S 3 A, L at least 3 A and n times replaced revenue, pause at p of L | n 1 to 5, p 0.5 to 1, s 1 to 6 months | 213c to 221c | n and p unranked (320c, parked) |
| Fund running cost `o` | 20 basis points of assets | 5, 20, 55 | 219c | I-D8m: Norway 3.9, NZ Super 26, LGPS 41 to 49, Alaska 55 |
| Fund cost rule | `own` | `government`: grant share 0 to 1, years 10 or 20, floor 0 to 1, cooperation off | 304c | floor sweep parked (316c) |
| Opening reserve | 0 | 0.25 to 2% of year-1 GDP | 299c, 310c | holds the refund promise to year 30 only |
| Refund promise floor `promise_cover` | off | 0.5 to 2 times liability | flight (313c) | the whole-life constraint |
| Coupled retirement | decoupled | milestone, fund floor, dwell | flight (317c) | |

## 3. Effects (assumed, all zero)
| Lever | Size tried | Built | Evidence |
|---|---|---|---|
| E1 output level, % | 1 to 10 | 311c | none |
| E2 extra growth, points a year | 0.1 to 1 | 311c | none |
| E3 productivity, % | 1 to 10 | 311c | none |
| E4 efficiency, % | 1 to 10 | 311c | none |
| B1 base growth, points a year | 0.5 to 2 | 311c | none |
| M1 inbound investment, % a year | 0.5 to 2 (and negative: flight) | 311c | none |
| T1 shock dampening, share | 0.25 to 1 | 311c | none |
| S1 spending share | 0.1 to 0.5 | 311c | none |
| S1d debt-service inflow, % of GDP | 0.25 to 1 | 311c | none |
| Spending-growth scalar `e` | 0.5 to 1.5 (1 is today) | flight (321c) | none |

## 4. Judgement constants
Asset pass-through 0.5, capital share 0.4, ramp 20 years, inflow 10 years (`levers.json`): no source. The capital share has UK national-accounts evidence available and is not yet sourced. The comparator's tax elasticities and ageing and automation drifts (rows I-C1a to I-C2b, 308c): all judgement, swept.

## The hand-picked point (author's design for the final presentation)
One point in this space, every coordinate named with its evidence. Coordinates: environment levers from section 1 (each with its register row), policy levers from section 2 (each with its justification, marked as a choice), effects at 0 (the evidence-backed value) unless the author labels a sensitivity. For each coordinate the point file records: lever, value, kind, source row or "choice" or "assumed", and "evidence missing" where it is. The point is the author's pick; the guru drafts the sheet and flags every missing row.

## What 288c must produce for the presentation (the data contract)
The presentation (one chart, three or four dimensions, an interactive page) reads the final run's outputs; it adds no model run. 288c must therefore write, under `results/final-run/<run>/`:
1. `point.json`: the hand-picked point, each coordinate with lever, value, kind, source.
2. `fan.csv`: for the point, by situation and year (1 to 300): the P10, P50 and P90 across all paths of: the share of the six replaced, the share of the nine replaced, the fund (S + L) as % of GDP, the payer share, the net WDT as % of GDP, the bloc, `half`, `maj50`, the unpaid-refund severity (peak and total), and political failure. Quantiles per year, not only medians.
3. `ribbons.csv`: one-at-a-time sweeps around the point, each policy, environment and effect lever across its range (1,000 paths a cell is enough): lever, value, and for the same metrics the P10, P50 and P90 at years 25, 50, 100 and 300, plus the six's and the nine's median time and never-share.
4. `cube.csv`: a grid for the 3D view (pace x, end threshold, and the wealth-growth gap, or situation (a), (b) and the effects `B1`/`e` that close it): the six's median time, the nine's never-share, the promise severity, fund failure.
5. `levers.csv`: this register as data (lever, kind, default, range, brief, evidence), so the page can label a ribbon with where its range comes from.
All outputs carry run id, brief and commit; none is pooled over fewer than three seeds; the ribbons are labelled "range across the grid, not a probability" (the author's range-design ruling: policy levers are swept, not sampled).
