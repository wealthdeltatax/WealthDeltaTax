# 440c S3: predictions (written before the run)

Basis: 428c's rough sweep (200 paths, one seed, unreactive council) and the stored 434c, 436c and 428c S4 reports. The sweep's numbers are not carried into the report; these are what I expect the run to show, so a miss is visible.

| # | Prediction | What would make it wrong |
|---|---|---|
| 1 | **The register-mix honest cell reproduces the stored base** (`results/436c-fund-rules/runs.csv`, `uncapped`, a x 34, seed 20261118): all 110 fields equal | any field differs |
| 2 | **Tax in years 1 to 30 moves most** across mixes, in the order of the fungible and self-declared shares: "UK, little self-declaring" highest, "UK, all self-declared" lowest, the register between; the spread across the five named mixes is at least 25% of the register's value in each of a and b at x 10 | a spread under 25%, or another order |
| 3 | **Tax in years 31 to 100 moves the other way**, by less in points than years 1 to 30 | the same direction, or a larger move |
| 4 | **The nine's completion year** differs across the five named mixes by at most 10 years in each cell, and by less than the range over the three seeds in at least half the cells | a mix range over 10 years, or seeds much tighter than mixes in most cells |
| 5 | **Fund at year 100** (median, % of GDP) moves in the same direction as the early tax (more early tax, larger fund), by under 25% across the named mixes | a larger move or the other direction |
| 6 | **Breach** (paths with a gap over 1% of GDP) stays under 1% in every cell on the lag-1 council | any cell at 1% or more |
| 7 | **Tolerant zone:** the paying deciles stay within 1% of honest at all four alphas on all five mixes; the Rich List is outside 5% at alpha 0.5, 1.25 and 2.0 on every mix with any self-declared share, and outside 1% at alpha 0.9 on the register and UK-with-business mixes | deciles outside 1%, or a Rich List inside 5% at 1.25 |
| 8 | **The zone is widest for the Rich List on the little-self-declaring bracket** and narrowest on the all-self-declared bracket | another order |
| 9 | **Block** (8% receipts, council shape, cap 1.0, independent): the target is reached in every cell; the share of households in the block is 85 to 99% in all ten, and the five named mixes lie within 10 points of each other | a cell not reaching 8%, a block outside 85 to 99, or a range over 10 points |
| 10 | **Self-declaration sweep** (f 0.33, sC = sD from 0 to 1): early tax falls steadily as the self-declared share rises, with no turning point | a turning point |
| 11 | **x 70 honest cells** show the same order of mixes as x 10 and 34 for the early tax | a different order |
