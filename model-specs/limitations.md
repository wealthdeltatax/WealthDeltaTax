# Limitations and assumptions

Written 2026-12-11 (brief 367c, S1) for a reader who has not followed the project. It goes with the results and is meant to be as visible as they are. It adds no number of its own: every figure is copied from the file named beside it, and a row with no measured size says "not measured" and why. Direction is stated only as a measured difference on the headline measures; the judgement of whether an assumption makes failure look more or less frequent is the author's, and this page makes none. S2 (section 8, 2026-12-12) adds the run's numbers, the predictions marked held or failed and the severity read, each with its run id.

## 1. What the model is, and what it is not

**What it is.** A fiscal-accounting instrument for testing the design of the Wealth Delta Tax mechanism: a tax on the change in a household's wealth, a fund that pays refunds when wealth falls, and the retirement of existing taxes (the six first, then the nine) as the new tax comes in. It carries money through households, the fund and the state by identities that close, over random paths of returns, for up to 300 years. It is a map of how the design behaves, not a forecast of the UK economy and not an estimate of what a real government would do.

**What it maps.** The pace `x` at which the council retires the taxes, the net size `N` of the corporate-levy tranche (1, 2, 3% of GDP), the two wealth-growth situations (a) 1.1 and (b) 2.1 points over GDP, and the swept levers of the lever register (`model-specs/lever-register.md`): the fund's design, the cap, the threshold path, the promise regime, the effects at both signs around zero.

