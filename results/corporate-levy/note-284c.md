# 284c stage 0: how v2 got 2.77 to 2.88% of GDP (calibration read)

Status: structure read from v2 code (below); the numbers are computed by `calib_284c.py` in run 47632726190 (commit bfe3b0d), started, not read. The numbers and the magnitude check are added at the next stage.

## What v2 did (read from `model_v2/RATES/rates_core.py` and `WDT_Params.toml` at the commit before 11e22e0, which removed v2)
- Levy as a share of GDP, per window year: `(tau * f_inc + tau0 * f_attr) * mc_gdp * max(0, nominal equity price return) / (1 + nominal GDP growth)`; `levy_path`, `_levy_base`. Base: JST `eq_capgain`, nominal; positive years only; no levy and no refund in loss years.
- Two tiers, not one rate: tau = 70% on the unattributed share `f_inc` = 10% of market cap (not observed, a placeholder swept 2 to 20%); `tau0` on `f_attr` = 48.8% (attributed, non-native owners). f_inc + f_attr = 58.8% is the overseas share (ONS 2024). Attributed native holders were credited against their own WDT: no net levy, "already in the engine". So v2's net levy base was the overseas 58.8%, the aggregate form of `(1 - s_in)` in `model-specs/corporate-levy.md` with s_in = 41.2%.
- mc_gdp = 0.876 (£2.54tn over UK GDP 2024 about £2.90tn).
- **tau0 was solved, not chosen**: `calibrate_levy` sets the entry rate so that the median window-mean levy over every country and window (T = 100, nominal base) equals the target, corporation tax at 3.08% of GDP (OECD, 5-year mean 2020 to 24; 3.47% the sensitivity). Closed form: need = target / (mc_gdp * median base); `tau0 = (need - tau f_inc) / f_attr`. The 2.77 to 2.88 in I-D7a is then the UK-window levy that follows from that all-country calibration, not a rate.

## Consequence for 284c
The v2 yield is a **calibration to corporation tax with a very high solved rate on overseas gains**, not the 4% tau_0 that v3's schedule holds. A credited levy at tau 4% will not reproduce 2.82%, and is not meant to: the brief's Goal says to expect about a tenth. No tau is tuned to hit 2.82. The run gives the solved v2 tau0 and the tau that would give 2.82 on 283r's market cap, so the author sees the gap as a rate, not a model error.

The brief's stop rule: v2's levy **can** be reconstructed (formula, inputs and the calibration are all in the code); the figure waits for the run.
