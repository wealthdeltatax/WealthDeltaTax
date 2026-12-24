# 295c report: the 268c council over 100 and over 300 years

Brief 295c. Study runs: 47702315343 (final, commit 18babbd2 of `code/295-horizon`; read by 47704475317; `tables.md` sha256 d789055d), diagnostics 47695400590 and 47700723850. Council of 268c (G1 plus the stall hold, ascending order), constant levy 2.82% of GDP, 268c's own pace (x 23.7 in a, 49.4 in b: **not** re-solved for 300 years), scenario none and A1 to A4, the first 200 of the 10,000 paths of seed 20261118 (a path is one of 200, so shares move in steps of 0.5 points; no interval is given). Full tables: `tables.md`, `summary.json`. Nothing about the model's inputs changed.

## What was built

The lever `horizon_years` (100 to 300, default 100) and the council driver's `--horizon`. The core takes its years from the paths it is given; `runner.T = 100` is only the default. Two absolute tolerances stopped long runs and are now relative (guru ruling and author's allowance, 2026-12-06): `arm.py` `_check` (pension balance, 1e-12) and `core/household.py` line 88 (the account's closing gap, 1e-9). Both only widen a check that raises.

## Checks

- **Horizon 100 through the option equals 268c:** political failures 236 (a) and 193 (b), fund failures 2 and 0, on the first 1,000 paths, **0 differences**.
- **A longer run equals the 100-year run in its first 99 years:** decade values of L, L/L*, six and nine replaced, M1d and M1a at years 10 to 90, and the year each tax set finished (every path done by year 99), both situations: equal, difference 0. **Year 100 is not equal by construction**: a death falling in a run's last year is not taxed (the walk's `t < T`), and the household arm settles its liens in the last year. So the last year of any run is not comparable with the same year of a longer one.

## The finished-by shares (share of all 200 paths; the six / the nine; calendar year)

Scenario none:

| situation | horizon | by 100 | by 150 | by 200 | by 250 | by 300 | never within the horizon |
|---|---:|---:|---:|---:|---:|---:|---:|
| a | 100 | 100 / 53% | | | | | 0 / 47% |
| a | 300 | 100 / 53% | 100 / 70% | 100 / 72% | 100 / 76% | 100 / 80% | 0 / 20% |
| b | 100 | 100 / 96% | | | | | 0 / 4% |
| b | 300 | 100 / 96% | 100 / 100% | 100 / 100% | 100 / 100% | 100 / 100% | 0 / 0% |

The six are done by year 100 in every path of every case. The nine: in a, 27 points of the 47% that never finish in 100 years do finish by 300 (20% never); in b every path finishes by 150. Adverse scenarios, the nine by 300 years and never within 300 (a / b): A1 66% and 34% / 98% and 2%; A2 69% and 31% / 100% and 0%; A3 64% and 36% / 96% and 4%; A4 70% and 30% / 100% and 0%. A3, the 0.5% a year stall in years 20 to 59, gives 0% done by year 100 in a and 64% by 300. The full table (all scenarios, both horizons) is `tables.md` section 3.

## What the longer horizon does to failure

Political failure (the council's 75% line is a 100-year line) rises with the horizon, because more years can fail: a, none, 25.5% at 100 years and 48.5% at 300; b, none, 23.0% and 26.5%. Fund failure over 300 years is 11% in a (0% at 100) and 0% in b. In the adverse scenarios political failure at 300 years is 60 to 96% (`tables.md` section 4). So a pace chosen for 75% over 100 years does not give 75% over 300 in a.

## Cost and memory at 300 years

One process per unit, situation a, scenario none (`tables.md` section 6).

| paths | 100 years: seconds, peak MB | 300 years: seconds, peak MB |
|---:|---|---|
| 50 | | 4.4 s, 358 MB |
| 100 | | 7.9 s, 627 MB |
| 200 | 6.0 s, 339 MB | 18.3 s, 934 MB |
| 400 | | 29.5 s, 1,782 MB |
| 1,000 | 22.7 s, 1,472 MB | 64.3 s, 4,321 MB |

A straight-line fit gives **4.16 MB and 0.062 s a path at 300 years** (1.42 MB and 0.021 s at 100): three times the memory and time. A 10,000-path run in one chunk would need about 42 GB and 10 minutes at 300 years (14 GB at 100): too much for a hosted runner (about 16 GB), which is the 292c friction again. **Settings for 10,000 paths at 300 years:** chunks of 1,000 paths (4.3 GB each, about 65 s), ten chunks; `--workers 2` on a 16 GB runner (about 9 GB) finishes in about 6 minutes of compute, one worker in about 11. Three or more workers would not fit.

## What the model holds fixed after year 100 (these are not forecasts)

Read from the code and the register, not tested here. Outputs past year 100 are the model's arithmetic carried on, not a prediction:

- **Returns:** the same stationary AR(1) every year (mean, sd and persistence of the pack), with a constant real GDP growth (1.1% in a, 2.1% in b). A return premium of about 4.7% over growth, compounded for 300 years, is what lifts household wealth and the fund: the fund L reaches a median of 3.4 x 10^4 percent of GDP (338 times GDP) at year 300 in a and 3.9 x 10^5 percent in b (`tables.md` section 5). These levels are the arithmetic of a premium that never narrows, not a plausible fund.
- **The levy:** the constant 2.82% of GDP (the default `constant` of 284c/285c) every year.
- **Population and households:** the same lines (income, saving ratio, pension accrual) every generation; a death every 30 years passes wealth to the heir on the same lines; no demographic change, no change in the age structure, no migration.
- **The schedule and the retired taxes:** the 217c schedule with its rates and thresholds unchanged, and the retired taxes' receipts held as fixed shares of GDP (M1d reaches 31.5% of GDP and stays there).
- **The fund rule and the council:** the same waterfall fund and the same council rule and detector for 300 years; no change of rule once everything is replaced.
- **Last-year effects:** the year-300 values of M1a (1.8 x 10^3 % of GDP in a) are the last year's lien settlement, not a yearly receipt; read decade means, not the last year. M1a in a single year is also lumpy (deaths every 30 years).

So the finished-by shares (a date a tax is replaced) are the usable output; the levels of the fund and of receipts past year 100 are not.

## Limits

200 paths and one seed: shares move in half-points and no interval is given. The pace was not re-solved at 300 years. Scenario none and A1 to A4 only. The equality of the 100- and 300-year runs is shown on decade means and finishing years, not on every output.
