# 556c: the spread within groups and the retirement year

Slices: run 53137291799 (commit e6210683f); pooled in run 53185431721 (commit d2192321c, artifact sha256 dee0c5a57ca75d2a5b084deb828411e6ec17aa6f9b072eaf5df0c760d741496c). Household-type check: run 53137291799, artifact sha256 7aac6cd7ecd516f7c3b6816e9f589e38f1ae14f43655c8397bd7c4428761ff1a. Every figure: `tables.md`, `cells.csv`, `finer.csv`.

## Finding
- **Retirement comes earlier with a spread.** Median retirement year at the central 5.5 points: 2 to 4 years earlier. Across 3.0 to 7.0 points: 0 to 4 years earlier.
- **The model errs late.** The change is small beside the range across paths (10th to 90th percentile about 45 to 132).
- **Recommendation: do not build the spread into the model.** State the limitation. Ten household types multiply the lines tenfold; 1,000 paths would need about 65 GB, so it cannot run on today's runners.

## Retirement year (median)
Central a and b are the two central scenarios; area and end-point the two assessment rules.

| cell | representative | SD 3.0 | SD 5.5 | SD 7.0 |
|---|---|---|---|---|
| a, area | 86 | 84 | 82 | 82 |
| a, end-point | 83 | 82 | 80 | 80 |
| b, area | 67 | 66 | 65 | 65 |
| b, end-point | 65 | 65 | 63 | 62 |

Path by path, the median change is 0 or -1 year, and 3 to 11% of paths retire later.

## Funding safety
- **Fund at year 100** (median, % of GDP), SD 5.5 against the representative: a area 1,539 / 1,455; a end-point 1,595 / 1,519; b area 1,773 / 1,816; b end-point 1,800 / 1,800.
- **First warning tier** (share of paths): falls. a area 29% to 6% at 5.5; a end-point 16% to 1%; b already 0.3% or less.
- **Second tier, backstop, management failure:** 0.4% of paths or less in every cell. No shortfall at the 99th percentile.

## Receipts (net, % of GDP, mean), SD 5.5 over the representative
| cell | years 1-30 | years 31-100 | years 101-300 |
|---|---|---|---|
| a, area | x1.16 | x1.04 | x0.85 |
| a, end-point | x1.17 | x1.05 | x0.85 |
| b, area | x1.13 | x0.94 | x0.84 |
| b, end-point | x1.13 | x0.93 | x0.87 |

Earlier receipts are higher and late receipts lower. Years 1-30 exceed 550c's x1.09 to x1.12 (household arm alone, GBP); the difference was not traced.

## Caps, unpaid balances, liens
- **Refunds lost to the caps by year 100** (GBP bn, mean), representative to SD 5.5: a area 570 to 792; a end-point 1,453 to 1,321; b area 260 to 512; b end-point 1,599 to 986. The direction depends on the assessment rule.
- **Unpaid balances:** at most 0.01 bn at year 100 and at the end. None of the change rests on unpaid Route D balances (559c closed them).
- **Lien balance at year 100** rises with the spread: a area 2,501 to 3,407 bn; b area 5,342 to 7,884 bn. Its part in the retirement year was not isolated.

## Are ten types enough?
Household arm alone, equal wealth, ten uneven types against 1,000 even households (`finer.csv`):
- **Years 1-30:** net receipts within 0.5%.
- **Years 31-100:** ten types overstate by up to 1% (2% on market paths) at 3.0 points, 1% (4%) at 5.5 and 5% (6%) at 7.0.
- **Refunds lost, years 1-30:** within 3%.
- The error of the retirement year itself was not measured.

## Method
- 508c's two central cells under each rule, on 554c's ruled defaults. One seed (20261118), 1,000 paths, 300 years.
- Each of 14 lines split into ten households (10, 15, 15, 15, 15, 10, 10, 6, 3, 1% from bottom to top) with a lasting return spread, at the representative's total untaxed wealth. No behaviour; pension returns not spread.
- The council acts on medians over the paths of its run, so a run in slices is not a part of the full run. Spread and representative cells are both run in 8 slices of 125 paths. The representative unsliced gives a median within 1 year of the sliced one.
- Zero spread equals the model: S1 run 52928971116 (20 paths, 300 years). On merged main (local, 4 paths) three cells are equal and one differs on one path after year 253 by at most 1.5e-6, with the same retirement years.

## Limits
- One seed, against three in 508c.
- Differences of 1 year are at the level of the slicing error.
- The anchor and cohort cap act on a line as a whole, not household by household.
- The equal-wealth step misses at most 0.2% of wealth (`unmet_share_of_wealth`).
