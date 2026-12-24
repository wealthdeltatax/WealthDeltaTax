# 235c: why the effective rate on gains falls (rate trace)

Analysis only; nothing under `model/` changed. Driver `results/235c-rate-trace/trace.py`; tables are the CSVs beside it (`factors_by_decade`, `rate_distribution`, `rate_decomposition`, `growth_by_decade`, `lumpiness_decades`, `lumpiness_mod3`, `other_receipts`, `receipts_when_L_zero`) and `summary.json`. Run from the repo root: `NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/235c-rate-trace/trace.py` (about 1 min).

Setup: household arm, `median_mid`, seed 20261118, 200 paths, schedule k_ln 1, tau_0 0.04, tau_m 0.9, ratio 0.5 (`results/217c-screening/sweep.py` lines 16 and 39 to 46), n 3, E0, p 0.75, o 20 bp, at x 1%, 5%, 10%, each through `core_run(..., full=True)`. The fresh base point reproduces the saved `household_series.npz` (M1a decade means identical).

## Answer

**(b), with (a) as the mechanism. No fault (not c).** The weighted rate on gains falls because the schedule takes its argument as wealth over GDP per head, and the taxed lines' wealth grows more slowly than GDP per head, so the top lines slide down the schedule. That is intended by the schedule and the index (a). How fast they slide is set by calibration choices the author has not seen put together (b): in the household arm the real holding gain on net financial wealth and pension is 0.94% a year (a 5.2% real return less a 4.26% yield), property 1.65%, physical 0%, saving 1.0% of income. The consumption share c (I-D14c, 3.5%) is **not read by this arm**, and the market return mean (I-D1a, 4.74%) only centres the path deviations; neither drives the drift the brief assumed. The identity closes to 1e-16, the rate function is as specified, and no numerator or denominator is mis-stated, so there is nothing to call a fault. Points for the author are listed under "For the author".

Two things the brief's read gets differently:
- The three points x 1%, 5% and 10% give the **same** M1a, factors, rates and growth to every printed digit (checked). x is the replacement step; it acts on M1d, L and S, not on the wealth tax. Items 1 to 4 hold for all three; only item 5 differs.
- The 3.6% to 1.3% in the Goal is the cross-path **median** of the yearly series. The mean over paths is 3.9% to 2.4% (2.07 and 2.37 in decades 9 and 10).

## 1. The identity

M1a / 100 = F1 x F2 x F3 x F4 per path and year, with
- F1 = payer wealth over GDP (`wbase / gdp`; start-of-year wealth of the lines taxed this year),
- F2 = average rate on gains (`wgain / gain`; the gain-weighted marginal rate at the new wealth),
- F3 = gain over wealth (`gain / wbase`; the positive real change in net wealth before tax, per unit of wealth),
- F4 = net settlement (`wdt_bn / wgain`; losses, refunds, death assessments, routes and the lien net against the assessed tax). F4a is the in-life part (tax plus refunds), F4b the death part (`death_tax + heir + death_B + death_D`).

Worst gap between the product and M1a / 100: 1.1e-16 per path-year, 3.6e-17 per path-decade (limit 1e-6). `gain` and `wgain` are rebuilt from `fl['w0'] + fl['delta']` and match `run['wgain']` to 6e-16. In 4,006 of 20,000 path-years no line gains (returns negative), so F2 and F4 are undefined there; the identity is read on decade sums, which are all finite. The same table holds for x 1% and 10% (`factors_by_decade.csv`).

Pooled over paths (ratio of sums), x 5%:

| decade | years | M1a % GDP | F1 wealth/GDP | F2 rate on gains | F3 gain/wealth | F4 settlement | F1·F2·F3·F4 % | F4a in-life | F4b death |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1-10 | 3.934 | 5.02 | 17.8% | 2.80% | 1.56 | 3.934 | 0.66 | 0.91 |
| 2 | 11-20 | 3.172 | 4.88 | 15.3% | 2.71% | 1.57 | 3.172 | 0.53 | 1.04 |
| 3 | 21-30 | 3.869 | 4.85 | 13.6% | 3.21% | 1.82 | 3.869 | 0.56 | 1.26 |
| 4 | 31-40 | 2.346 | 4.92 | 12.6% | 3.24% | 1.17 | 2.346 | 0.51 | 0.66 |
| 5 | 41-50 | 2.394 | 5.09 | 12.0% | 3.44% | 1.13 | 2.394 | 0.53 | 0.60 |
| 6 | 51-60 | 2.661 | 5.28 | 11.8% | 3.42% | 1.25 | 2.661 | 0.47 | 0.77 |
| 7 | 61-70 | 2.028 | 5.42 | 12.8% | 3.69% | 0.80 | 2.028 | 0.45 | 0.34 |
| 8 | 71-80 | 1.626 | 5.47 | 11.7% | 3.48% | 0.73 | 1.626 | 0.36 | 0.37 |
| 9 | 81-90 | 2.063 | 5.61 | 11.4% | 3.78% | 0.85 | 2.063 | 0.41 | 0.43 |
| 10 | 91-100 | 2.430 | 5.63 | 10.9% | 3.79% | 1.05 | 2.430 | 0.42 | 0.59 |