**What it does not model.** Behavioural responses (all effects are set to zero, apart from one static figure: the baseline cuts the wealth of lines at or above the threshold by `I-D5a`, 12% of base, at launch, whatever the rate or path (475c, `results/475c-behaviour-design/design.md` section 1); the register's evidence does not support a positive central value for any of them: `project/inbox/from-openai/OA-20261211-02-*.md`, item 5), avoidance and valuation disputes, emigration and inbound investment, the legal, administrative and constitutional feasibility of the tax, international coordination, and any council that changes its pace in response to events (section 4). It is not a macro model: output, interest rates and the price level do not respond to the tax.

**No claim about the whole.** The model is neither conservative nor optimistic as a whole. The assumptions below push failure and completion time in different directions where they have been measured, and most have not been (section 2).

## 2. The assumptions

Classes (one per row): **reported evidence** (a sourced number from a dataset or a published statistic); **derived** (computed from reported evidence by a stated rule); **judgement** (a constant or a rule chosen by the author or the code author, with a reason and no direct data); **scenario choice** (a value the model is told to take and sweeps or labels); **convenience** (bookkeeping or a numerical device that is not meant to carry an economic meaning). The ledger's own column "Status" (`sourced, calibrated, judgement, convenience`) maps to these as: sourced, reported evidence; calibrated, derived; judgement, judgement; convenience, convenience; "scenario" and "author's choices", scenario choice.

"Measured size" is a difference between the default run and the run with the row switched off or neutral, on the same paths, at the headline's grounded case (x 10, N1 tranche levy, household arm, 1,000 paths, seed 20261118, 300 years; run 48777409346, brief 366c, `results/362c-ledger-sizes/report.md`). Differences are in percentage points (pt) of paths, or in years of completion (calendar years from launch). "Direction" is that measured difference on failure and on completion time; where there is none, the cell says why.

### 2.1 The ledger rows (`model-specs/assumptions-ledger.md`)

| Id | Assumption | Class | Value | Source | Measured size | Direction (measured) |
|---|---|---|---|---|---|---|
| N1 | The nine's incidence scaled so the nine's pounds per household equal the household bill | judgement (author ruling 2026-12-10) | one factor 0.9381 (bill 23,106 over 24,631; was 0.927 at 354c, stale after 404c) | ledger N1; `results/354c-incidence-nine/report.md` | not measured here: the headline uses the nine, so no default-against-off pair in 366c | not measured: no pair run (the six-only scope is the other setting) |
| N2 | I-D4a centre 6.14 from the pack (register had 5.94 on calendar-2021 GDP) | derived (pack GDP basis) | 6.14 | ledger N2 (355c) | the headline does not sample I-D4a, so the wealth scale is 1 on every path | none at the headline (366c, N10 wealth scale: 0 on every measure) |
| N3 | The household arm reads the pack's GDP and wealth, not the register's I-D4a | derived | 6.14 against 5.94 | ledger N3 (345c triage) | not measured | not measured: no switch |
| N4 | `line_anchor: external`: the lines' aggregate growth scaled to the index plus 1.1 (a) or 2.1 (b) points | scenario choice | flows scaled to 81% (a) and 0% from year 1 (b); class gains to about 76 to 79% by year 100 | ledger N4; `results/341c-line-anchor/report.md` | wealth over GDP at year 300 falls from 504 to 21 to 36 times (a), from 5,019 to 148 to 297 times (b); the nine take 6 to 9 years longer (a) and 33 to 59 (b); the nine never finish in 44 to 47% (a) and 9 to 24% (b) of paths | the anchor slows the nine and lowers the payer share; the headline setting is the anchored one, so the unanchored run is the comparison (`341c-line-anchor/report.md`) |
| N5 | `line_growth: cohort`: a line cannot outgrow the aggregate | scenario choice | payer share at year 100: 100% to 80% (a), 90% (b) | ledger N5; `results/338c-line-growth/report.md` | the aggregate moves 0.05 to 0.15 points a year on the 335c lines | lowers the late payer share and slows the nine (`338c-line-growth/report.md`); no headline-point pair in 366c |
| N6 | Situations (a) and (b) calibrated to the payers' wealth growth over GDP | derived (calibrated) | 1.05 and 2.05 points on the taxed measure against 1.1 and 2.1 | ledger N6 (255c) | the two situations differ by far more than any other row: political failure at x 20, N1: 69.2% (a), 49.0% (b) | (b) fails less and completes sooner at every x and N (`results/268c-council-scenario/pace-map-tranche.md`); which of the two is closer to the UK is the author's reading, not sourced (`lever-register.md`) |
| N7 | Proportional incidence as a fallback for income tax, NICs and VAT | convenience (fallback) | `etb` moves at most 2 points | ledger N7 (315c) | at most 2 points on `etb` | not measured on failure |
| N8 | Pace x solved to 75% political success (23.7 a, 49.4 b) | retired as a pass line (author 2026-12-10) | n/a | ledger N8; 268c, 356c | replaced by the pace map | none: the map shows every x (`pace-map-tranche.md`) |
| N9 | Opening reserve 0.5% of year-1 GDP, descent start £10m, government running cost for 20 years | scenario choice (the author's point) | 0.5% | `model-specs/hand-picked-point-draft.md` | not measured at the point; the reserve sweep is a ribbon in 288c | no evidence on adequacy: no precedent for a value guarantee (`lever-register.md`, row 10) |
| N10 | Wealth scale: payer lines' wealth times one minus I-D5a at launch (factor 0.88); the I-D4a draw over its centre | derived (register row I-D5a); the I-D4a draw is sampled input | factor 0.88; I-D4a not sampled at the point | ledger N10; `results/362c-ledger-sizes/report.md` | payer loss off: political failure -6.1 pt (a, 16.5 to 10.4%), -0.5 pt (b, 0.7 to 0.2%); nine never finish -6.2 pt (a), 0.0 (b); six median +1 (a), +2 (b) years; nine median +3 (a), +2 (b); payer share year 30 +0.9 pt (a), 0.0 (b). Wealth scale: 0 on every measure | the payer loss raises failure and shortens completion by 1 to 3 years at this point; the wealth scale is neutral at the point |
| N11 | Printed decile composition shares normalised to sum to the decile's wealth | convenience | rounding of printed shares | ledger N11 | rounding only | none expected; not measured |
| N12 | Route units rescaled to the new value after a settlement or draw | convenience (bookkeeping) | 0.157% (a) and 0.227% (b) of line-years rescaled after a settlement; mean absolute rescale 1.55 and 1.00; 0.333% at a phase opening | ledger N12; `362c-ledger-sizes/report.md` | no off position, so no effect size | not measured: cannot be switched off |
| N13 | `income_scale` multiplies the lines' income | judgement | 1.3732686993201337 on the default run | ledger N13; `362c-ledger-sizes/report.md` (meta fields) | not measured | not measured |
| N14 | Market cap over GDP held at its opening level (`anchored`) | convenience (a simplification) | I-D7e | ledger N14 (293c) | not measured | not measured; OA-20261211-01 item 6 finds no evidence it is the right long-run path |
| N15 | Liquid assets of D1 floored at zero in the base | convenience | at the headline threshold W_min is 0.15 bn; D1 to D3 hold 0.0027, 0.0151, 0.0376 bn | ledger N15; `362c-ledger-sizes/report.md` | static: the floor does not bind at the headline threshold | none at the headline |
| N16 | Class floor: a line whose units are all zero cannot carry a flow | convenience (bookkeeping) | |N0| at most 1e-7, or 8,192 float spacings of the lien if larger (508c) | ledger N16 | the amount it adds is returned as `floor` (an alarm) | not measured here |
| N17 | A refund on a line with no positive non-pension balance goes to net financial | judgement (author accepted, decisions log 2026-11-23) | n/a | ledger N17 | not measured: no switch and no counter (a counter is a model change) | not measured: cannot be switched off |
| N18 | Pension lien written off beyond what the pension covers (limited recourse); `heir_floor` 0, 25 or 50% | judgement (author ruling 2026-11-23) | `heir_floor` swept | ledger N18 | not measured | not measured |
| N19 | The return sample drops years with a missing capital return or CPI | convenience (the sample is reported evidence: JST) | 117 of 149 consecutive pairs kept, 32 dropped for a missing value; kept sample arithmetic mean 4.74%, geometric 4.42%, sd 8.22% | ledger N19; `362c-ledger-sizes/report.md` | static; no off position (the dropped 21% of pairs is the closest bound) | not measured: cannot be switched off |
| N20 | A refund is at least zero | convenience | n/a | ledger N20 | not measured | not measured |
| N21 | Corporate levy by tranche: native holders pay and reclaim (net zero), 100% native attribution; foreign attributed pay `tau_f` | judgement | 100% native | ledger N21; decisions log | not measured | not measured; ONS puts overseas ownership of UK quoted shares at 58.8% (end-2024), which does not validate or refute the convention (OA-20261211-01, item 6) |
| N22 | Tail pension ceiling at the D10 mean pension per adult (I-D1l) | judgement | register row I-D1l | ledger N22; `362c-ledger-sizes/report.md` | ceiling off: political failure +3.3 pt (a, 16.5 to 19.8%), +2.3 pt (b, 0.7 to 3.0%); nine never finish +3.0 pt (a), +0.1 (b); six median -1 (a), +1 (b); nine median -2 (a), +1 (b); payer share year 30 -1.8 pt (a), -0.4 (b) | the ceiling lowers failure in both situations; completion moves 1 to 2 years either way |
| N23 | Fund cap `C = S* + L*` (flag `cap`, default true) | judgement | on | ledger N23 (213c, 349c) | not measured here | not measured here |
| N24 | `fund_cap` multiple of L* with `cap_release` replace, rebate or replace_safe | scenario choice | off by default; headline: off | ledger N24; `results/361c-fund-cap-fix/report.md` | on, with `replace` or `replace_safe`: political failure 100% in all 32 cells tested; `rebate` bounds L with 63 to 100% political failure | on, the cap raises failure to the ceiling and stalls the replacement; the proposal is the cap off (`361c-fund-cap-fix/report.md`) |
| N25 | Promise floor: a step opens only if S + L stays at c times the liability | scenario choice | off unless the lever is set | ledger N25 (313c) | no floor holds the promise in 54 of 72 cells (`lever-register.md`) | not measured at the headline |
| N26 | Fund target `Lt = max(lA, n (D + Delta))`; reserve lower bound `lb` times GDP | judgement | n 3 in the council runs; central n 0 (I-D8l) | ledger N26; `lever-register.md` | not measured here; no setting of n, p, s or A moves the pace (320c, `lever-register.md`) | not measured here |
| N27 | Threshold ladder: `steps` 14, `dwell` 1, `milestone` 1.0 | judgement | defaults | ledger N27 (317c) | not measured here | not measured here |
| N28 | Saving shapes: size 0.07; percentile midpoints of 14 lines; a floor keeps a line's wealth at or above zero for 100 years | judgement | 0.07 | ledger N28 | the floor's `saving_added_pts` is reported | not measured |
| N29 | Numeric tolerances 1e-9 (waterfall, replacement, fund design, kernel zero), 1e-12, class floor 1e-7 (or 8,192 lien spacings) | convenience | see ledger | ledger N29; `archive/project/2026-12-26/gates-inventory.md` | rounding noise at most 1e-12; the 1e-9 flag counts rounding-scale gaps as failures | the 1e-9 flag is labelled "numerical, not material" in the 288c outputs (section 5) |
| N30 | In-kind payment cap; excess beyond 1e-9 recorded as unpaid | convenience | 1e-9 | ledger N30 | recorded as `unpaid_B` | none |
| N31 | Green levy base clipped between the register's threshold and its high value | convenience | n/a | ledger N31; `362c-ledger-sizes/report.md` | not measured: no switch; the green schedule is used only in the static M5 comparison | not measured: cannot be switched off |
| N32 | The headline driver fixes the opening reserve, pace, n, p, the seeds and the two situations | judgement (the author's choices) | see `results/292c-headline/run.py` | ledger N32 | not measured | not measured |
| N33 | Level 1 draws are centred on the register's central for every id the run reads | convenience | n/a | ledger N33 | not measured | not measured |
| N34 | The fund's mean return lowered by its share s of an external asset base: the fall is (r0 - g) x (1 - (1 - min(s, 1))^(1/z)); one base, one elasticity for all assets, the spread of the draw unchanged, the gain on earlier purchases not counted; a share above 1 i | judgement | see ledger N34 | ledger N34 | not measured as a headline pair | not measured |

### 2.2 Assumptions the ledger does not carry as a row

| Assumption | Class | Value | Source | Measured size | Direction (measured) |
|---|---|---|---|---|---|
| No policy response: the pace and the rate schedule are fixed; the council never slows, pauses or reprices | scenario choice (a reference case) | `x` fixed per cell | `model-specs/pace.md`; brief 364c (held) | not measured: the reactive council is brief 364c, held until 288c has run | not measured |
| Behavioural effects (output, saving, productivity, efficiency, base growth, inbound investment, shock dampening, spending share, debt service) | scenario choice, at zero (the evidence-backed value) | 0 | `lever-register.md` sections 3 and "Evidence found" | swept at both signs in 311c and 333c; none in the headline | none at the headline; zero is a reference case, not a forecast |
| Whole-life refunds, including heirs; the promise may fail and the government's backstop is unlimited | scenario choice (design commitment) | `promise_regime` backstop, ceiling unlimited | `lever-register.md` (339c) | the backstop turns an unpaid refund into government borrowing; unpaid refund is 0 in every cell of the tranche map | a paid refund is not a self-financing one (borrowing share of paths: `pace-map-tranche.md`) |
| Return distribution: the JST history bootstrap, 1870 to 2019 | reported evidence | arithmetic mean 4.74%, geometric 4.42%, sd 8.22% after N19's filter | register I-D1a to I-D1g; `362c-ledger-sizes/report.md` | not measured: no alternative sample was run | not measured; a bootstrap cannot produce events outside the sample (OA-20261211-01, item 7) |
| Death phases: receipts and refunds are lumped into phases of a 30-year generation: **ten on the household arm** (`switches.N_PHASE`), six on the legacy arm | judgement (modelling choice) | ten phases (household), six (legacy) | `project/decisions.md` (149c: phase count explains the lumps, 11.1 / 6.7 / 4.6 / 1.0 points of GDP swing at 6 / 10 / 15 / 30 phases) | measured on the static M1a swing in 149c and on the headline in 441c (run 50377739171; `results/140c-death-phases/report.md`) | headline levels (medians, never-nine, fund at year 100, unpaid refunds) stable at 10, 15 and 30 phases; **but 446c report 5b (2026-12-20): in the cell pace x34, proactive council, fund return 3.5 the breach of the plain arm falls from 2.33% (b) and 1.73% (a) at 10 phases to 0.17% and 0.07% at 15; the breach at the lower fund return is calendar-sensitive (run 11 R4 carries a 15-phase arm);** 6 phases is the outlier on breach (1.3 against 0.7%); the mean M1a is 0.14 to 0.21 points of GDP lower at 30 phases than at 10; the year-by-year M1a swing in years 5 to 30 is a phase-count artefact (sd 6.5 points at 10 phases, 0.16 at 30), so quote means or windows |
| Joint income by wealth: independence within a band, an approximation (the register notes only quintile-by-quintile joint tables are published, ONS ad hoc 12301 and 15140; 434c sweeps a copula) | derived (approximation) | I-D9a to I-D9h | `lever-register.md` section 1; OA-20261211-02, item 6 | not measured | not measured |
| The nine taxes' incidence by decile, proportional by default | convenience (fallback) | see N7 | `lever-register.md` | see N7 | see N7 |

### 2.3 Unmeasured, and rows that cannot be switched off

**Cannot be switched off (no off position, so no size by a paired run):** N12, N15 (static check only), N17, N19, N31. A counter would measure N12 and N17; N17 needs a model change (`362c-ledger-sizes/report.md`).

**Not measured, with a switch or a lever that could be run:** N34 (the size-dependent fund return: 413c varies z), N1, N3, N7, N9, N13, N14, N16, N18, N20, N21, N23, N25, N26, N27, N28, N29, N30, N32, N33, the return sample's alternatives, the joint income-by-wealth approximation, the unreactive council. These are listed together so a reader can see that most rows carry no measured size. Sizes measured so far cover N10, N22, N24 and N4, N5 in earlier reports; they are all that exists.

**Measured only at one point and one seed.** The 366c sizes are at x 10, N1, one seed of 1,000 paths; the study states a sampling increment of about 0.1 point on a share. They say nothing about other x or N.

## 3. The long-horizon limit

Years past about 100 are a mechanical extrapolation, not a projection. The model keeps compounding the lines under the anchor for 300 years, and the corrected ratios are still not credible at the far end: wealth over GDP at year 300 is 21 to 36 times in (a) and 148 to 297 times in (b) after the anchor (`results/341c-line-anchor/report.md`), against 504 and 5,019 before it; a bounded ratio would need a mean reversion of wealth to GDP, which the model does not have (decisions log, 341c). The fund is likewise unbounded wherever replacement is slow: in the headline fund (A2 s 6, cap off) the long reserve L is 151, 1,765 and 204,640% of GDP at years 25, 100 and the last year at x 10, N1 in (a), and 251, 2,171 and 218,705% at x 20, N3 in (b) (`results/361c-fund-cap-fix/fund_cap_fix.csv`, 200 paths by three seeds, medians). These are reported as a stress, not as a forecast. The 300-year share of paths that "ever fail" is a property of a long horizon: more years give each path more chances to breach once. A completion that does not happen within 300 years is "not complete by year 300", not "never".

## 4. The unreactive baseline

In every cell the council retires the taxes at a fixed pace `x` and never responds: it does not slow when the fund runs low, pause when a year fails, or reprice. The results are therefore the failure of an unreactive institution under a fixed rule, and "political failure" means that a committed replacement of a cut tax went unmet in some year, not that a real council would have let it. A council that responds could do better or worse: it could also respond too late or amplify a shock (OA-20261211-01, item 2). The reactive council is brief 364c; its zero-response case is this baseline, to be kept byte-identical. Failure here is a failure of the fund's stock under a permanent flow of cuts, as the cap study found (`results/361c-fund-cap-fix/report.md`): a released surplus buys cuts whose cost is a yearly flow, and the stock cannot carry a flow.

## 5. The classifiers and what sits beside each

A **classifier** turns a continuous outcome into yes or no by a threshold and is then reported as a share of paths; an **invariant** (an accounting identity, a byte-equality, a budget, a tripwire) must hold whatever the inputs. `archive/project/2026-12-26/gates-inventory.md` lists 47 gates: 27 invariants, 14 classifiers and 6 in between. The classifiers the project quotes most, and what the model keeps beside each today:

| Classifier | Threshold | What the share hides | Beside it (existing continuous output) |
|---|---|---|---|
| Political failure share (a committed replacement unmet in some year) | 1e-9 absolute, no materiality | the size of the gap, the years, the 300-year horizon | P11: shortfall P3, years unmet, peak and longest run, only with the replacement switch on |
| Fund failure share (a refund or running cost unpaid) | 1e-9 | size, duration, whether it is rounding | P10: total and peak in % of GDP, longest run, first year |
| Success at the 75% line, the boundary x | 75% (author; retired as a chooser, N8) | how badly the failing paths fail | the success curve over x and its interval |
| Bloc and `maj50` | above zero; 0.5 | the size of the position | the bloc series; fans and first-year thresholds requested 2026-12-09 |
| Never finishes | the horizon | censoring: "not by year 300" | completion curves (288c item 8) |
| Government draw share | 1e-9 | amount and years | cumulative draw and peak claim (built) |

**Reading rule.** A share is a secondary diagnostic. Read it beside its severity: the first-breach year (paths with none by year 300 are censored, not "never"), the maximum annual gap (median, P90, P95), the expected shortfall of the worst 5% of paths, gap-years and the longest spell, the cumulative gap, cumulative shares at years 30, 50, 100 and 300, materiality tiers on the fund-failure and unpaid-refund flags (any amount above 1e-9, above 0.01% and above 0.1% of GDP; the 1e-9 flag is "numerical, not material"), and completion curves. These are the 288c "Severity outputs" (author 2026-12-11); at the time of writing they are specified, not shipped (`archive/project/2026-12-26/gates-inventory.md`). A path that crosses a threshold by 1e-9 and one that stays short for decades count once each in a share and must not carry equal weight in the reading.

## 6. Other limits of the reading

- **One seed for the point, three for the grid.** The headline point is 10,000 paths on one seed; the grid cases are 10,000 paths; the ribbon and cube cells are 1,000 paths on three seeds. Sampling error is stated per table; no cell is a probability.
- **M5 and M8 in life.** The headline reads the tax burden and the comparison with the retired taxes in life (the net WDT of the year without the settlement at death). The with-death reading (M2d) is separate and is larger (the 117-window static read: 22.2% a year with death against 2.8% in life, `project/decisions.md`).
- **Income by wealth is an approximation** (independence within a band; joint tables are published by quintile only: `lever-register.md`; 434c sweeps the correlation), so the retirement's gain to a household by income decile is approximate.
- **The bloc and `maj50` are proxies.** They are modelled net positions of income deciles, not a measured voting coalition (OA-20261211-02, item 6). The threshold-descent speed evidence does not validate `maj50` (`lever-register.md`, row 09).
- **The ranges are not probabilities.** The swept levers are swept, not sampled: a ribbon is the range across the grid.

## 7. Which three assumptions matter most for how often failure appears (the guru's reading)

*This section is a reading by the guru, not a measured result, and the author may overrule it.* It quotes the measured sizes and the OpenAI note (OA-20261211-01), and it ranks nothing the runs have not measured.

1. **The pace `x`.** It decides most: political failure in (a), N1, rises from under 1% at x 5 to 18.1, 69.2 and 87.8% at x 10, 20 and 30, and the six's median completion falls from 166 to 87.5, 45 and 32 years (`results/268c-council-scenario/pace-map-tranche.md`). It is a design choice swept in the grid, not an assumption to be defended.
2. **The unreactive council and the unbounded stock under a permanent flow** (sections 4 and 3). The cap cells all fail (political failure 100% in 32 of 32 `replace_safe` cells) because a released stock buys a permanent yearly cost (`results/361c-fund-cap-fix/report.md`); with the cap off the fund is unbounded (L 151 to 218,705% of GDP). Whether a reactive council would avoid the failure is not measured (364c).
3. **The wealth-growth situation and the line rules** (N6, N4, N5). (a) against (b) moves political failure at x 20, N1 from 69.2% to 49.0%, and the anchor and cohort rules moved year-300 wealth over GDP by factors of 14 to 24 in (a) and 17 to 34 in (b), at the cost of a slower nine (`341c-line-anchor/report.md`). The payer loss N10 (-6.1 pt in (a)) and the tail ceiling N22 (+3.3 pt in (a)) are the next largest measured single moves at the reference point (`results/362c-ledger-sizes/report.md`); the others are unmeasured.

OA-20261211-01 (item 5) says the payer loss moves political failure by -0.1 pt in (a). That figure is 362c's, which 366c found wrong (a horizon error: `362c-ledger-sizes/report.md`, "The 362c mismatch"); the measured figure is -6.1 pt, and the note's description of the payer loss as "effectively neutral" does not stand. The note is an outside reading and is quoted here for the directions it gives, not for that number.

## 8. The run's numbers (S2, brief 367c)

Written 2026-12-12 after the headline run (288c, run 8). Every figure below is copied from the file named with it; none is computed here. **All of run 8's numbers are provisional** (the run record: one seed for the point, a labelled fund choice, an assumed running cost row), except the two labels the author settled on 2026-12-12: the chunking invariance and the reproduction of 359c counted from the start of replacement.

### 8.1 The run

Run [48854526971](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/48854526971) (brief 288c, commit `26d53309`, chunk 1000, 4 parts, 2026-12-11), both situations; x 5, 10, 20, 30 by levy N1, N2, N3 (grid cases of 10,000 paths; ribbon and cube cells 1,000 paths on 3 seeds); the point (x 10, N1) 10,000 paths on seed 20261118; 300 years; `line_anchor` external, `line_growth` cohort, backstop unlimited, `pace_carry` on, `incidence_scope` nine, fund A2 s 6 with the cap flag off (a labelled choice), effects zero. Acceptance: 614 jobs, 32 of 32 cases, flow identities failed in none, `failed` empty. It was compared by the run's read-only identity job with a second run (chunk 2000, one worker, 12 parts, run 48881889432); the author accepted `flows.csv` to rounding (6 of 153,600 rows, at most 1e-9). Source for this subsection: `results/181c-final-run/2026-12-11-run8/run-record.md`, `run-info.json`.

### 8.2 What the run found (the statements for the first paper)

Source: `results/181c-final-run/2026-12-11-run8/run-record.md` (statements 1 to 9) and `tables.md`. Intervals are binomial 95% at the path count unless said; completion times are calendar years from launch.

| # | At the reference (x 10, N1, 10,000 paths) | Situation (a) | Situation (b) |
|---|---|---|---|
| 1, 2 | The six retired, median (P10 to P90) | 95 (78 to 120) years | 78 (72 to 89) |
| 1, 2 | The nine retired, median | 222 (196 to 255) | 195 (180 to 217) |
| 1, 2 | Paths that never finish the six / the nine in 300 years | 0.7% / 15.1% | 0 / 0.04% |
| 3 | Political failure (a pause: the replaced revenue not raised in some year) | 16.5% (95% 15.8 to 17.2) | 1.2% (1.0 to 1.4) |
| 3 | Of which by year 100 | 0.8% | 0.3% |
| 4 | Failure by x 5, 10, 20, 30 (N1) | 1.5, 16.5, 64.1, 84.0% | 0.3, 1.2, 43.1, 71.1% |
| 4 | Failure by x 5, 10, 20, 30 (N3) | 0.9, 5.9, 42.2, 67.7% | 0.3, 0.6, 25.0, 53.8% |
| 7 | Unpaid refunds at the reference | 0 of 10,000 paths | 0 of 10,000 |
| 7 | A government draw (the backstop) | 1.0% of paths | 0.07% |
| 9 | Payers at year 30 | 53.5% of households | 61.0% |

The grid cases (x by levy by situation) have 10,000 paths each (`point.json`: grid cases 10000): a 95% half-width of at most 1 point. The 1,000-path, three-seed figure is the ribbon and cube cells. The draw shares are for the headline fund (A2 s 6, cap off); 359c's base fund gives 6.7% and 2.8%. Statement 8 (the net effective rate of the first 30 years, overall band, median path: 1.48% of wealth a year in life against 21.5% with death, 14.5 times) is never to be shown unlabelled: `m2_reading.csv` carries the cash-flow reading.

**The page's earlier figures against run 8.** Section 7 quotes 359c's grid (political failure in (a), N1 at x 5, 10, 20, 30 of under 1, 18.1, 69.2 and 87.8%). Run 8 gives 1.5, 16.5, 64.1 and 84.0% for the same cells. The two differ in settings (run 8 retires the nine taxes in the non-payer saving, uses cohort lines and the external anchor, and a different fund); neither replaces the other, and each figure is quoted with its source and settings. The headline numbers of the first paper are run 8's.

### 8.3 The predictions, held and failed

`results/292c-headline/predictions.md` was written before the run was read. Verdicts are the run record's (`run-record.md`, "The predictions"): **held** P1 to P6, P8, P9, P12 to P14 and P16; **held on structure, failed on level** P7 (the shortfall flag at 1e-9 is 1.46% against 0.63% at 0.1% of GDP, a factor 2.3, not several); **held on failure, not exactly on L** P10 (political failure is above 0 in over 90% of `replace` and `replace_safe` paths, with the fund stock at a median 23% (a) and 50% (b) of GDP, not 0); **failed** P11 (see 8.4); **not assessed** P15 (the ribbons then carried no failure-share column; 381c added it); **partly** P17 (flow identities exact; the 1,000 and 5,000 byte comparison replaced by the identity pair of 8.1; `incidence_scope six` default unchanged not tested on this run). Near misses: P1 (b) 1.22% is inside the 0.3 to 1.3% band but outside the stated interval 0.5 to 0.9; P4 x 5 is above the predicted "below 1%" and below its 3% falsifier. Three predictions that held are the page's own cautions: P9 (the fund stock above 1,000% of GDP at year 100: 1,730%), P3 (the draw 0.98%, payer share 53.5% at year 30) and P14 (14.5 times, in life against with death).

### 8.4 Severity: how bad, beside how often

Source: `tables.md`, section 2b (the point run, then the grid); the annual shortfall is the replaced revenue not raised in a year (the model's `unmet`).

- At the reference in (a), 16.5% of paths have a breach (above 0.01% of GDP in 15.9%). The worst annual gap over all paths has P90 14.4% and P95 21.4% of GDP; the expected shortfall (the mean over the worst 5% of paths) is 26.5% of GDP. Among breaching paths the median gap-years is 109 (P90 157) and the longest spell 87 years (P90 145). The first breach is late: P10 of all paths is year 186; 83.5% of paths are censored at 300.
- In (b) at the reference: 1.2% of paths, expected shortfall 3.5% of GDP, gap-years 5 (P90 14.9), longest spell 2 years (P90 5).
- Across the grid, a faster pace deepens it: in (a), N1 the maximum gap's P95 is 31.46% of GDP at x 20 and 30, with first breach at a median 131 years (x 20) and 81 years (x 30). No unpaid refund stock appears in any case shown (0.0% of paths).
- **How to read the gap.** The prediction P11 failed because it mistook the measure. `unmet` is the revenue of taxes already cut less what cash and the fund can pay in the year, so it scales with how much was retired when the fund ran dry; its ceiling is the whole retired revenue (31.46% of GDP at x 30, the six retired), and several P90 and P95 values sit on that ceiling. The model has no reinstatement of the cut taxes, so the gap persists every year after a breach: it is the unreactive baseline's consequence (section 4), not a graded shortfall (`run-record.md`, "Guru read of P11"). Whether a reactive council avoids it is 364c's question.

### 8.5 What a failure looks like

Source: `results/382c-failure-archetypes/report.md` (382c, from run 8's paths at the point). Each threshold there is a proposal with its evidence; none is chosen.

- In (a): 84.1% of paths never breach; 15.9% breach. Almost all breaching paths (1,432 of 1,586) breach after year 100 and are still in breach at year 300; 3 breach by year 100 and 151 recover. In (b): 99.1% never breach, 0.8% breach and recover (median spell 2 years), 6 paths end in breach, none collapse early.
- The typical path to a breach is one slow drain: L peaks around year 100 to 120 and the report's time for it to fall 10% below the peak is 13 to 16 (its `L_falls_10pct` column, median, (a)); the runway (L over the structural gap) drops under 30 about 36 years before the first breach, under 20 about 23, under 10 about 10 and under 5 about 4.
- The archetypes in 4 and 5 (the long persistent hole and the late slow drain) share one mechanism; they differ only in how long the spell lasted before the 300-year horizon ended, so the split is a horizon effect (section 3).
- The old flags do not grade a breach: the fund flag at 1e-9 catches every breach path and is a near copy of the breach; the "never finishes" marker mixes short and long breaches.

### 8.6 Why the stock grows, and what its size means

Source: `results/383c-fund-size/report.md` and `bases.csv` (383c S1 and S2, 24 cells, 1,000 paths, one seed; runs 48951777468 and 48955843252).

- **Why.** In (a), x 10, N1 the median L is 57% of GDP at year 10 and 134% at year 20, filled by the receipts; from year 21 its own return exceeds the receipts, is 81% of each decade's change by years 31 to 40 and above 100% from year 91. The return (median 4.77% a year) against GDP growth (1.57%) gives about 3 points a year of growth of L as a share of GDP. The pause is 0% of path-years in years 11 to 110 and there is no release (the cap is off, a labelled choice), so neither the pause nor an unreleased surplus is the cause. The only outflows are the running cost (0.2% a year of the stock) and the cuts at a fixed pace. Median L at year 100 in (a), N1: 2,159, 1,810, 616 and 30% of GDP at x 5, 10, 20, 30 (run 8's 1,730% at x 10 is 10,000 paths).
- **What size means.** The evidence note (OA-20261212-01, unverified, not read at source) found no size at which a fund controls its government; there is no threshold on this page. Read against its bases in (a), x 10, N1, L passes the whole of household wealth between years 50 and 70 and is 25 times annual receipts when it reaches 1,000% of GDP (year 70); the fund's payments towards the replaced taxes reach 55% of receipts (Alaska's reported share) at a median year 177 in 90% of paths, with a ceiling of 76.4%. The model has no equity allocation (A2 is a reserve-target rule); the share of a domestic equity market is therefore a labelled assumption in `bases.csv`.
- **A stress, not a forecast.** The stock reaching 186,520% of GDP at year 300 (run 8, (a)) is reported plainly as a stress of the rule.

### 8.7 What run 8 does not establish

- No number above is a probability of the UK outcome; the ranges are swept, not sampled (section 6). One seed for the point.
- The council is unreactive (section 4); the severity of 8.4 is that baseline's consequence.
- Statement 5's caveat (8.4) must travel with it; the 359c, 361c and 366c figures of sections 2 and 7 are one point, one seed.
- The completion times are from launch; counted from the start of replacement, the point matches 359c (the run record's reproduction check).

## Sources

`model-specs/assumptions-ledger.md`; `results/362c-ledger-sizes/report.md` (366c, run 48777409346); `results/268c-council-scenario/pace-map-tranche.md` (359c); `results/361c-fund-cap-fix/report.md` and `fund_cap_fix.csv` (361c, run 48743352345); `results/341c-line-anchor/report.md` (341c); `results/338c-line-growth/report.md`; `archive/project/2026-12-26/gates-inventory.md` (365c); `model-specs/lever-register.md`; `project/decisions.md`; `archive/project/inbox/from-openai/OA-20261211-01-reporting-severity-and-assumption-direction.md` and `-02-what-the-results-establish-and-next-steps.md`; `results/292c-headline/predictions.md`; `results/181c-final-run/2026-12-11-run8/run-record.md`, `tables.md`, `run-info.json` (288c, run 48854526971); `results/382c-failure-archetypes/report.md` (382c); `results/383c-fund-size/report.md` and `bases.csv` (383c, runs 48951777468, 48955843252); `archive/project/inbox/from-openai/OA-20261212-01-fund-influence-and-government-control.md`.
