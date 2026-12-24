# 267c: the tolerant zone in v3

Driver `zone.py`, tables `tables.py`; files `results.json`, `zones.csv` (every edge, every run), `curve.csv` (every alpha, every run), `tables.md` (the tables quoted here). 1,000 paths, seed 20261118, tolerance |C.1| < 2 points, TW(1) as denominator unless stated. Nothing under `model/` changed. The study takes 20 seconds, so it ran in the session, not on Actions (the brief asks for Actions only over about 10 minutes); no workflow was added.

## 1. Inventory: what runs today for O7 and OD1

| Question | Answer (read from the code; the run-5 outputs checked) |
|---|---|
| Does it run? | Yes. `out_support.per_path` computes `declaration_runs` -> `declaration_curve` -> `tolerant_zone` for every run, and `cells` writes O7 (mean lower edge, mean upper edge) and OD1 (M7c and M7d at the eight alphas, mean with p10 and p90). All four full runs (`181c-final-run/2026-11-29-run2` to `2026-12-03-run5`) hold both. Run 5, S_central: O7 0.773 to 1.254; S_low 0.596 to 1.710; S_high 0.897 to 1.126. M7c at alpha 0.75 is -0.96 (p10 -6.0, p90 4.7), at 1.25 it is 2.13 (-3.9 to 7.4). So the author has these numbers but nobody has read them as a zone. |
| On which arm? | On none: `declaration_runs` calls `K.run_lines` with no hook, so it is the legacy kernel on one Route C line whatever the run's arm. It takes only the schedule's rate function and the first G + 1 = 31 years of the run's growth paths `raw.g`. The household arm, its accounts and the 255c reinvestment (a wrapper on `HouseholdHook._year`) never reach it, so **the corrected growth cases cannot change O7 or OD1 as they are**. |
| Consumption | 0. `declaration_runs` has no consumption argument (094r's doubt is confirmed by the code). I-D14c (3.5% of net worth a year) is not passed. |
| Refund and verification rules | Kernel defaults: `c_cap` units, `verify_down` allow, no verification hazard (`lam_C` 0, so no Cv tranche), no death verification, no Route D. I-D14a (5%) is not passed. The v1 and v2 zone used `c_cap` units_and_value, `verify_down` reset and c 3.5% (`model-specs/i1-gap.md`). Refunds: the kernel refunds when declared wealth falls, symmetric in tax terms, assessed on the declared value; M7d is the difference in refunds against alpha 1. |
| What the line is | One Route C line of I-D14h = £20m, all declared (the third-party share is 0); w_min is £0.15m a person at ratio 0.5, so the line sits 133 times the threshold, on the schedule's plateau. A single band. |
| Grid | The manifest's eight alphas (0.5, 0.75, 1, 1.25, 1.5, 2, 3, 5); the edge is interpolated linearly between grid points; an edge on the grid's end means the zone runs past it. Read off the eight alphas the zones are almost the same as off the fine grid (`tables.md` section 6), so the grid is not what matters. |
| Zone empty? | Cannot happen by construction: C.1(1) = 0 whichever path. The "share empty" I report is the share of paths with a zone narrower than one fine step (0.025): 0 in every run. |

**Missing, in order of effect on the answer:** (a) consumption and the verification hazard (they change the sign of C.1, section 3); (b) the Route A and B share (the line is all Route C; 080r says routes C and D hold about 25% of value and A and B are true by rule); (c) bands: one V0; (d) the household arm and corrected growth; (e) nothing counts payers: no challenge, no buy-out, no penalty exists in the model.

**Proposal (no `model/` change made).** In `core/support.py` give `declaration_runs(rate_fn, g, V0, alphas, consumption=0.0, lam_C=0.0, v0_share_C=1.0, **book_kw)`, pass `consumption=consumption, lam_C=lam_C, **book_kw` to `K.run_lines` and build `V0` as `{'C': q * V0}` plus `{'A': (1 - q) * V0}` when q < 1 (the `runs` function in `results/267c-tolerant-zone/zone.py` is that change as a copy, and equals `declaration_runs` bit for bit at its defaults: checked). In `out_support.py` line 106 pass `consumption=_row(env, 'I-D14c') / 100`, `lam_C=env.lam['lam_C']` and `v0_share_C` from I-D13c (or C and D together), keeping the eight-alpha grid. Whether the author wants that is for the author: the defaults reproduce today's O7. A further fix is out of reach of the line: the corrected growth works through the household arm, which a single line does not have; the study below puts the extra growth on the line instead.

## 2. The zone (217c schedule, Route C line only)

"asis" is `declaration_runs` unchanged (c 0, no verification: what O7 computes). "both" is c 3.5% (I-D14c) and a 5% verification hazard (I-D14a): the runner's own settings for the wealth lines. Growth cases: g0 no extra growth (the Route C line is untouched by the corrected net-financial-and-pension reading, so g0 is also the corrected reading for this line); g1 and g2 add the 255c all-class extra gain d (1.79 and 3.51 points a year, `results/255c-headline-corrected/solve.json` cases 3 and 4) to the line's growth every year, which is what the curve does if growth of 1.1% and 2.1% a year of payer wealth reached the line. Mean gross return of the paths: 4.7% a year, standard deviation 8.1%.

Edges, p10 / median / mean / p90 over paths (full set in `tables.md` section 1; V20 = £20m, V5 = £5m, V1 = £1m):

| growth | band | run settings | lower edge | upper edge |
|---|---|---|---|---|
| g0 | V20 | asis | 0.595 / 0.929 / 0.869 / 0.967 | 1.032 / 1.069 / 1.145 / 1.320 |
| g0 | V20 | both | 0.704 / 0.895 / 0.857 / 0.959 | 1.044 / 1.134 / 1.243 / 1.583 |
| g0 | V5 | asis | 0.553 / 0.851 / 0.788 / 0.939 | 1.056 / 1.114 / 1.191 / 1.419 |
| g0 | V5 | both | 0.530 / 0.840 / 0.801 / 0.940 | 1.067 / 1.218 / 1.427 / 2.088 |
| g0 | V1 | asis | 0.575 / 0.679 / 0.677 / 0.776 | 1.154 / 1.275 / 1.337 / 1.613 |
| g1 | V20 | asis | 0.856 / 0.959 / 0.924 / 0.976 | 1.024 / 1.040 / 1.076 / 1.136 |
| g2 | V20 | asis | 0.942 / 0.972 / 0.960 / 0.981 | 1.019 / 1.027 / 1.037 / 1.055 |
| g2 | V20 | both | 0.563 / 0.914 / 0.856 / 0.964 | 1.037 / 1.091 / 1.221 / 1.511 |
| g2 | V5 | both | 0.500 / 0.837 / 0.774 / 0.930 | 1.069 / 1.165 / 1.361 / 1.969 |

- **Where the zone is.** At £20m and no extra growth the median zone is **0.93 to 1.07** (mean edges 0.87 to 1.14, skewed by paths with very wide zones); with the model's own run settings 0.90 to 1.13. At £5m it is 0.85 to 1.11 (asis) and 0.84 to 1.22 (both). At £1m, near the threshold, it is 0.68 to 1.27. My reading, not tested: the zone is wide where the rate is still rising with wealth and narrow on the plateau, where a mistake in alpha moves the base one for one.
- **Extra growth narrows it** in the unchanged model: at £20m the median zone shrinks from 0.93 to 1.07 (g0) to 0.96 to 1.04 (g1) and 0.97 to 1.03 (g2), because more growth means more tax in pounds for each point of alpha. With consumption and verification in (both) the effect nearly vanishes: 0.895 to 1.134, 0.884 to 1.130 (g1), 0.914 to 1.091 (g2) at £20m.
- **Empty zones.** No path has a zone under one step in any run (share 0). The share of paths whose lower edge sits on the grid end (0.5) is 6% (V20 asis), 17% at £5m with the hazard, 19% at £5m both at g2; the upper edge reaches 5.0 on at most 4%, except q 0.08 below.
- **The two settings flip the sign of C.1 for understatement.** asis, understating lowers the credited net tax (C.1 -4.5 at 0.75, V20, g0), so O7 asis counts a tax saving from understating as part of the zone's tolerance. With consumption, understating raises it (C.1 +8.8 at 0.75 in c; +5.7 in both). The mechanism I read in the numbers, not proven in code: consumption sells units, tax is settled in units at the declared price, so a low declaration hands over more units for the same credited pound. M7c is net credited tax, not wealth.

## 3. Consequence for each alpha (V20, g0, 217c; mean over paths; `curve.csv` has all)

| alpha | asis: C.1 | asis: M7d | asis: TW change % | both: C.1 | both: M7d | both: TW change % | both: C units verified by the sale |
|---|---|---|---|---|---|---|---|
| 0.5 | -5.75 | 15.2 | -33.7 | 12.8 | 23.8 | -26.9 | 73% |
| 0.78 | -4.09 | 7.3 | -14.9 | 4.86 | 9.8 | -11.0 | 77% |
| 0.9 | -2.05 | 3.8 | -6.7 | 1.97 | 4.2 | -4.8 | 78% |
| 1.1 | 2.29 | -6.8 | +6.7 | -1.63 | -3.7 | +4.4 | 79% |
| 1.25 | 6.08 | -21.6 | +16.8 | -3.57 | -8.8 | +10.4 | 80% |
| 1.5 | 13.3 | -46.9 | +33.2 | -5.89 | -16.5 | +19.0 | 81% |

(TW change: terminal true wealth of the line against alpha 1, in percent of TW(1). M7d positive: refunds forgone; negative: refunds gained.)  The curve at 2, 3 and 5 is in `curve.csv`; run 5's S_central OD1 has M7c 13.4, 40.6 and 134.7 there.

- **The model's rules, stated.** Each year a share lam_C = 5% of the unverified Route C units moves to a true-price tranche (an expected value, not a per-payer event); by the sale year 73 to 81% of the units have been reassessed (1 - 0.95^30 = 78.5%; the share varies with alpha because units paid in kind leave the family's tranche). Nobody is "bought out or challenged" in this curve: Route D's corrective auction (I-D14b) is not in `declaration_runs`, and there is no per-payer event, no penalty and no detection probability to count. asis, the verified share is 0 by construction.
- **Steeper for understatement?** In pounds of terminal wealth, no: the TW change is nearly symmetric (-16.9% at 0.75 against +16.8% at 1.25, asis; -12.7 and +10.4 both). Understating from 0.9 to 0.78 costs about 7 points of terminal wealth for each 0.1 of alpha (asis); overstating from 1 to 1.25 gains about 7 per 0.1. In M7c the overstatement side is steeper asis (+6.1 at 1.25 against -4.5 at 0.75) and the understatement side is steeper both (+5.7 against -3.6). In refunds the sides are not symmetric: understating forgoes 8.2 points at 0.75 and overstating gains 21.6 at 1.25. Overstatement still ends with more nominal true wealth than honest declaration, the nominal result of VAL 7.1 that the old paper says does not survive discounting (C.12); M7 is undiscounted, so nothing here says overstatement is deterred.
- **Where 0.78 sits.** Outside the zone at £20m: the median lower edge is 0.93 (asis) and 0.90 (both), and the share of paths for which |C.1(0.78)| < 2 is 17% (asis) and 16% (both). At £5m the median edge is 0.85 and 0.84, so 0.78 is below it, with 39% and 34% of paths inside. At £1m it is inside (median edge 0.68; 91% of paths inside, asis). At 0.78 the line gives up 7.3 points of refunds (asis; 9.8 both) and 14.9% (11.0%) of its terminal wealth. 080r's reading, observed understatement at or near the zone's edge, holds only in the £5m band and for the model's run settings; on the plateau (£20m, the O7 reference) the observed depth is clearly beyond the edge, and near the threshold it is well within.