The median over paths is in the CSV; a median of a product is not the product of medians, so the 1e-6 check is on the pooled and per-path forms.

Attribution of the fall in M1a from decade 1 to decade 10 (3.93 to 2.43, a factor 0.62): F1 x 1.12 (not a driver; payer wealth over GDP is flat to rising), F2 x 0.61, F3 x 1.35 (gains are a larger share of wealth later), F4 x 0.67. The rate on gains (F2) and the settlement ratio (F4) carry the fall. F4 falls because in-life payment is a falling share of the assessed tax (F4a 0.66 to 0.42: more is deferred) and death receipts per unit of assessed tax are lower and noisier (F4b 0.9 to 0.6, range 0.34 to 1.26).

## 2. The rate

Rate function (`model/model_v3/core/schedule.py` lines 11 and 34 to 47, form `logistic_ln`):
tau(W) = tau_m / (1 + ((tau_m - tau_0) / tau_0) exp(-k ln(W / W_min))), 0 below W_min. With k 1, tau_0 0.04, tau_m 0.9 this is tau = 0.9 x / (x + 21.5), x = W / (il W_min). It is a **marginal** rate on the year's real gain, read at the new wealth (`revenue.py` line 283: `rate1 = rate_fn(W1 / il)`). The argument is wealth over the threshold index `il`, which is GDP per head (`yy = cumprod(1 + gdp_g)`, `index='gdp_pc'`, `revenue.py` lines 228 and 246); W_min is 0.15 (base-year £m per adult, `base.build_base` at threshold ratio 0.5).

| W / (il x W_min) | W in base-year £m | marginal rate |
|---|---|---|
| 1 | 0.15 | 4.0% |
| 2 | 0.30 | 7.7% |
| 5 | 0.75 | 17.0% |
| 10 | 1.50 | 28.6% |
| 21.5 | 3.23 | 45.0% |
| 50 | 7.50 | 62.9% |
| 100 | 15.00 | 74.1% |
| 500 | 75.00 | 86.3% |

Distribution of W1/il over payer lines (headcount-weighted, pooled over paths, in base-year £m) and the rate each gets, x 5%:

| year | payers m | W/il q10 | q50 | q90 | q99 | rate q50 | rate q99 | head-mean rate | wealth-weighted rate | wealth share 1-2 W_min | 2-5 | 5-20 | 20-100 | >100 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 26.0 | 0.16 | 0.31 | 0.58 | 3.95 | 7.8% | 49.6% | 9.3% | 21.9% | 20.9% | 54.9% | 0.0% | 18.1% | 6.07% |
| 10 | 26.7 | 0.17 | 0.31 | 0.58 | 3.45 | 7.8% | 46.5% | 9.1% | 18.9% | 25.2% | 53.6% | 4.9% | 12.0% | 4.27% |
| 30 | 29.2 | 0.17 | 0.30 | 0.58 | 2.05 | 7.7% | 35.0% | 8.8% | 14.0% | 29.1% | 54.3% | 13.9% | 1.2% | 1.50% |
| 60 | 33.5 | 0.17 | 0.29 | 0.57 | 1.32 | 7.5% | 26.1% | 8.6% | 11.4% | 32.5% | 53.0% | 14.1% | 0.1% | 0.18% |
| 100 | 37.3 | 0.18 | 0.29 | 0.57 | 1.05 | 7.3% | 22.2% | 8.4% | 10.5% | 35.4% | 53.1% | 11.4% | 0.0% | 0.00% |

Why the wealth-weighted rate falls (`wtau / wbase`, 21.9% in year 1, 10.5% in year 100 pooled; 9.0% as a mean of per-path ratios; I could not reproduce 8%). Split into a **rate effect** (year-1 wealth weights, year-Y rates) and a **weight effect** (the change in weights):

