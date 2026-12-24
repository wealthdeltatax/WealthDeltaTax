# 284c stage 0: how v2 got 2.77 to 2.88% of GDP (calibration read)

Status: complete. Numbers from `calib_284c.py`, run 47632726190 (brief 284c, commit bfe3b0d), read by run 47634414731. v2's levy is reconstructed.

## What v2 did (read from `model_v2/RATES/rates_core.py` and `WDT_Params.toml` at the commit before 11e22e0, which removed v2)
- Levy as a share of GDP, per window year: `(tau * f_inc + tau0 * f_attr) * mc_gdp * max(0, nominal equity price return) / (1 + nominal GDP growth)`; `levy_path`, `_levy_base`. Base: JST `eq_capgain`, nominal; positive years only; no levy and no refund in loss years.
- Two tiers, not one rate: tau = 70% on the unattributed share `f_inc` = 10% of market cap (not observed, a placeholder swept 2 to 20%); `tau0` on `f_attr` = 48.8% (attributed, non-native owners). f_inc + f_attr = 58.8% is the overseas share (ONS 2024). Attributed native holders were credited against their own WDT: no net levy, "already in the engine". So v2's net levy base was the overseas 58.8%, the aggregate form of `(1 - s_in)` in `model-specs/corporate-levy.md` with s_in = 41.2%.
- mc_gdp = 0.876 (£2.54tn over UK GDP 2024 about £2.90tn).
- **tau0 was solved, not chosen**: `calibrate_levy` sets the entry rate so that the median window-mean levy over every country and window (T = 100, nominal base) equals the target, corporation tax at 3.08% of GDP (OECD, 5-year mean 2020 to 24; 3.47% the sensitivity). Closed form: need = target / (mc_gdp * median base); `tau0 = (need - tau f_inc) / f_attr`. The 2.77 to 2.88 in I-D7a is then the UK-window levy that follows from that all-country calibration, not a rate.

## Consequence for 284c
The v2 yield is a **calibration to corporation tax with a very high solved rate on overseas gains**, not the 4% tau_0 that v3's schedule holds. A credited levy at tau 4% will not reproduce 2.82%, and is not meant to: the brief's Goal says to expect about a tenth. No tau is tuned to hit 2.82. The run gives the solved v2 tau0 and the tau that would give 2.82 on 283r's market cap, so the author sees the gap as a rate, not a model error.

The brief's stop rule: v2's levy **can** be reconstructed (formula, inputs and the calibration are all in the code); the figure waits for the run.

## Numbers (run 47632726190, brief 284c, commit bfe3b0d; v2 code at 16b26e4, the commit before removal)
Median window-mean levy base over 1,728 windows (every country, T = 100): nominal 0.1019, real 0.0869. UK (117 windows): nominal median 0.0963, real 0.0781.

| target | base | rate needed `tau f_inc + tau0 f_attr` | tau0 solved | UK-window levy, % GDP: mean (p10 / median / p90) |
|---|---|---:|---:|---|
| 3.08 | nominal | 0.345 | 0.563 | 2.87 (2.47 / 2.91 / 3.16) |
| 3.08 | real | 0.404 | 0.685 | 2.79 (2.48 / 2.77 / 3.07) |
| 3.47 | nominal | 0.389 | 0.653 | 3.23 (2.78 / 3.28 / 3.56) |
| 3.47 | real | 0.456 | 0.790 | 3.14 (2.79 / 3.12 / 3.46) |

**Reproduced.** The target 3.08 gives UK-window means of 2.87 (nominal) and 2.79 (real): they sit on I-D7a's 2.88 (baseline decomposition) and 2.77 to 2.76 (closure check). The 2.82 central is their midpoint, as the register says. So v2's levy is a calibration to corporation tax: **tau0 = 56% to 69%** on top of tau = 70% on the unattributed tier, an effective 34% to 40% of the whole market-cap gain, charged on the overseas 58.8% (about 59% to 69% gross on that part). It is not a rate v3's schedule can reproduce.

## Magnitude check, set beside it
UK 1950 to 2020 equity price return (JST `eq_capgain`, 71 years): real mean 4.26%, up in 59% of years, mean of `max(g, 0)` over all years 10.14% (17.1% on the up years alone). The guru's 10.1% is the mean of `max(g, 0)`: the earlier doubt that it was the mean of positive years only is withdrawn, the 0.34% stands.

| | tau 4% | tau 15% |
|---|---:|---:|
| gross, % GDP, MC/GDP 0.841, real | 0.34 | 1.28 |
| MC/GDP 0.636 (2008 low) | 0.26 | 0.97 |
| MC/GDP 1.753 (1999 high) | 0.71 | 2.67 |
| nominal base, MC/GDP 0.841 | 0.46 | 1.72 |

Net of s_in = 30%: 0.24 (real, 4%). The single tau that gives 2.82 gross on MC/GDP 0.841 is 33% (real) or 25% (nominal); on v2's own UK median base, 43% (real) or 35% (nominal). v3's central tau_0 = 4% is about a tenth of that. The expected credited net levy, 0.24 to 0.32 (real to nominal, s_in 30%), is about a tenth of 2.82, as the brief expects. S4's size figure must fall within a factor of two of 0.34 gross (0.17 to 0.68) or the stage stops.

## What 284c must say to the author
The 2.82% in the model today is v2's calibration to corporation tax (3.08% of GDP), reached with tau0 near 56% to 69%. A credited levy at the schedule's tau_0 of 4% raises about a tenth of it; the rest of the corporation tax swap (3.37%) is a hole to be read, not a model fault. The rate is the author's lever (285c sweeps it); no tau is tuned to 2.82 here.