## 4. Sensitivities (V20, g0, asis unless stated; mean-edge columns in `tables.md`)

| | lower edge median | upper edge median |
|---|---|---|
| Weaker schedule (k_ln 0.5, tau_m 0.5) | 0.547 | 1.522 |
| 217c | 0.929 | 1.069 |
| Stronger (k_ln 2, tau_m 0.9) | 0.947 | 1.053 |
| Weaker, both | 0.755 | 1.391 |
| Stronger, both | 0.917 | 1.099 |
| Route C share q 1 (O7) | 0.929 | 1.069 |
| q 0.5 | 0.858 | 1.138 |
| q 0.25 (C and D together, 080r) | 0.715 | 1.275 |
| q 0.08 (I-D13c alone) | 0.500 | 1.894 |
| TW(1) (author's choice) | 0.929 | 1.069 |
| TW(alpha) | 0.932 | 1.072 |

- **Schedule.** A weaker schedule widens the zone a lot (0.55 to 1.52); a stronger one narrows it a little (0.95 to 1.05). The stronger schedule's mean edges (0.897 and 1.126) agree to three digits with run 5's S_high (0.897 and 1.126), and the weaker's (0.607 and 1.646) with S_low (0.596 and 1.710) to the first digit: the driver reproduces O7 as the runner computes it (I did not look up S_high's own parameters, so I do not rule out chance).
- **Third-party reporting.** Because C.1 is over the whole holding's TW(1), the zone scales roughly with 1/q. With C and D at a quarter of the holding the median zone is 0.72 to 1.28 and **0.78 sits inside it**; with Route C alone at 8% the lower edge is on the grid end (0.5) in 80% of paths and the upper 1.89. Where third-party reports cover three quarters of the wealth, an understater's exposure on the whole holding is small even at 0.78.
- **Denominator.** TW(alpha) instead of TW(1) moves each edge by 0.003 to 0.007 at £20m (0.929 to 0.932, 1.069 to 1.072; both: 0.895 to 0.899 and 1.134 to 1.141): not a decision that matters for v3. v1's 1.85 against 1.80 (B1) is a bigger gap than any here.