| to year | E(1) | E(Y) | rate effect | weight effect | entrant wealth share | entrant mean rate | incumbent mean rate |
|---|---|---|---|---|---|---|---|
| 10 | 21.9% | 18.9% | -0.8 pp | -2.2 pp | 2.2% | 4.4% | 19.2% |
| 30 | 21.9% | 14.0% | -2.4 pp | -5.6 pp | 7.2% | 5.1% | 14.6% |
| 60 | 21.9% | 11.4% | -4.4 pp | -6.2 pp | 15.0% | 6.2% | 12.3% |
| 100 | 21.9% | 10.5% | -7.4 pp | -4.0 pp | 23.1% | 6.8% | 11.6% |

- Lines move down the schedule relative to the index: the 99th percentile of W/il goes from 3.95 to 1.05 (rate 49.6% to 22.2%), and the wealth held by lines above 20 W_min (£3m) goes from 24% of payer wealth to 0.01%. Their wealth grows more slowly than GDP per head (holding gains 0.94% to 1.65% against 1.57%, and the tax takes the marginal rate of the gain). This is the larger part (-7.4 of -11.4 pp).
- The bulk of payers do not move: median W/il 0.31 to 0.29, rate 7.8% to 7.3%, headcount-mean rate 9.3% to 8.4%. The fall is the top quarter of payer wealth.
- Composition (-4.0 pp): payers rise from 26.0m to 37.3m as lines cross W_min; by year 100 these entrants hold 23% of payer wealth at a mean rate of 6.8%, incumbents 11.6%.
- The distribution is 14 representative lines times 10 death phases, so it is thin and discrete: at year 1 no payer line has W/il between 5 and 20 W_min.

## 3. The growth law

Where each number comes from (household arm, `model/model_v3/runner/arm.py` lines 294 to 330; values in `data/input-register/inputs.json` and `results/cell-baseline/inputs_used.json`):
- Property holding gain 1.6455% a year: I-D1o, central.
- Net financial and pension holding gain 0.93885%: regime `mid` real return 5.2% (I-D1h and I-D1i, central 5.2) less the regime yield 4.26115% (`inputs_used.json`, `yreg.mid`). The yield is not reinvested into wealth except through saving.
- Physical 0%: I-D1j. Pension accrual 4.83% of B.6g income a year: I-D1k. Saving ratio 1.0063% of income (`inputs_used.json`, `sav.median`). Income and GDP growth 1.5704% a year.
- **c = I-D14c = 3.5%** is built into `Arm.c` (`arm.py` line 317) but the household arm never reads it: `run_lines` reads `c` only when `hook is None` (`revenue.py` lines 173 and 281), and the household hook is built with `c=None` (`arm.py` line 330, `self.household = c is None`). The I-D14c register row says it is read by `grow_and_consume`, M1a and M2; that is true of the legacy arm only.
- **Return mean I-D1a = 4.74%** (sd I-D1b 8.22, phi I-D1b2 0.3): enters only as `mu`; net financial and pension add the path's deviation `g - mu` (`arm.py` lines 327 and hook `_gn`). The realised mean path return is 4.66%. The drift does not move with I-D1a.

Year-1 arithmetic, before the wealth tax:

| class | share of wealth | real holding gain a year | contribution (pp of wealth) |
|---|---|---|---|
| property | 43.8% | 1.646% | 0.721 |
| net_financial | 16.2% | 0.939% | 0.152 |
| physical | 10.8% | 0.000% | 0.000 |
| pension | 29.2% | 0.939% | 0.274 |
| saving flow (1.0063% of income) |  |  | 0.165 |
| pension accrual (4.83% of income) |  |  | 0.792 |
| total before wealth tax |  |  | 2.104 |

Aggregate rate 2.104% against GDP growth 1.570%: untaxed, wealth over GDP would rise about 0.53 points a year. The wealth tax takes 0.69% of wealth a year in decade 1 (0.26% to 0.57% later, M1a over all-line wealth), leaving about 1.41%, close to GDP growth. Realised all-line wealth growth in decade 1 is 1.573%; I did not close the 0.16 pp difference (see "Not traced"). Payer wealth over GDP is flat (pooled mean 5.0 to 5.6, median 4.7), all-line wealth over GDP 5.67 to 6.28 as a mean over paths and 5.65 to 5.47 as a median:

