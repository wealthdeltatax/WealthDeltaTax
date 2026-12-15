# Ledger of assumptions and normalisations

Seeded by the guru 2026-12-10; completed by brief 358c (read-only search of the code, the register, the decisions log and the reports; nothing in the model was changed). Every rescaling, normalisation, calibration, cap or substitute that makes one number fit another gets a row; a brief that adds one adds the row (`project/agents/agent-code.md`).

Columns: **Id**; **What** (and why); **Where** (file and line, or register row, or decision); **Size** on a default run, or "not measured"; **Labelled** (is it stated in an output, a report or a setting, and where; "code only" means a comment in the source and no output field); **Status** (sourced, calibrated, judgement, convenience); **From** (introducing brief or decision, "not traced" where the search did not find it). Class labels (367c): the Status words map to the classes of `model-specs/limitations.md` as sourced = reported evidence, calibrated = derived, judgement = judgement, convenience = convenience, scenario and author's choices = scenario choice; the page gives each row's class. N1 to N9 are the guru's seed rows; N10 on were found by this search. Line numbers are those of main at 18ad92d1 and will drift.

## A. Scalings to a target

| Id | What | Where | Size | Labelled | Status | From |
|---|---|---|---|---|---|---|
| N1 | The nine's incidence scaled so the nine's pounds per household equal the household tax bill (one factor, 0.927: the bill 23,106 over the nine's 24,924; the six alone are not scaled) | `core/burden.py`, `runner/runner.py` (`incidence_scope: nine`) | national receipts per household about 24,900 against the pack's household total tax about 23,100 | yes: the run label under `incidence` (scale, method, rule), `results/incidence-nine/report.md` | judgement (author ruling 2026-12-10): the pack and the national accounts differ; one factor, no evidence for any other split | 354c |
| N2 | I-D4a centre 6.14 from the pack (the register had 5.94 on calendar-2021 GDP 2,284) | `model-specs/inputs.md` I-D4a; `runner` `ctx.centre` | a sampled run centres on 6.14; a default run uses the central itself | (J) row and decision line | judgement: pack GDP basis | 355c |
| N3 | The household arm reads the pack's GDP and wealth, not the register's I-D4a | `data/country-packs/GBR/wealth_distribution.csv` | 6.14 against 5.94 | no | pack over register | 345c triage |
| N4 | `line_anchor: external`: the lines' aggregate growth scaled to the index plus 1.1 (a) or 2.1 (b) points; saving and accrual first, then every class gain | `runner/line_anchor.py`, `core/arm.py` | flows scaled to 81% (a) and 0% from year 1 (b); class gains to about 76 to 79% by year 100 | report and run label (`line_anchor` in the scenario label) | scenario | 341c |
| N10 | Wealth scale: every line's wealth scaled by the I-D4a draw over its centre, and the payer lines' wealth by one minus I-D5a at launch | `runner/runner.py:182` (`statics`), docstring lines 24 to 25 | measured 366c (`results/ledger-sizes/report.md`; replaces 362c's provisional figures): wealth scale is 1 on every path at the headline point (I-D4a is not sampled there), so no difference; payer loss (I-D5a 0.12, factor 0.88) off, against the default: political failure -6.1 pt (a, 16.5 to 10.4%) and -0.5 pt (b, 0.7 to 0.2%); nine never-finish -6.2 pt (a); six and nine completion median +1 and +3 years (a), +2 and +2 (b); payer share year 30 +0.9 pt (a), 0.0 (b); borrowing paths -0.4 pt (a), +0.1 (b) | yes: point.json `meta.ledger.N10` (wealth scale and payer factor, mean, min, max over paths; `final_run.ledger_meta`, 362c) | calibrated to a sampled input | not traced |
| N11 | The pack's `decile_composition` shares are printed rounded, so they are normalised to sum to the decile's wealth | `runner/arm.py:78` (`line_state`) | rounding of printed shares | code only | convenience | 117c |
| N12 | When a settlement or draw changes a line's value, the route units are rescaled to the new value (one factor per line); a route price left at 0 or below is restored to the opening route mix | `runner/arm.py:99`, `:161`, `:230`, `:241` | measured 366c: on the default run after a settlement 0.157% of line-years (a) and 0.227% (b) are rescaled, mean absolute rescale 1.55 (a) and 1.00 (b); at a phase opening 0.333% of line-years, mean absolute rescale 0.26; no switch, so no effect size on the headline measures | yes: point.json `meta.ledger.N12` (share of line-years with a rescale, mean absolute rescale; the household hook's counters `rs`, 362c) | convenience (bookkeeping) | 132c, 133c, 137c, 138c |
| N13 | Household arm input `income_scale` multiplies the lines' income (the band means) | `runner/arm.py:300` | 1 on a default run | yes: point.json `meta.ledger.N13` and the run label (`scenario.income_scale`) | judgement | 117c |
| N14 | Market cap over GDP held at m0 (I-D7e) in every year (`anchored`); `compound` is the size study only | `core/levy.py:65` to `:69` | not measured | code only | convenience (a simplification) | 293c |

## B. Substitutions and fallbacks

| Id | What | Where | Size | Labelled | Status | From |
|---|---|---|---|---|---|---|
| N7 | Proportional incidence as a fallback for income tax, NICs and VAT | `core/burden.py` (`incidence: proportional`) | `etb` moves at most 2 points | no | fallback | 315c |
| N15 | Net financial wealth of D1 is net debt: liquid assets are floored at zero in the base | `core/base.py:148` | measured 366c (static): at the headline threshold W_min is 0.15 bn; the D1 to D3 lines hold 0.0027, 0.0151, 0.0376 bn, all below it, so the D1 liquid floor does not bind there; no run difference | no | convenience | not traced |
| N16 | A line whose units are all zero cannot carry a flow: a class floor (|N0| <= 1e-7) holds it; the amount the floor adds or removes is kept as `fl` ("an alarm, never tuned away"); a line with positive saving restarts from it | `runner/arm.py:146` to `:150`, `:160` | not measured here (the arm returns it as `floor`) | yes, returned as `floor` | convenience (bookkeeping) | 127c, 137c |
| N17 | A refund on a line with no positive non-pension balance goes to net financial | `runner/arm.py:186`; `core/revenue.py:146` | not measured: no switch and no counter; counting refunds routed to net financial needs a counter in the arm, a model change (362c, confirmed 366c) | code only; decisions log 2026-11-23 | judgement, author accepted | 128c, 135c |
| N18 | Pension lien: tax a route could not pay is carried as a lien on the pension and written off beyond what the pension covers (limited recourse); `heir_floor` 0, 25 or 50 percent of the pension the settlement draw cannot take | `runner/arm.py:212`, `:230`; `runner/flow_switches.py:12`, `:27`, `:45` | not measured | yes for `heir_floor` (scenario label); code only for the write-off | judgement (author ruling 2026-11-23) | 132c, 133c, 138c |
| N19 | The return sample drops years with a missing capital return or CPI, and years that are not consecutive | `core/returns.py:35` to `:38` | measured 366c (static): of 149 consecutive pairs 117 kept, 32 dropped for a missing value, 0 for non-consecutive; kept sample arithmetic mean 4.74%, geometric 4.42%, sd 8.22%; no switch, so no run difference (closest bound: the dropped years are 21% of pairs) | no | convenience | not traced |
| N20 | A refund is at least zero: a negative stake is not a charge (both arms) | `core/kernel.py:231` to `:232` | not measured | code only | convenience | 223c, 224c |
| N21 | Corporate levy by tranche: native attributed holders pay and reclaim (net 0, 100% native attribution assumed, "conservative"); foreign attributed pay `tau_f` | `core/levy.py`; decisions log line 164 | not measured | decisions log only | judgement | 293c |
| N34 | Debt paydown: debt stock held at a fixed share of GDP and one real debt rate, recomputed each year (no separate debt account); `held` counts the retired money twice | `core/waterfall.py` (`paydown_setting`); `levers.json` | off by default; 1.75% real, 85.2% of GDP | yes: levers, the run record | assumed (JST R6 values) | 410c |

## C. Caps, floors and tolerances

| Id | What | Where | Size | Labelled | Status | From |
|---|---|---|---|---|---|---|
| N5 | `line_growth: cohort`: a line cannot outgrow the aggregate (one factor on the class balances; the account is kept closed) | `runner/line_growth.py:13` to `:16`, `:34` | payer share at year 100 100% to 80% (a), 90% (b); the aggregate moves 0.05 to 0.15 points a year on the 335c lines | report 338c | scenario | 338c |
| N22 | Tail pension ceiling (D10a, D10b, RL3, RL2, RL1) at the D10 mean pension per adult (I-D1l); the displaced wealth goes pro rata to the other classes | `runner/arm.py:82` to `:84`, `:300` | measured 366c, ceiling off against the default: political failure +3.3 pt (a, 16.5 to 19.8%) and +2.3 pt (b, 0.7 to 3.0%); nine never-finish +3.0 pt (a), +0.1 (b); six and nine completion median -1 and -2 years (a), +1 and +1 (b); payer share year 30 -1.8 pt (a), -0.4 (b); borrowing paths -0.1 pt (a), -0.2 (b) | register row I-D1l (central) | judgement | 119c |
| N23 | Fund cap `C = S* + L*` (flag `cap`, default true): surplus above it is released; with `cap` false it stays in L | `core/waterfall.py:14`, `:27`; `core/fund_design.py:9`, `:96`, `:104` | not measured here | yes, as a setting | judgement | 213c, 349c |
| N24 | `fund_cap` (a multiple of L*, release to faster cuts or rebate), off by default | `core/waterfall.py:15`; `core/replacement.py:178` to `:186` | off | yes, as a setting | scenario | 336c |
| N25 | Promise floor: a step opens only if S + L stays at c times Lambda_t after it is paid; the ladder's `floor` condition | `core/replacement.py:197` to `:201`; `core/threshold.py:72` | off unless the lever is set | yes, as a lever | scenario | 313c, 317c |
| N26 | Fund target `Lt = max(lA, n (D + Delta))`; reserve lower bound by `lb` times GDP | `core/waterfall.py:137`, `:191` | not measured | code only | judgement | 208c, 219c |
| N27 | Threshold ladder: `steps` 14, `dwell` 1, `milestone` 1.0 | `core/threshold.py:72` | defaults | yes, as levers | judgement | 317c |
| N28 | Saving shapes: size 0.07 a scenario value; percentile midpoints of the 14 lines; a floor raises saving so a line's wealth stays at or above zero for 100 years | `runner/switches.py:34`, `:37` to `:56`, `:99` to `:100`, `:193` | the floor's `saving_added_pts` is reported | yes (`floor_report`) | judgement | 145r |
| N29 | Numeric tolerances: `ZERO_TOL` 1e-9, `DUST_REL` 1e-12, `TOL` 1e-9 (waterfall, replacement, fund design), class floor 1e-7, family balance check 1e-7 | `core/kernel.py:57`, `:58`; `core/waterfall.py:28`; `core/replacement.py:32`; `core/fund_design.py:22`; `runner/arm.py:146`, `:217` | rounding noise at most 1e-12 (per the code comment) | not applicable | convenience | 171c, 280c |
| N30 | In-kind payment cap: a route paid in kind is capped at the units held; the excess beyond 1e-9 is recorded as unpaid, or handed to the cap callback | `core/kernel.py:74`, `:252` to `:253` | recorded as `unpaid_B` | yes (an output field) | convenience | 133c |
| N31 | Green levy base clipped between the register's threshold and its high value | `core/burden.py:332` | not measured: no switch; the two-tier green schedule is used only in the static M5 comparison, outside the headline measures (362c, confirmed 366c) | no | convenience | not traced |

## D. Inputs held fixed by the driver

| Id | What | Where | Size | Labelled | Status | From |
|---|---|---|---|---|---|---|
| N6 | Situations (a) and (b) calibrated to the payers' wealth growth over GDP on the taxed run (years 1 to 10 against 91 to 100) | `results/council-scenario/run.py`; 255c, 237c | 1.05 and 2.05 points on the taxed measure against 1.1 and 2.1 | partly | calibrated | 255c |
| N8 | Pace x solved to 75% political success on the arm as it was (23.7 a, 49.4 b); to be replaced by the pace map and the author's pick | `results/council-scenario/solve_*.json` | one number per situation | no | retired as a pass line (author 2026-12-10) | 268c, 356c |
| N9 | Opening reserve 0.5% of year-1 GDP, descent start £10m, government running cost for 20 years: the hand-picked point's choices | `model-specs/hand-picked-point-draft.md` | n/a | the point record | author's choices | 288c |
| N32 | The headline driver fixes the opening reserve, pace x, n, p, the seeds and the two situations; the council drivers fix a pace, a design and a reserve as given | `results/headline/run.py`; `results/*/run.py` | n/a | run meta | judgement (author's choices) | 288c, 268c, 299c, 293c, 310c, 313c |
| N33 | Level 1 draws are centred on the register's central for every id the run reads or draws; a default run reads the central itself | `runner/runner.py:68`, `:347`, `:423` | n/a | run meta | convenience | not traced |

## Search record

Terms searched in `model/model_v3/` (regex, case-insensitive): `rescal`, `normalis`, `normaliz`, `calibrat`, `anchor`, `fallback`, `fall back`, `np.clip`, `np.minimum`, `np.maximum`, `floor`, `tolerance`, `cap`, `centre`, `tol`, `1e-`. Hit counts by file: waterfall 41, arm 29, kernel 23, line_anchor 22, replacement 21, runner 18, switches 16, fund_design 14, flow_switches 13, revenue 13, burden 8, sweeps 7, line_growth 7, threshold 7, levy 7, out_sweeps 6, support 6, fund_switches 5, out_revenue 4, returns 4, pension_lien 3, effects 3, base 2, the rest 1 each.

Read: all hits in `core/waterfall.py`, `core/kernel.py`, `core/replacement.py`, `core/fund_design.py`, `core/burden.py`, `core/revenue.py`, `core/threshold.py`, `core/levy.py`, `core/support.py`, `core/returns.py`, `core/base.py`, `core/pack.py`, `core/cells.py`, `runner/arm.py`, `runner/runner.py`, `runner/flow_switches.py`, `runner/line_anchor.py`, `runner/line_growth.py`, `runner/switches.py`; the register rows by grep for `scale`, `centre`, `normalis`, `held`, `fixed`; `project/decisions.md` by grep for `rescal`, `normalis`, `calibrat`, `scaled to`, `fallback`, `substitut`; the seed rows and the decision of 2026-12-10 (354c).

**Not searched or not read in full:** the hits in `runner/sweeps.py`, `runner/out_sweeps.py`, `runner/fund_switches.py`, `core/out_revenue.py`, `core/pension_lien.py`, `core/effects.py` (counts only; likely more caps and floors, none read); the `(J)` rows of `model-specs/inputs.md` one by one (143 lines of `judgement-decisions.md` not walked; the (J) rows are judgement on inputs, not normalisations, except where listed above); the study reports in `results/*/report.md` (none searched, so a size reported there may exist for a row marked "not measured"); `tests/`, `research/`, `data/` and the build scripts; the council drivers' own caps beyond N8 and N32; any normalisation done in a driver's table script. "Not measured" means the search found no size, not that none exists.

## To do for the guru: rows that no output labels

Rows whose Labelled column is "no" or "code only", so that a reader of a run or report would not see them:

- Scalings: N3, N10, N11, N12, N13, N14 (N1 awaits 354c's factor statement).
- Substitutions: N15, N17 (decisions log only), N19, N20, N21 (decisions log only); N18's write-off.
- Caps: N26, N31.
- Inputs: N33.

Suggestion for the guru to rule on, not made here: which of these deserve a field in the run's `meta` (N10, N12, N13 first, since they change numbers on a sampled run), and which stay code-only bookkeeping (N11, N20, N29). Sizes to measure, if wanted, by a later brief: N10, N12, N15, N17, N19, N22, N31.
