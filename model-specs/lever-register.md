# Lever register

Written by the guru 2026-12-08 at the author's request: every lever the model has, what kind it is, its default, the range tried, the brief that built it, and what evidence stands behind it. It is the checklist for the **hand-picked evidence point** of the final presentation (below) and the contract 288c must satisfy so that presentation work can read the run. A lever is a value the model is told to take; an input is a number read from the pack. Nothing here is a forecast.

**Kinds.** *Environment*: the world the system runs in; real data stands behind it (the input register rows are named). *Policy*: a design choice of the council or the legislature; it can be justified and shown, not evidenced. *Effect*: an assumed consequence of the WDT; no data exists; zero is the evidence-backed value and a non-zero value is a labelled sensitivity. *Judgement*: a constant the model needs and no source fixes; stated so it can be argued with.

**Status.** built (merged), flight (a brief is underway), parked (written, not queued), none (not modelled).

## 1. Environment (the world)
| Lever | Default / cases | Range tried | Built | Evidence |
|---|---|---|---|---|
| Crash scenario | none; A1 to A4 (the council's named crashes); stalls ng5, ng10, ng20 | each run on its own | 268c, 308c | named scenarios, judgement on size (I-D1f for the UK break) |
| GDP | constant 1.57% (default) or `history` (SD 2.68 points, lag-1 0.28, correlation 0.37 with return) | driver switch | 314c | the pack's own moments, one series; no wage series |
| Income and liquid assets by wealth band | I-D9a to I-D9h (D4 and above); D1 to D3 proposed as I-D9i to I-D9n (337r, not yet in the register) | fixed | built for D4 and above | sourced; no joint income-by-wealth table at decile or line level; ONS publishes quintile by quintile tables (ad hoc 12301, 15140; 434c) (independence ruled, 305c uses Table 2.6 as an approximation); D1 to D3 income is higher than a low-income reading, and net financial wealth of D1 is negative (337r) |
| Line anchor `line_anchor`, `line_anchor_pct` | `arm` (the aggregate is what the flows and returns make it), 1.1 points over the index | `arm`, `external` with -5 to 10 points a year (a: 1.1, b: 2.1) | 341c | scenario, not evidence; `external` sets the lines' aggregate growth before tax to the index plus the points, by the saving and accrual first, then the class returns (`results/line-anchor/report.md`) |
| Line growth `line_growth` | `persons` (a line is one person for 100 years) | `persons`, `cohort` (a line cannot outgrow the aggregate) | 338c | scenario, not evidence; `cohort` lowers late payer share (100% to 80% in a, 90% in b at year 100) and slows the nine (`results/line-growth/report.md`) |
| Pension and account rates | `r_pension`, `r_financial`, `r_physical`, `pen_in`, `pension_cap`, `PROPERTY_GAIN` (I-D1h to I-D1o) | scenario ranges | built | scenario assumptions, not estimates (the register says so) |
| Real asset returns | the JST history bootstrap, mean `I-D1a`, SD `I-D1b`, lag-1 `I-D1b2` | fixed by the pack | built | I-D1a to I-D1g; sourced |
| Route shares, lien rate | Route B 25% by sale, Route D 17% by auction (I-D13a to e); `r_def` (I-D1m) | scenario ranges | built | I-D13; I-D1m scenario range |
| Scope of the incidence (which retired taxes carry the non-payer saving) | the six, or the nine with the non-payer saving rescaled to the household bill (one factor 0.9381 since 404c; 0.927 at 354c) | `incidence_scope: six` (default) or `nine` | built and merged (354c) | sourced for the nine's receipts (OA-20261210-04); the rescale is a ruling (author, 2026-12-10), ledger row N1 | 354c |
| Situation | (a) wealth growth 1.1% a year, net financial and pension wealth reinvested (s 68.64%); (b) 2.1%, all four classes reinvested | the two cases are the band (author: (b) closer to current UK reinvestment) | 255c, 268c | UK wealth over GDP cases 0, 1.1 and 2.1% a year (note OA-20261202-03 / 236r); the choice between them is the author's reading of the data |
| Tax shares of GDP and incidence by decile | retired taxes' receipts, decile shares (I-D6, I-H1) | `incidence: proportional` (default) or `etb` | built and merged (315c); `etb` moves little | sourced; proportional is a fallback for income tax, NICs and VAT |
| Wealth stock, distribution | I-D4a to I-D4k (wealth over GDP, share above £150,000, the tail) | fixed by the pack | built | sourced (ONS WAS Round 8, Rich List); the pension valuation break and the Round 9 gap are noted in the register |

## 2. Policy (the design)
| Lever | Default | Range tried | Built | Note |
|---|---|---|---|---|
| Anchor `tau_0` | 0.04 | fixed | built | |
| Corporate levy | constant 2.82% of GDP (to become `tranche`) | `tranche` N 1, 2, 3; `credited`; phase-in P years | 293c, 301c | author: `tranche` is the default, the constant a labelled comparator; evidence rows I-D7e to I-D7j |
| Corporate levy phase `levy_phase`, `levy_phase_years`, `levy_phase_lines` | fixed, 0, corporation tax and business rates | `fixed`, `ramp` (years from 0), `with_retirement` (411c: scaled by the share of `levy_phase_lines` retired; needs the replacement rule); ramp and with_retirement need credited or tranche | 301c, 411c | |
| Corporate levy top-up `levy_top_up` | off | off, or `trigger` (% of GDP, 0), `step` (0.1), `ceiling` (0.9, at most tau_m), `dwell` (0 years), `tau_f` (false); needs the tranche levy and the waterfall | 412c | a scenario of the council |
| Coupled retirement | decoupled | milestone, fund floor, dwell | built and merged (317c) | |
| Debt paydown `debt_paydown_share`, `debt_paydown_fund` (constants `debt_real_rate_pct`, `debt_stock_gdp_pct`) | 0 (off); `moved` | share 0 to 0.5 of the opening reserves retires debt, the interest saved is cash; `held` also keeps the fund's return (upper bound); rate 1.75% real and debt 85.2% of GDP from JST R6, not swept | 410c | assumed; `results/required-tax-sweep/` |
| Flow ceiling `flow_cap`, `flow_cap_level`, `flow_cap_k` | off | off or share, gdp, smooth; level a percent above 0 (of L, of GDP, of the mean closing L of the last k years, k default 5); limits L's draw toward the replaced taxes (replacement and planned cut), not refunds, the S top-up, the cost or the stock cap's release; the refused part is carried to next year's target; `council_control` `flow_aware` reads the runway scaled by the share of the gap the ceiling funds | 396c | endowment and smoothing rules (OA-20261127-03); no universal level; the study reads what each ceiling costs and buys |
| Fund cap `fund_cap`, `cap_release` | off; `cap_release` replace | `fund_cap` off or a multiple of L* from 1; `cap_release` replace, rebate, replace_safe (361c) | 336c | the cap on spends the fund early: the six in 2 years, political failure 100% (349c); the register central I-D8n is 1, the council runs have it off |
| Fund cap in GDP terms `fund_cap_gdp` | off | off or a multiple g above 0 of GDP; the release is `cap_release` (the study sweeps replace only); not with `fund_cap`; with `council_control` on, a release is an extra source of replacement and a council reversal year skips it (`cap_skipped`) | 391c | L above g x GDP at the year's end is released the way `fund_cap` releases it; no universal size threshold (OA-20261212-01); the study reads what each cap costs and buys |
| Fund cost rule | `own` | `government`: grant share 0 to 1, years 10 or 20, floor 0 to 1, cooperation off | 304c | floor sweep parked (316c) |
| Fund reserves | S s A (s 3), L at least l A and n times (D + Delta), pause at p of L; A = mean positive net receipts of 5 years | s 0.5 to 6 (a multiple of A, I-D8f); n 0 to 5 (I-D8l, council n 3); p not ranked; `reserve_unit_gdp` (A tied to GDP) and `l_bound` (L target at most k GDP, or `a3`); `return_size_effect` with `return_size_base` (M, a multiple of GDP), `return_size_floor` and `return_size_q` (the fund's return falls smoothly with its size against M x GDP; off by default; a stress, no M chosen); `return_size_effect: share` with `fund_base_gdp`, `fund_base_growth`, `fund_base_elasticity` (413c: the mean return falls with the fund's share of an external asset base; scenario values, `returns-method.md` 12) | 213c to 221c, 320c, 349c, 401c | 320c: no setting of n, p, s or A moves the pace; 349c: A2 at s 6 is the best S (unpaid refunds a 22% to 8%), the L bound does nothing with the cap off |
| Fund running cost `o` | 20 basis points of assets | 5, 20, 55 | 219c | I-D8m: Norway 3.9, NZ Super 26, LGPS 41 to 49, Alaska 55 |
| Fund-size rule `fund_size_rule`, `fund_size_confidence`, `fund_size_horizon`, `commit_share`, `commit_basis` | off | off or on; `commit_basis` full, incremental or as_built, required with on (no default); confidence a 1-in-n event (above 1, 20), horizon whole years (1), `commit_share` 0 to 1 (0.5); the release is `cap_release`; not with `fund_cap` or `fund_cap_gdp` | 426c | L above the target T less S is released as `fund_cap` releases it; T = accrued refund provisions + 12-month liquidity + joint-stress capital + commit_share x the replacement commitment (model-specs/fund-size-rule.md); no calibrated confidence, both shown |
| Gate `sustain_gate`, `gate_tolerance`, `gate_retention`, `gate_years`, `gate_commitment`, `gate_return_pct` | off | off or on; tolerance above 0 (1.00; 0.90, 0.75 stricter), retention 0 to 1 (0.25; 0, 0.5), years from 1 (5), commitment `step` or `completion`, return percent (4.74); needs the replacement | 431c | a step opens only inside the sustainable envelope; a persistent shortfall reinstates (model-specs/refund-architecture.md) |
| Lien netting `lien_netting` | `net` (the pension-gain lien is netted from the line's pension, so the assessment reads the net pension) | `gross`: the lien is collected, accrued and settled as under net, but the assessment reads the gross pension (an upper bound on receipts) | 433c | a council decision (author, 2026-12-16), not a default change; read only with `pension_gain_lien` on; household arm only; `results/pension-lien-default/` |
| Opening reserve (a driver setting, no key in `levers.json`) | 0 (author's point 0.5%) | 0.25 to 2% of year-1 GDP | 299c, 310c | holds the refund promise to year 30 only |
| Pace `x` (a driver setting or I-D8o, no key in `levers.json`) | solved by the council (23.7 a, 49.4 b) | 5 to 100 | built | steps at x = 100/n until 312c |
| Pension gain lien `pension_gain_lien` | `on` (since 433c, author ruling 2026-12-16: the gain tax of a line with no units on any route is a lien on the pension, settled at death up to the pension, N18, 138c; netted from the pension unless `lien_netting` is `gross`) | `off`: the gain tax of such a line is charged to nothing (421c's world, the labelled arm) | 425c, 433c | household arm only; the legacy arm ignores it; `results/pension-lien/`, `results/pension-lien-default/` |
| Proactive council `council_control` | off (the unreactive rule) | one signed pace, 3, 5 or 9 levels, lag 0, 1, 3 years, runway bands 10 to 30 years, four anti-oscillation parts each with an off value; two phases `phase2_f` with `phase2_year` or `phase2_cover` (off: null) | 364c, 409c | scenario, not a chosen setting: the council reads cash, L and its own D only; a negative level reinstates retired taxes pro rata at once; the extra cuts are off and `fund_cap` must be off while it is on (`results/proactive-council/design.md`) |
| Promise regime `promise_regime` (with `promise_ceiling`, `promise_q`, `promise_cap_form`, `promise_defer`) | `rule` | `rule`, `backstop` (ceiling a number or unlimited), `capped` (q, levy or share form, defer) | 339c | author 2026-12-09: the refund promise may fail; the government borrowing a failure needs is measured with `backstop` unlimited |
| Rate ceiling `tau_m` | 0.9 | 0.5, 0.7, 0.9; 1.0 to 1.5 (relaxed cap); above 1.0 is the redistribution regime, a separate region | 249c, 294c | ceilings 3.5 to 7.3% of wealth a year |
| Rate multiplier (`rate_control`) | off | a multiplier on the schedule's rate (at most 1, the 249c cap), a ladder of `steps` from `m_lo` (default 1.0: only rises; 0.75 is the old range) up to 1 (launch) up to `m_hi` ('cap': 1 / the top rate); runway bands `r_low` and `r_high`; `lag`, `ewma`, `dwell`; `up` false is one-way; with the threshold control and the pace the three are the multi-instrument council | 399c | off in every default scenario (guru ruling 2026-12-14: range 1.0 to the cap, no lowering side, from the 399c study); reads the runway of earlier years only; a fixed point over passes (`results/multi-instrument-council/design.md`); `m_lo` = `m_hi` = 1 is the identity |
| Refund promise floor `promise_cover` (with `promise_fall`, `promise_k`) | off | 0.5 to 2 times liability | built and merged (313c) | no floor holds the promise in 54 of 72 cells |
| Retirement order `retirement_order` (and `retirement_pace`), scope, horizon | `levers.json` default `parallel`; the council and headline runs set `ascending` (one at a time, six first then three); `retirement_pace` pounds, read only under `ascending`; horizon 100 | `parallel`, `ascending`; `retirement_pace` pounds or share; horizon 100 to 300 | built | the six first is the author's ruling; `pace_carry` and `retirement_pace` are accepted and ignored under `parallel` (344c M10) |
| Ring-fence and recovery `ringfence`, `ringfence_confidence`, `ringfence_horizon`, `repay_share`, `repay_rate_pct` | off | off or on; a 1-in-n event (20; 200), horizon whole years (1; 5); share 0 to 1 (1 today, 0.5, 0), real interest percent (0 today, 1.75); `repay_*` need `promise_regime` backstop | 431c | architecture switches, no default choice (model-specs/refund-architecture.md) |
| Smooth pace rule `pace_carry` | off | off, on | built and merged (312c); 288c shows one labelled row | |
| Steepness `k_ln` | 1 | 0.5, 1, 2 | built | |
| Threshold control (`threshold_path` `controlled`) | off (`fixed`) | a ladder of `steps` multiples of the end threshold from `w_start` to `w_low`; `start`; runway bands `r_low` and `r_high`; `lag`, `ewma`, `dwell`; `up` false is one-way | 386c | scenario, not a chosen setting: a two-way control (author, 2026-12-12) that reads the runway of earlier years only; solved as a fixed point (`results/proactive-council-threshold/design.md`) |
| Threshold index (`threshold_path` `index`) | `gdp_pc` | `gdp_pc` (W_min moves with GDP per head), `asset` (with the lines' mean wealth per adult at the start of the year over its year-1 value; the income allowance keeps GDP per head), `none` (held in pounds, the allowance too); under every path | 424c | labelled switch, neither chosen (author, 2026-12-15): which index is right is the council's decision; household arm only; `results/threshold-index/report.md` |
| Threshold path | `fixed` | `descending`: start £1m to £10m, 20 to 200 years, three shapes, end to "all adults" | 298c; `triggered` coupled retirement merged (317c); map 319c merged (`results/threshold-map/`) | |
| Threshold ratio | 0.5 of median house price per adult (about £150,000) | 0.25, 0.5, 1.0; 75k to 600k | built | I-D4b: the share of adults above it |

## 3. Effects (assumed, all zero)
All effects are swept on both sides of zero (author ruling 2026-12-08). E1 to E4, B1 and M1 already accept negatives; T1, S1 and S1d accept both signs since 333c. Negative sides: E1/E3/E4 valuation, compliance and lock-in costs; E2 lower saving or investment; B1 avoidance; M1 flight; T1 moral hazard; S1 demand does not fall; S1d the fund adds borrowing cost.

| Lever | Size tried | Built | Evidence |
|---|---|---|---|
| B1 base growth, points a year | 0.5 to 2 | 311c | none |
| E1 output level, % | 1 to 10 | 311c | none |
| E2 extra growth, points a year | 0.1 to 1 | 311c | none |
| E3 productivity, % | 1 to 10 | 311c | none |
| E4 efficiency, % | 1 to 10 | 311c | none |
| M1 inbound investment, % a year | 0.5 to 2 (and negative: flight) | 311c | none |
| S1 spending share | -0.5 to 0.5 | 311c | none |
| S1d debt-service inflow, % of GDP | -1 to 1 | 311c | none |
| Spending-growth scalar `e` | 0.5 to 1.5 (1 is today) | built and merged (321c) | none |
| T1 shock dampening, share | -1 to 1 (0.25 to 1 and the negative side) | 311c | none |

## 4. Judgement constants
Asset pass-through 0.5, capital share 0.4, ramp 20 years, inflow 10 years (`levers.json`: `effect_asset_pass`, `effect_capital_share`, `effect_ramp_years`, `effect_inflow_years`): no source. Also constants set by a driver: `gov_cost_share`, `gov_cost_years`, `gov_cost_floor`, `gov_cooperates`. `schedule_family` and `threshold_basis` had no reader and were deleted from `levers.json` (344c M14; 427c). The capital share is now sourced (0.40, see Evidence found). The comparator's tax elasticities and ageing and automation drifts (rows I-C1a to I-C2b, 308c): all judgement, swept.

## Evidence found (OpenAI notes OA-20261208-01 to -11, briefs 322r to 332r, ingested 2026-12-08)
| Lever or input | Evidence-backed value | Range | Note | Reading |
|---|---|---|---|---|
| (a)/(b) payers' wealth growth | none for payers; aggregate anchors 0, 1.1, 2.1% a year | not a CI | 01 | (b) as closer is the author's reading, not sourced |
| capital share (`effect_capital_share`) | 0.40 | 0.34-0.45 | 02 | sourced |
| labour-share drift (I-C2b) | 0 pp a decade (history) | adverse 0-1.5; 2.5 adverse, 5 severe | 02 | author ruling 2026-12-08: stays a sweep to a lower labour share, on the author's prediction of increased automation (AI and robotics); forward-looking, not sourced |
| spending elasticity (321c `e`) | 1.0 | 0.8-1.0 by category | 03 | 0.5-1.5 stays a sweep |
| ageing drift (I-C2a) | 1.8 pp GDP a decade | 0.9-2.7 | 03 | OBR July 2026 FRS |
| debt interest | 3.5% GDP (4.2% by 2031-32) | OBR sensitivities | 03 | |
| `effect_debt_pct` (S1d) | 0 | net worth +1pp GDP about 1.9bp (to 3.7bp) | 04 | only through debt retired or a net-worth channel |
| `effect_spend_share` (S1) | 0 | 0-0.5 is a sweep | 05 | only disability-type claims have causal evidence |
| E3, E4 efficiency | 0 or small | employer NIC 0.1%, corp tax 0.2-0.3% of output | 06 | 1-10% not supported |
| M1 net inflow | 0 | +-2% a stress only | 07 | do not double-count I-D5a |
| T1 shock absorb | mechanism supported: avoided loss = T1 x MPC (4-6p per pound) | design choice | 08 | size is a policy choice |
| threshold descent speed | none direct | descriptive 30-100 years, anchor 65 | 09 | does not validate maj50 |
| opening reserve | 0.2-1.8% GDP precedents | within 0.25-2% | 10 | no precedent for a value guarantee; model seed, operating support, backstop separately |
| wage series | BoE Millennium 1896-2016 (splice to 2019 is a break) | | 11 | not yet downloaded or correlated |
| joint income-wealth | published only by quintile (ONS ad hoc 12301, 15140; Wealth in Great Britain 2012 to 2014 ch. 7); none by decile or line; WAS R8 microdata route (UKDS 7215/6709) | | 11 | I-D9 stays derived |

## The hand-picked point (author's design for the final presentation)
One point in this space, every coordinate named with its evidence. Coordinates: environment levers from section 1 (each with its register row), policy levers from section 2 (each with its justification, marked as a choice), effects at 0 (the evidence-backed value) unless the author labels a sensitivity. For each coordinate the point file records: lever, value, kind, source row or "choice" or "assumed", and "evidence missing" where it is. The point is the author's pick; the guru drafts the sheet and flags every missing row.

## What 288c must produce for the presentation (the data contract)
The presentation (one chart, three or four dimensions, an interactive page) reads the final run's outputs; it adds no model run. 288c must therefore write, under `results/final-run/<run>/`:
1. `point.json`: the hand-picked point, each coordinate with lever, value, kind, source.
2. `fan.csv`: for the point, by situation and year (1 to 300): the P10, P50 and P90 across all paths of: the share of the six replaced, the share of the nine replaced, the fund (S + L) as % of GDP, the payer share, the net WDT as % of GDP, the bloc, `half`, `maj50`, the unpaid-refund severity (peak and total), and political failure. Quantiles per year, not only medians.
3. `ribbons.csv`: one-at-a-time sweeps around the point, each policy, environment and effect lever across its range (1,000 paths a cell is enough): lever, value, and for the same metrics the P10, P50 and P90 at years 25, 50, 100 and 300, plus the six's and the nine's median time and never-share.
   Appended after the contract columns and after `x` and `levy` (381c; the columns before keep their place), on every row: `political_failure_share` (paths whose replaced revenue was not raised in some year to date), `six_not_done_share` and `nine_not_done_share` (paths not yet replaced), `government_draw_share` (paths with a government draw in some year to date) and `paths` (the path count of the cell, pooled over its seeds). Shares are cumulative to the row's `year` (a row without a year, the time rows, takes the horizon); a skipped cell has blanks. They are shares of paths, with no interval, so a lever can be ranked by failure from this file.
4. `cube.csv`: a grid for the 3D view (pace x, end threshold, and the wealth-growth gap, or situation (a), (b) and the effects `B1`/`e` that close it): the six's median time, the nine's never-share, the promise severity, fund failure.
5. `levers.csv`: this register as data (lever, kind, default, range, brief, evidence), so the page can label a ribbon with where its range comes from.
All outputs carry run id, brief and commit; none is pooled over fewer than three seeds; the ribbons are labelled "range across the grid, not a probability" (the author's range-design ruling: policy levers are swept, not sampled).
