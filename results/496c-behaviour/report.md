# 496c: behavioural responses (run 13), stage 1

Run 51542551037 (commit d29de58e), 46 of 46 jobs, 276 cell-seeds (46 arms, 2 central scenarios, 3 seeds of 1,000 paths, 300 years), no unsettled path, every walk stepped, 10.9 runner-hours. Policy: Fast T2, band 40 to 80. Rows: `rows.csv`, `series.csv.gz`, `paths.csv.gz` (from the job logs); tables: `tables.md` (`tables.py`). Model results under named scenarios, not forecasts. The arms show what a response would be worth if it happened; none tests whether it does.

## Read-outs (W0-a / W0-b central)

- **The policy holds in every arm.** Paths short by more than 0.5% of GDP: control 0.17 / 0.07%, worst arm 0.97 / 0.80% (30% more base). Tier 2 is at most 0.07%, unfinished at most 0.13%. No arm brackets a size at which it stops holding.
- **More base or higher returns raise the short paths.** Retirement comes earlier (30% more base: median year 89 to 75 / 68 to 52; returns +0.75: 71 / 57), which is a likely cause, not tested.
- **Loss of base.** 30% off in all: receipts in years 31 to 100 at 0.76 / 0.81 of control, fund at year 100 at 0.86 / 0.91, retirement 8 / 7 years later. Rate-dependent loss of 18 more points: 0.89 / 0.87, 0.95 / 0.93 and 5 years.
- **Household saving moves receipts strongly.** -0.9 point: receipts 0.62 / 0.83; +0.9: 1.65 / 1.29. The fund moves far less (0.90 to 1.14 of control at year 100).
- **Fund-side arms.** Asset price z 0.2: fund at year 100 0.83 / 0.75, receipts unchanged. Returns +0.75: 1.44 / 1.38.
- **Extra growth** lowers receipts, fund and wealth as shares of GDP (+0.5 point: receipts 0.77 / 0.73).
- **Tax share** moves the retirement year: e 0.5 to 1.25 gives 73 to 102 / 58 to 75.
- **Migration** at 2% of the top band a point of rate, and **borrowing**, are small (receipts within 1%; fund within 0.92 to 1.08).
- **Combined.** All adverse: receipts 0.94 / 1.04 in years 31 to 100, fund 0.98 / 0.99, retired 95 / 70. All favourable: 1.07 / 0.97, 1.09 / 1.02, 79 / 63.

## Read with care

- `realised/legislated` is `cash_over_assessed`, above 1 in the control (death and heir settlements); read it against the control only.
- Erosion changes receipts only: households' wealth is as if they paid in full, and measures read from the legislated flows (effective rates, burden) do not move.
- The control's shortfall is near zero in both centrals, so these scenarios say little about the margin; stage 2's adverse ones do.

## Stage 2 (proposed, the author rules)

On `W0-a-r3.5-l3` and `X1-1929-y30-a`, the control and ten arms: `all-adverse`, `all-favourable`, `base-flat-30`, `base-flat+30`, `base-rate-18`, `saving-0.9`, `return+0.75`, `price-z0.2`, `growth+0.5`, `taxshare-e1.25`. 66 cell-seeds, about 3 runner-hours at stage 1's measured rate.
