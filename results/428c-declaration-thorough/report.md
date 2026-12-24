# 428c: does the Wealth Delta Tax need valuation enforcement? Final report

Runs: S2 (`measure.md`, local, commit 81082898, one seed, pension-gain lien off); S3 (`population.md`, run 50033796981, commit f698162d, lien off); S4 (runs 50049749778, commit 0d911d3c, and 50056935011, commit e4f2458f; lien on and off; the second corrects the current-system columns only). Branch `code/428c-declaration-thorough`. Headline household arm, unreactive council, 999 paths a cell in S3 and S4. Discount rates and external figures are cited in `measure.md`. A declaration ratio α is declared value over true value.

## Verdicts

| Claim | Verdict | Numbers |
|---|---|---|
| Extreme misdeclaration is self-defeating | **Holds for understating** | Rich List final wealth over honest, lien on: 0.43 at α 0.1, 0.68 at 0.5 |
| (i) Revenue is close to honest at any declaration | **Holds over the full horizon; wider early** | 300 years, safe rate, every variant: 0.950 to 1.012. First 30 years: 0.94 to 1.11. Everything self-declared (S3): 0.68 to 1.38 in the first 30 years |
| (ii) The taxpayer's loss grows with the misdeclaration | **Holds for understating, in every variant** | Rich List at 0.1 / 0.5 / 0.9, base: 0.43 / 0.68 / 0.94. Weaker schedule: 0.87 / 0.93 / 0.99. Deciles lose at most 1.6% |
| (iii) No taxpayer gains by understating, on average | **Holds for taxpayers as a whole** | Decile and Rich List averages are below honest in every S4 cell. Single household types gain at most 0.44% (S4), 0.86% all self-declared (S3) |
| (iii) Overstating, where it is not penalised | **Reworded (author, 2026-12-17): it comes mainly from the grandfathered opening value, where it defers receipts; the state ends slightly ahead only over the long run at the safe rate** | S4, 300 years: ahead in 102 of 108 cells, by at most 1.2%. First 30 years: behind in 104 of 108, by up to 6%. Without verification, situation b: 5% worse over 300 years. See below |
| (iv) A mild error costs little either way | **Holds for the state and the deciles, not for the richest** | At α 0.9 and 1.1: state within 0.3% (300 years) and 1.5% (30 years); deciles within 0.23%; Rich List loses 1.3 to 6.7% at 0.9 and gains 1.4 to 6.8% at 1.1 |
| (v) No enforcement is needed | **A logical conclusion for understating only** | It follows from the incentive. Nothing here simulates a response. Overstating pays the taxpayer and is not deterred (the author accepts this, 2026-12-16) |

## Overstating comes mainly through the opening value

S3 population arms with any share of adults overstating (α above 1), UK mix, 999 paths a cell, three seeds, lien off. Each range is over 64 cells.

| against all-honest | overstated from the grandfathered opening value | honest opening value, overstated afterwards |
|---|---|---|
| Rich List final wealth | +12 to +41% | -1.5 to +1.7% |
| Paying deciles' final wealth | +0.1 to +0.5% | -0.5 to -0.1% |
| PV of receipts, first 30 years | -5.1 to -0.2% | +0.1 to +3.5% |
| PV of receipts, 300 years | 0 to +1.0% | -0.6 to +0.1% |

- **The taxpayer's gain and the state's early shortfall both come from the opening value.** An overstated opening value is an untaxed basis; the true price at death then shows a loss, which is refunded. With an honest opening value the Rich List's gain all but goes and the state collects more in the first 30 years.
- With everything self-declared a gain of about 10% remains for the Rich List at α 1.5 to 2 (S2, one seed); its source is not isolated.

**A political hypothesis, not a model result (author, 2026-12-17):** the initial grandfathering entries would be public and novel, so they would draw traditional scrutiny and valuation. The model has none of this. It accepts any opening value, so it likely overstates what an overstater could get away with; by how much is not measured.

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

Final wealth at first death under the WDT over the same household's final wealth under the current system (same paths and death date). S4, x = 10, lien on; lien off gives the same figures to three places.

| base variant | deciles, a | deciles, b | Rich List, a | Rich List, b |
|---|---|---|---|---|
| α 0.1 | 0.958 | 0.957 | 0.14 | 0.12 |
| α 0.5 | 0.961 | 0.959 | 0.22 | 0.19 |
| α 1 (honest) | 0.965 | 0.962 | 0.32 | 0.28 |
| α 2 | 0.967 | 0.966 | 0.41 | 0.39 |

- At x = 40 honest declaration gives deciles 0.973 and 0.971, Rich List 0.36 and 0.30.
- At honest declaration, x = 10: the weaker schedule leaves the deciles at 1.00 and the Rich List at 0.75 (a) and 0.70 (b); the stronger one 0.89 and 0.86, and 0.32 and 0.27.
- How much of the Rich List is self-declared matters most: at 8% it ends with 0.15 and 0.13 of current-system wealth, against 0.32 and 0.28 on the base mix.
- The deciles' 3 to 4% shortfall barely depends on α. The misdeclaration effect is small beside the Rich List's change of system.
- The comparator keeps inheritance tax and omits every other returned tax, so it understates WDT-world wealth a little.

## The zone, and other measures (S2, `measure.md`)

- **Tolerant zone** (UK mix): the Rich List stays within 1% of honest for α 0.98 to 1.01, within 5% for 0.92 to 1.08 (opening value grandfathered). The paying deciles stay within 1% over the whole grid, 0.1 to 5, grandfathered, and up to about 3 with an honest opening value. Curves and both mixes: tables B and C.
- **Certainty equivalent** (γ = 4, all paying households): moves with final wealth, 0.99 at α 0.1 and 1.00 at α 2.
- **Discounting:** receipts are read at 2.40% (safe), 4.74% (fund) and the Green Book social rate; tables C and D.
- **Overstating:** the Rich List's gain comes largely from an overstated opening value (+13% at α 1.25 grandfathered, +1.4% with the opening value honest).
- **Haircut on all receipts, 0 to 20%:** present value falls one for one and the nine's median year does not move; in situation a the share not there by year 300 rises from 14% to 18%. For scale, today's tax gap is 6.4%, which is non-compliance, not lawful avoidance.
- **Persistence:** persistent and one-shot declaration differ only for the government, and little at the safe rate.

## What this cannot show

- α is one strategy for life. Nobody responds, is detected or is penalised, and the council does not react to declarations.
- Not run: consumption (the 3.5% figure is superseded); S4 at x 20 and 70; schedule variants with re-solved levy rows.
- The 300-year present value at 2.40% is weighted to far years.

## Run 10

Declaration is a separate population run, not a run 10 axis (415c).
