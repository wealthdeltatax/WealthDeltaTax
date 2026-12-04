# 260c: how long to replace all nine taxes, and are the schedule bounds too low

Study run 47327547359 (read; artifact `nine-taxes-results`, `tables.md` sha256 prefix 11931906 after the log round trip; the first run 47292378877 failed at stage B and produced no results, see "Deviations"). Every number below is in `tables.md` (section numbers in brackets) and the csv files beside it. Stage A: the 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5) at 1,000 paths, three seeds pooled (3,000 paths per cell). Stages B and C: the sweep at 200 paths, seed 1, and the two winners at 1,000 paths by three seeds. Growth cases: none, net financial and pension 1.1% and 2.1%, all classes 1.1% and 2.1% (255c's corrected reinvestment).

## The plain answer

**Short answer to "how long on average to replace all nine": it depends almost entirely on the pace x, and in the model most paths never finish within its 100-year horizon. Where a path does finish, the mean is between about 31 and 74 years.**

- **The author's design (six in 10 years, x 10; phase two at m 0.1).** Fully funded it takes 110 years (analytic, [1]), which is beyond the model's 100-year horizon. In the runs the nine are never fully replaced within 100 years in 100% of paths in every growth case (median time to 50% replaced is 48 to 49 years, 90% and 100% are not reached) [2]. The six are fully replaced in 15 years in the median path (half in 10 years, 90% in 14).
- **Faster phase two.** At x 10 and m 1.0 the nine take 25 years in the median path, but only 0.1% to 19% of paths pass the political test without failure, depending on growth [2]. Among the paths that do reach 100%, the mean time is 31 years (no extra gain), 47 years (financial and pension growth) and 44 to 47 years (all classes) at that point. Share of paths that never reach 100% at x 10 and m 1.0: 93% (none), 71% (fin. 1.1%), 47% (fin. 2.1%), 61% (all 1.1%), 2% (all 2.1%).
- **Slower, more likely to survive.** At x 3 and m 1.0, the nine take 73 years among the paths that reach (median 50% at 50 years, 90% at 68 years); the never-share at 100% is 72% (none) down to 0% (all classes 2.1%). At x 2 the nine are not complete within 100 years in any run [2].
- **Conditions the number rests on.** It assumes the replacement rule as run (phase two opens once the six are fully replaced, each of the three moves m x a year, fill delay about 5 to 6 years), the 100-year horizon, and growth. The "mean over reaching paths" leaves out the paths that stop for political or funding reasons, so it understates the time for the whole population: read it together with the never-share. Growth matters mostly through whether a path survives, not through the pace, since the pace is set by the rule: the median T is the same in every growth case.
- **No average in the strict sense exists** for most of the grid, because the time is censored at 100 years in more than half of the paths at most cells.

## Step 1: analytic bound [1]

Base receipts (model pack, year 1, % of GDP): the six 8.11, the three 23.35, the nine 31.46 (the brief's 21% and 29% are 2018-21 figures). If fully funded the nine take 100 / x + 100 / (m x) years: x 2 gives 550, 300, 150, 100 at m 0.1, 0.2, 0.5, 1.0; x 10 gives 110, 60, 30, 20. The nine do not fit in 100 years at m 0.1 or 0.2 for x of 2, 3 and 5, nor at m 0.1 for x 10 (110 years); at m 0.5 they take 150 years at x 2 and 100 at x 3.

What it asks of the wealth tax (receipts over GDP divided by wealth over GDP, about 5.0 for payers and 5.6 for all wealth in year 1): the six about 1.6% of payers' wealth a year, the three about 4.7%, the nine about 6.4%, falling as wealth grows faster than GDP (to 0.8% to 2.3% of payers' wealth by decade 10 when growth is 1.1% or 2.1%). In income-tax terms, the six are 0.77 of today's income tax receipts, the three 2.2, the nine 3.0 times it. The author's illustrative design needs 4.3% of payers' wealth a year at year 60. These are what the replacement would need to raise, and the 2% cap on M2 is below them for the three and the nine, so the cap would stop a wealth tax from raising them on its own base; the cap bounds what a schedule can raise on its own wealth base, which is why the realised rows below matter.

Note: the first paragraph of `tables.md` section 1 ends with a sentence on total tax receipts being "about 9% of GDP in the model's WDT (M1a)"; that sentence is not checked and conflicts with the 31.46% for the nine, so it is not used here. Fixing it needs a rerun of `tables.py` and is listed in the follow-ups.

## Step 2: T(six) and T(nine) [2]

The full table is in `tables.md` section 2 and `t_217c.csv` (five growth cases by x 2, 3, 5, 10 by m 0.1, 0.2, 0.5, 1.0: success with Wilson interval, fund failure, T at 0.5, 0.9, 1.0 with the never-share, mean over reaching paths). The six at x of 2, 3, 5, 10 take 30 / 22 / 15 / 10 years to half, 50 / 35 / 23 / 14 to 90% and 55 / 39 / 25 / 15 to 100%, with 0% to 5% of paths never reaching them. The never-share for the nine is 100% at 100% replaced for every x of 2 and every m of 0.1 and 0.2 up to x 5.

## Step 3: the bounds, with provenance

| Bound | Where it came from | Judgement or arithmetic | Binds? |
|---|---|---|---|
| **M2 cap, `m2_cap_pct_per_year: 2.0`** (the wealth-tax-equivalent bound) | `model-specs/outputs.yml` line 9, amendment A5 of manifest `stage-V3-0-contract-2026-11-18` (`architecture.md` section 8.1), "set by the author 2026-11-18" | Judgement: a constant of the named-schedule choice rule. It is a post-hoc filter in `S.choose`, not a model input: the model runs any schedule | At the 217c schedule it is exceeded in one cell only: all classes 2.1%, decade 1, M2 2.10 [3]. In the sweep it excludes the low-ratio, high tau_0 schedules when growth is on (for example all classes 2.1%, tau_0 0.04 and ratio 0.15 is 2.42) [4]. It does not bind the feasibility map, whose M2 is on fixed gains and far lower |
| **Income-tax-equivalent counterpart** | `metrics.md` M2b: the payer's net WDT over the payer's income, reported as shares above 5, 10 and 20%; the table reports the mean over paths | There is no bound. The cap constant is on M2 only | Not a bound; the realised M2b of the 217c schedule is 13% of payer income (no extra gain, decade 1) to 18% (all classes 2.1%), and rises to 28 to 104% by decade 10 when wealth grows [3] |
| `m4a_floor_pct: 0` | same A5 row | Judgement: the schedule must leave the lowest-wealth households no worse off | Did not bind in any run; the 26 of 40 feasible points in the map are set by closure share |
| `closure_share_pct: 75` | same A5 row | Judgement: 75% of paths must close the fund | Sets the feasible set: 26 of 40 map points at every cap [4] |
| `levers.json` axes (tau_m 0.5, 0.7, 0.9; k_ln 0.5, 1, 2; tau_0 0.04; ratio 0.25, 0.5, 1.0) | `architecture.md` 3.3 and section 9 item 5: proposed, centred on v2's `logistic_ln_ref` point, author to confirm | Judgement | Yes in the sense that the named schedules cannot go above tau_0 0.04 or below ratio 0.25 or above tau_m 0.9 |
| cap of mu 1.111 | `decisions.md` line 740 (the council's pace governor, "cap of mu stays 1.111") | Arithmetic: 1 / 0.9 for tau_m 0.9 | Not found as a code constant in `model/`; not varied here |
| **Threshold ratio floor (new)** | `build_base` in `model/model_v3/core/base.py` | A limit of the data: W_min must sit above decile D3 (0.038 m per adult), which has no income or liquid-asset source | Yes: ratio 0.1 (W_min 0.03 m) raises `BaseError`; the lowest ratio that builds is about 0.13, so the sweep uses 0.15. Going lower needs a model change, listed and not made |

### The realised M2 of the 217c schedule against its cap [3]
Mean over paths, % of wealth a year: no extra gain 1.24 in decade 1 falling to 0.59; fin. and pension 1.1% 1.56 to 1.16; 2.1% 1.70 to 1.25; all classes 1.1% 1.67 to 1.00; all classes 2.1% 2.10 to 1.12. The cap is not reached except for the all classes 2.1% decade 1 cell.

### The relaxed-cap sweep [4]
Schedules at tau_0 0.04, 0.06, 0.08, 0.10 by ratio 0.15, 0.25, 0.5, 1.0 (tau_m 0.9, k_ln 1). Mean M2 at the short window runs from 1.02 (tau_0 0.04, ratio 1, no extra gain) to 3.17 (tau_0 0.10, ratio 0.15, all classes 2.1%). With the cap at 2, 15 of the 16 schedules fit at no extra gain, and 16 of 16 from a cap of 3; with growth on, the cap at 2 excludes 5 (financial and pension 1.1%, all classes 1.1%), 8 (financial and pension 2.1%) or 11 (all classes 2.1%) of 16 schedules. M2b runs from 13% to 36% of payer income; the median payer's net WDT is 0.18% to 1.49% of wealth. The realised growth falls as the schedule gets stronger: with no extra gain it is -0.03% to -0.40% a year.

Feasible schedules under each cap [4 and `feasibility.json`]: the map is on fixed gains and does not change from a cap of 2 up to 8: the same 26 of 40 points are feasible and the same named schedules are chosen (S_low (0.04, 1, 0.5, 0.5), S_central (0.06, 1, 1, 0.9), S_high (0.04, 0.25, 2, 0.9)).

**Are the bounds too low?** No evidence that the M2 cap is what holds the replacement back. On the map it does not bind at all. On the path runs it binds only for schedules with a low threshold and a high tau_0, and the schedules that do best on political success are not the ones at the cap: success rises with tau_0 and falls with ratio, but at x 5 and m 1.0 success stays at 0% to 70% at every schedule in the sweep, including those far below the cap [4]. What binds is political failure at a high pace of replacement (success at x 10 is 0.1% to 98%, falling with m), not the wealth-tax equivalent. For the income-tax equivalent there is no bound, and the realised M2b is, as reported, 104% of payer income by decade 10 in the all classes 2.1% case (the quantity is the table's; I did not check it further).

## Step 4: the inverse problem [5]

Lowest mean M2 at the short window among sweep points with at least 75% political success and at least half the paths within the target; x is on the grid 2, 3, 5, 10 only (an x between 5 and 10 was not run).

- **Six in 20 years:** met only at all classes 2.1%, at (tau_0 0.04, ratio 1, x 10, m 0.1): M2 1.62, M2b 19.6, success 92.9% (91.9 to 93.8), within target 100%, fund failure 0.0 (1,000 paths by three seeds). **None on the sweep at any other growth case**: at x 10 political success is 0.1% to 44% across those cases, and at x 5 the six take 25 years.
- **Nine in 50 years:** **none at any growth case.** It needs x 10 with m of at least 0.5, where success is 0.1% to 34%.
- **Nine in 75 years:** met only at all classes 2.1%, at (0.04, 1, x 5, m 0.5): M2 1.62, M2b 19.6, success 80.2% (78.7 to 81.6), within target 77%. None elsewhere.
- **Nine in 100 years:** the same point, 98% within target, success 80.2%. None elsewhere.

**Targets that need taxes the model cannot raise:** in every growth case except all classes 2.1% (none, financial and pension 1.1% and 2.1%, all classes 1.1%), none of the four targets can be met at 75% success by any schedule of the sweep. Only the all classes 2.1% case, which is the most generous reading of growth (252c and 255c), supports the three slower targets, and it does so at a mild schedule (M2 1.62, inside the cap). Relaxing the cap changes none of the five answers: the winners sit below 2.

## Step 5: caveats
- The model is not built for the replacement of the nine taxes: the receipts ask for 3 times today's income tax receipts, far above the model's calibration for a wealth tax. Results at x 5 and 10 with m of 0.5 or more rest on that extrapolation, and the fall in realised growth with stronger schedules (negative at no extra gain) is part of it.
- The 100-year horizon cuts the answer for the author's design (110 years analytic), the mean over reaching paths leaves out the paths that never finish, and `never` at 100% is the share censored, not a result about the tax.
- The sweep is 200 paths at one seed, x only at 2, 3, 5, 10, and ratios 0.15 to 1.0; only the two winners were rerun at 1,000 paths by three seeds. Differences of a few points between sweep rows are within its noise.
- The M2 on the feasibility map uses fixed gains (221c) and is far below the path-run M2; the two are not interchangeable.
- The stylised parts: the fill delay (5 to 6 years), the closure share at 75%, the "within target" rule (half the paths), and the choice of "lowest mean M2" as the meaning of the lowest schedule.

## Deviations
- Ratio 0.1 in the brief's sweep could not be built (the `BaseError` above); 0.15 replaces it. The first study run 47292378877 stopped at stage B for this reason and produced no results; the rerun is 47327547359.

## Files
`tables.md`, `analytic.csv`, `t_217c.csv`, `burden_217c.csv`, `sweep.csv`, `sweep_caps.csv`, `inverse.csv`, `feasibility.json`, `run.py`, `tables.py`. The per-path arrays (`nine_paths.npz`) stay in the artifact.
