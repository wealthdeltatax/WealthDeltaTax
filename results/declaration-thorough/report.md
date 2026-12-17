# 428c: does the Wealth Delta Tax need valuation enforcement? Final report

Runs: S2 (`measure.md`, local, commit 81082898, one seed, pension-gain lien off); S3 (`population.md`, run 50033796981, commit f698162d, lien off); S4 (run 50049749778, commit 0d911d3c, lien on and off). Headline household arm, unreactive council, 999 paths a cell in S3 and S4. Discount rates and external figures are cited in `measure.md`. A declaration ratio α is declared value over true value.

## Verdicts

| Claim | Verdict | Numbers |
|---|---|---|
| Extreme misdeclaration is self-defeating | **Holds for understating** | Rich List final wealth over honest, lien on: 0.43 at α 0.1, 0.68 at 0.5 |
| (i) Revenue is close to honest at any declaration | **Holds over the full horizon; wider early** | 300 years, safe rate, every variant: 0.950 to 1.012. First 30 years: 0.94 to 1.11. Everything self-declared (S3): 0.68 to 1.38 in the first 30 years |
| (ii) The taxpayer's loss grows with the misdeclaration | **Holds for understating, in every variant** | Rich List at 0.1 / 0.5 / 0.9, base: 0.43 / 0.68 / 0.94. Weaker schedule: 0.87 / 0.93 / 0.99. Deciles lose at most 1.6% |
| (iii) No taxpayer gains by understating, on average | **Holds for taxpayers as a whole** | Decile and Rich List averages are below honest in every S4 cell. Single household types gain at most 0.44% (S4), 0.86% all self-declared (S3) |
| (iii) Where overstating is not penalised, the state is better off | **Not supported as worded** | 300 years at the safe rate: better in 102 of 108 cells, by at most 1.2%. First 30 years: worse in 104 of 108, by up to 6%. Without verification, situation b: 5% worse over 300 years |
| (iv) A mild error costs little either way | **Holds for the state and the deciles, not for the richest** | At α 0.9 and 1.1: state within 0.3% (300 years) and 1.5% (30 years); deciles within 0.23%; Rich List loses 1.3 to 6.7% at 0.9 and gains 1.4 to 6.8% at 1.1 |
| (v) No enforcement is needed | **A logical conclusion for understating only** | It follows from the incentive. Nothing here simulates a response. Overstating pays the taxpayer and is not deterred (the author accepts this, 2026-12-16) |

## Lien on (the current model)

Against honest declaration, every adult at one α (0.1 to 2), x 10 and 40:

| base variant | situation a | situation b |
|---|---|---|
| PV of receipts, 300 years | 0.999 to 1.002 | 0.985 to 1.010 |
| PV of receipts, first 30 years | 0.96 to 1.10 | 0.95 to 1.07 |
| Breach share, change | -0.9 to +0.7 points | -0.8 to +1.0 points |
| Nine never retired, change | -0.5 to +0.6 points | -0.1 to +0.4 points |
| Unpaid refunds | none | none |

Honest declaration itself, lien on against lien off, at x = 40:

| | a, on | a, off | b, on | b, off |
|---|---|---|---|---|
| Breach share of paths | 92.5% | 93.5% | 84.0% | 85.8% |
| Nine never retired by year 300 | 56.9% | 72.6% | 3.1% | 12.3% |
| Paths that borrow | 13.9% | 19.6% | 0.2% | 0.8% |

- **The lien changes the levels, not the answer on declaration.** It helps a fast council retire the nine; at x = 10 it changes little. Ratios of receipts and wealth to honest move by 0.001 or less.
- **S3 stands.** The lien-off base reproduces S3 exactly, and the lien does not move the ratios to honest, so the full population was not rerun with it.

## The variants

Over every α and both paces, breach moves by -3.0 to +2.7 points and the share never retired by -2.4 to +3.1 (lien on). No cell leaves a refund unpaid.
- **Weaker schedule:** misdeclaration matters much less to the richest; breach is higher for everyone.
- **Fewer self-declared assets (8%):** effects shrink. More (25%) sits close to the base.
- **No verification:** the widest revenue effect (0.95 to 1.01 over 300 years).
- **Verification at death, threshold index:** little change to the declaration results.

## Against the current system

S2 (lien off, honest declaration): the paying deciles end with 0.96 of their final wealth under the current system, the Rich List with 0.32 (a) and 0.28 (b). The S4 columns for this comparison were wrong in run 50049749778 (inheritance tax partly retired in the current-system run) and are being rerun.

## What this cannot show

- α is one strategy for life. Nobody responds, is detected or is penalised, and the council does not react to declarations.
- Not run: consumption (the 3.5% figure is superseded); S4 at x 20 and 70; schedule variants with re-solved levy rows.
- The 300-year present value at 2.40% is weighted to far years.

## Open for the author

Whether declaration becomes a stress arm of run 10.