## 5. v1's zone against v3's

v1: 0.10 to 1.85 (TW(alpha)) and 0.10 to 1.80 (TW(1)), at constant growth 10.45% a year, N 30, alpha step 0.05, tolerance 2 points (`v1-errors.md` B1), with the old rule set and c 3.5%. I ran v3's line at that growth, 217c, £20m: **0.98 to 1.02 asis; 0.96 to 1.04 with c 3.5%, and the same with the v2 rules** (`tables.md` section 5). With v3's own growth paths the zone is 0.93 to 1.07 (median). v3's zone is far narrower than v1's in every setting I could run; the old paper's 0.8 to 1.5 is nearer but still wider on the upper side.
**What I can and cannot explain.** The difference is not the growth path (constant 10.45% narrows v3's zone further), not consumption, not the book rules (units_and_value, reset), not the denominator, not the grid. What remains and I did not check: v1's schedule and rate function (the plateau makes the v3 zone narrow; v1 may have kept the line below the plateau), v1's sale-year treatment and its `TW_settled` terminal definition (VAL 1.03), and the v1 `c1` metric. I could not rebuild the v1 figure from v3's kernel, so the difference is stated, not explained. Next step: run `wdt_analytics.c1` from the v1 code path with the 217c rate function in place of v1's.

## 6. What the zone says, and what the model cannot show

- **Statement.** For a single Route C holding of £20m, with the model's run settings, misdeclaring by up to about 10% either way (0.90 to 1.13) changes the net tax paid by less than 2 points of the honest terminal wealth. Past that M7c moves about 1.7 points per 0.1 of alpha (asis, 0.9 to 0.78; 2.1 both), with the sign of the net-tax effect set by consumption. The same holding loses 11 to 15% of its terminal wealth by understating to 0.78 and gains 10 to 17% by overstating to 1.25 (nominal). Evidence-depth understatement (0.78) is outside the zone for large holdings, near its edge at £5m and inside for small ones; on a whole holding in which third parties report most of the value it is inside.
- **Incentive meaning.** The zone is where the model treats a wrong declaration as nearly free. Where the line is 100% Route C and the schedule is on its plateau, it is narrow, so the model punishes understating to 0.78 through refunds forgone and terminal wealth, not through net tax in the asis curve (where understating lowers it). Whether a taxpayer is therefore deterred depends on the sign of C.1 (consumption), which the O7 as run does not carry.
- **Cannot show.** An enforcement probability (the hazard lam_C is a fixed share of units a year, not a decision of an authority and not tied to alpha); a penalty (there is none in the kernel); behaviour (alpha is a fixed strategy, not a choice, and nobody changes it); discounting (M7 is nominal; an overstater's nominal gain is the old paper's C.11 result); the household arm and the 255c corrected growth (the line has no ledger); payers counted by event.

## Sources
`model/model_v3/core/support.py` `declaration_runs`, `declaration_curve`, `tolerant_zone`; `runner/out_support.py`; `core/kernel.py` `run_lines`, `step_year`, `verify_C`; `model-specs/metrics.md` M7, M7c, M7d; `model-specs/outputs.yml` O7, OD1; `model-specs/inputs.md` I-D14a, I-D14b, I-D14c, I-D14h, I-D13a to I-D13d; `research/notes/080r-declared-alpha-evidence.md`; `research/model-audit/v1-errors.md` B1; `papers/legacy/5_Valuing_Wealth.md` section 7; `results/181c-final-run/2026-12-03-run5/outputs.json`; `results/255c-headline-corrected/solve.json`.
