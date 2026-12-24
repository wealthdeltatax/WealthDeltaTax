# 390c: why the run starts at household wealth 5.65 x GDP, not the register's 6.14

**Finding.** Nothing is wrong. The 0.49 x GDP gap is four named steps, and the largest is a modelling choice, not a data difference. `reconcile.py` (plain arithmetic on the committed pack, register and lever files; no model code, no run) rebuilds the opening wealth the way `core/base.py` and `runner/runner.py` do. The steps sum to the gap within 0.003 x GDP.

| step | what | wealth bn | x GDP | change |
|---|---|---:|---:|---:|
| R | the register I-D4a (rounded) | 13,578.5 | 6.1400 | |
| A | the pack total, the ten deciles summed, over the pack GDP 2,211.48bn | 13,568.0 | 6.1353 | -0.0047 |
| D | plus the missing wealth at the top, I-D4e 5% of the survey total (`core/base.py` `tail`; the base's `wealth_to_gdp`) | 14,246.4 | 6.4420 | +0.3068 |
| E | times one minus the launch loss I-D5a, 12%, on the payer lines (`runner/runner.py` `shaped`) | 12,696.7 | 5.7413 | -0.7007 |
| F | over the year-1 GDP, gdp0 x 1.0157 (`gdp_index` is cumprod(1 + g)) | 12,696.7 | 5.6525 | -0.0887 |
| G | the run, year 1, median over paths (fund-targets section 3; fund-size) | | 5.6500 | -0.0025 |

The parts sum to both totals: R to F is -0.4875 against the observed -0.49 (left over +0.0025, the rounding of 5.65 and of the 1.57% growth). The split into payers and others matches too: the payer lines give 5.059 over the year-1 GDP (the stored 5.06) and the others 0.593 (5.65 less 5.06 is 0.59). Payers are D6 and above: a line whose wealth per adult is at or above W_min, 150,000 pounds (ratio 0.5, half the pack's 300,000 median house price). The data are in `reconcile.csv` and `lines.csv`.

## Each difference: right, wrong or a label

- **R to A, -0.005: a label.** The register rounds 6.1353 to 6.14.
- **D, +0.307: a definition choice, right for the WDT base.** The survey total is grown by the 5% of wealth the survey misses at the top (I-D4e; the held-file audit 103r keeps it as a range, 0 to 5.6%, no single value). The register's I-D4a is the survey total, not this base. The label to carry is "survey total", not "household wealth".
- **E, -0.701: a modelling choice, and the label that needs care.** The run applies the whole behavioural loss (I-D5a, "after 4 to 8 years" at a 1% wealth tax) at launch to the payer lines' opening stock, before year 1. The 5.65 is therefore the wealth of the base after that loss, not household wealth. Whether wealth lost to avoidance should still count in a "L against household wealth" read is for the author; the fund-size study divides by the post-loss figure. It is not a bug: `runner.py` says so in its header.
- **F, -0.089: a label.** `fund-size` divides by the year-1 GDP, which carries one year of growth; `core/revenue.py` `follow` divides year-1 wealth by the base-year GDP. Both are consistent with their own code; they differ by 1.57% in the ratio.
- **I-D4a itself.** Its level never enters the run: `shaped` multiplies every line by the draw over its central (1.0 at the grounded point). The register's 6.14 only scales the base in the tornado draws. So no size-against-GDP read is wrong because of it; the reads need the label above.

## What stays open

- **The GDP behind the register.** The register's own basis is the wave midpoint GDP: 13,568 over 2,284bn is 5.94 (102r, 103r), 3.2% below the pack GDP the 6.14 uses. Not reconciled in the held files; unchanged here, and not part of the chain.
- **The ONS correction.** ONS posted a correction on 3 December 2026 affecting Round 8 pension classification and aggregate totals (OA-20261212-08); the held workbook is a pre-correction vintage. I reconciled on the held workbook, as the guru asked. What the correction does is for 402r to read; the chain shows where it enters: a changed total moves A, D, E and F together, about 0.057 x GDP for each 1% of the total; a changed pension share moves only the arm's class mix, not the total.
- **Not checked by a run.** The 5.65 is the stored fund-targets and fund-size figure. I did not re-measure it; a probe (W[0], gdp[0], the lines' wealth before and after the loss) would confirm the chain in seconds on Actions. It is not needed unless the author doubts the chain.

## Proposed, not made
1. Say "the base after the launch loss" wherever the run's 5.65 is called household wealth (`results/383c-fund-size/report.md`, `results/340c-fund-targets/report.md`, any page that divides L by it).
2. The author decides whether the launch loss belongs in the denominator of "L against household wealth".

Run `python -I results/390c-wealth-reconcile/reconcile.py` from the repo root to reproduce both csv files.