| decade | payer wealth growth | all-line wealth growth | GDP growth | all-line wealth/GDP mean | median | payer wealth/GDP mean | median | wealth tax drag (M1a / wealth) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.39% | 1.57% | 1.57% | 5.67 | 5.65 | 5.02 | 5.05 | 0.69% |
| 2 | 1.13% | 1.29% | 1.57% | 5.59 | 5.46 | 4.88 | 4.69 | 0.57% |
| 3 | 1.80% | 1.82% | 1.57% | 5.60 | 5.41 | 4.85 | 4.71 | 0.69% |
| 4 | 1.75% | 1.77% | 1.57% | 5.70 | 5.39 | 4.92 | 4.67 | 0.41% |
| 5 | 2.00% | 1.90% | 1.57% | 5.87 | 5.45 | 5.08 | 4.63 | 0.41% |
| 6 | 1.61% | 1.59% | 1.57% | 6.05 | 5.50 | 5.28 | 4.66 | 0.44% |
| 7 | 2.00% | 1.89% | 1.57% | 6.15 | 5.34 | 5.42 | 4.52 | 0.33% |
| 8 | 1.21% | 1.23% | 1.57% | 6.19 | 5.47 | 5.47 | 4.72 | 0.26% |
| 9 | 2.02% | 1.96% | 1.57% | 6.28 | 5.53 | 5.60 | 4.75 | 0.33% |
| 10 | 1.65% | 1.59% | 1.57% | 6.28 | 5.47 | 5.62 | 4.67 | 0.39% |

What would make wealth over GDP rise (arithmetic only, not a choice; decade-1 tax drag and the flows unchanged). The UK path the author has in mind is not in the repo and one web search found no extractable ratio, so the table is a function of the growth wanted:

| wealth/GDP growth wanted a year | extra real gain, all classes (pp) | extra gain if on net financial and pension only (pp) | legacy-arm c that gives it |
|---|---|---|---|
| 0.0% | 0.16 | 0.35 | 2.96% |
| 0.5% | 0.66 | 1.45 | 2.48% |
| 1.0% | 1.16 | 2.56 | 2.00% |
| 2.0% | 2.16 | 4.76 | 1.05% |

"Extra gain" is added to every class (column 2) or only to net financial and pension, 45% of wealth (column 3). The last column applies only to the legacy arm, where wealth grows at (1 + r)(1 - c) at the mean path return 4.66%; the household arm does not read c.

## 4. The lumpiness

The cause is the death clock. `run_lines` runs V = 10 death phases (the arm label says `death_phases: 10`; 140 lines = 14 x 10) with generation length G = 30. Phase i dies first at year ceil((i + 1) G / V) = 3, 6, 9, ..., 30 and then every 30 years (`revenue.py` lines 241 and 256). Every death therefore falls in a year divisible by 3, and a whole phase dies together. Years divisible by 3 carry the death assessments; the others do not.

| year mod 3 | M1a all years | years 1-30 | years 71-100 | heir share | death_D share | death total share |
|---|---|---|---|---|---|---|
| 1 | 1.29 | 1.32 | 1.66 | 0% | 26% | 26% |
| 2 | 1.12 | 1.30 | 0.94 | 0% | 0% | 0% |
| 0 | 5.57 | 8.37 | 3.46 | 53% | 24% | 78% |

In years divisible by 3, heir assessments are 53% and Route D 24% of M1a. Route D also shows in the years after (26% of M1a at year mod 3 = 1; not traced). Decades 3, 6 and 9 (years 21 to 30, 51 to 60, 81 to 90) contain four spike years, the others three, which is why the raw decade means zig-zag (3.87, 2.66, 2.06 against 3.41, 2.38, 1.89 smoothed).

A three-year mean is the fair read: ten phases are a discretisation of a continuous death process, so the average is right and the timing is not. Decade means of M1a, x 5% (centred three-year mean; the end years keep their own value):

| decade | M1a raw mean | 3-yr smoothed mean | raw median of paths | 3-yr smoothed median of paths |
|---|---|---|---|---|
| 1 | 3.93 | 3.93 | 3.58 | 3.62 |
| 2 | 3.19 | 3.43 | 2.82 | 3.06 |
| 3 | 3.87 | 3.41 | 3.36 | 2.90 |
| 4 | 2.33 | 2.56 | 1.79 | 1.96 |
| 5 | 2.40 | 2.54 | 1.76 | 1.90 |
| 6 | 2.66 | 2.38 | 1.94 | 1.67 |
| 7 | 2.02 | 2.15 | 1.11 | 1.22 |
| 8 | 1.63 | 1.75 | 0.98 | 1.06 |
| 9 | 2.07 | 1.89 | 1.32 | 1.21 |
| 10 | 2.37 | 2.62 | 1.32 | 1.52 |

## 5. The other two receipts

**M1b** is the constant 2.82% of GDP: register row I-D7a, "Corporate levy yield, v2 (M1b)" (range 2.77 to 2.88, a judgement; v2's per-window derivation is not ported, brief 071g). `revenue.py` line 452 sets `M1b = full((T, P), levy)`, and nothing else touches it.

**M1c** is fund income minus retention (`metrics.md` M1c; `revenue.py` line 452: `100 (S_prev rr - (S - S_prev)) / gdp`; the driver asserts the split reproduces it). It is negative while the fund fills and positive later. Mean over paths, x 5%:

| decade | M1a | M1b | M1c | fund income | fund retention | S % GDP mean | L % GDP mean | L % GDP median | share of path-years with L = 0 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.93 | 2.82 | -6.14 | 1.67 | 7.81 | 40 | 22 | 17 | 23% |
| 2 | 3.19 | 2.82 | -1.70 | 4.34 | 6.04 | 101 | 83 | 73 | 0% |
| 3 | 3.87 | 2.82 | 1.32 | 7.26 | 5.94 | 141 | 122 | 105 | 0% |
| 4 | 2.33 | 2.82 | 3.89 | 8.15 | 4.27 | 164 | 148 | 106 | 11% |
| 5 | 2.40 | 2.82 | 3.99 | 9.97 | 5.99 | 190 | 174 | 82 | 28% |
| 6 | 2.66 | 2.82 | 3.74 | 10.47 | 6.72 | 224 | 208 | 35 | 40% |
| 7 | 2.02 | 2.82 | 3.92 | 15.98 | 12.07 | 283 | 268 | 0 | 53% |
| 8 | 1.63 | 2.82 | 4.36 | 12.16 | 7.80 | 327 | 313 | 0 | 59% |
| 9 | 2.07 | 2.82 | 3.97 | 20.03 | 16.06 | 405 | 391 | 0 | 63% |
| 10 | 2.37 | 2.82 | 3.54 | 20.86 | 17.32 | 488 | 474 | 0 | 69% |

Once L has emptied (path-years with L = 0), fund income is small and M1c is about zero; M1b is 61% to 67% of receipts (x 10% and x 5%):

| x | path-years with L = 0 (of 20000) | M1a | fund income | retention | M1c | S % GDP | fund income share of M1a+M1b+M1c |
|---|---|---|---|---|---|---|---|
| 1 | 459 | 2.59 | 0.11 | 5.46 | -5.35 | 8.5 | 178.4% |
| 5 | 6918 | 1.39 | 0.45 | 0.44 | 0.00 | 11.9 | 10.6% |
| 10 | 11446 | 1.57 | 0.48 | 0.28 | 0.20 | 12.8 | 10.5% |

x 1% has too few such path-years (459) to read. The mean over paths of the fund is dominated by the paths where L never empties: by decade 10 the median L is 0 but the mean is 474% of GDP, and mean fund income is 20.9% of GDP. A mean-over-paths M1c of 3.5% to 4% is not what a typical path receives.

## For the author

- The wealth tax's own take (0.3% to 0.7% of wealth a year) is what holds wealth over GDP flat; untaxed it would rise about 0.5 points a year. The fall in M1a is that tax shrinking itself against a growing GDP per head threshold index.
- The holding gain on financial wealth and pension is 0.94% because the 4.26% yield is consumed. Whether that is the intended calibration, and whether the wealth tax base should include the yield, is a design question. The saving ratio (1.0%, range -2.6% to 13.5%) and pension accrual are the other levers.
- Two numbers a reader would assume matter do not: I-D14c (c) and I-D1a (return mean) do not set the drift in the household arm. The I-D14c row text is out of step with that. A guru or writing item, not a code change.
- Mean-over-paths receipts are shaped by a minority of paths with very large funds (decade 10: L median 0, mean 474% of GDP).

## Not traced

- The 0.16 pp gap between the decomposed net growth in decade 1 (1.41%) and realised all-line growth (1.573%). Candidates are deferred tax not yet drawn from wealth, and the mean of path growth against growth of the mean; not separated.
- The Goal's "tax over wealth 0.33% to 0.12 to 0.15%" and "22% to 8%". I get tax over wealth (M1a over all-line wealth) 0.69% to 0.39% and the weighted rate 21.9% to 10.5% (9.0% as a mean of ratios). The Goal's figures may be medians or a different denominator.
- The UK wealth over GDP path (no source in the repo).
- Why Route D flows also appear in years after the death years.
- Sampling error: one seed, 200 paths; the decade growth rates move between 1.2% and 2.0% from draw noise alone.
- Whether the line discretisation (14 lines) exaggerates the composition effect.
