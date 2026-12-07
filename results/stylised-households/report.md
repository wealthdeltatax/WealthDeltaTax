# 305c: the end state for stylised households

Study run 47897585699, brief 305c, commit `cf96e277`, 200 paths, horizon 200 years, seed 20261118 (first run 47817772573, commit `b54cb14`, superseded: its independent reading missed M16 by up to 6.1e4 pounds and its nine-tax columns repeated the six). All pounds are a household a year in base-year pounds; the full set of tables is `tables.md`.

## Verdict

The claim holds for the minimum-wage household with no wealth (i) in every cell: at the end state it saves the retired taxes and pays almost no WDT. It does not hold for every household on the way there. In situation (b), the fast pace (x 39.8), the owner households ii and iii are worse off at the limit for years in the middle of the horizon, and the wider the end threshold is above £150,000 an adult, the longer and deeper. In situation (a) every one of the five is better off at the limit at every year shown (at the run's replaced share ii, iii and v are worse off in the first decades, below). At year 200 all five are better off in every cell: the median WDT is zero and the saving is the whole retired bill. A household's loss is a path result: at year 100 the P10 position of ii is -£7,948 (a) and -£30,392 (b), the median is positive.

## The households, the joint and its approximation

| | household | income decile | wealth a household | line taken |
|---|---|---:|---:|---|
| i | minimum wage, no wealth | 2 | 0 | D1 |
| ii | minimum wage, owns a £300,000 home | 2 | 300,000 | D6 |
| iii | asset-rich, income-poor pensioner | 1 | 376,600 (P75 of decile 1) | D6 |
| iv | median earner | 5 | 236,500 (P50 of decile 5) | D5 |
| v | high earner | 10 | 932,200 (P50 of decile 10) | D9 |

Minimum wage is read as income decile 2; decile 1 is run as a variant (i1, ii1). **Joint source:** ONS Wealth in Great Britain, Round 8, Table 2.6, household wealth percentiles within each income decile (`table26.csv`). It is an approximation: it gives percentiles inside a decile, not a joint distribution, and the model's WDT exists only for its 14 representative lines, so a household takes the line nearest its wealth (ln distance): ii and iii both take D6 (£353,900 a household, £177k an adult), which is above the £150,000 threshold. **Independent reading (beside it):** every household holds the mean WDT of all households, the assumption of 296c and 300c; it equals the model's own M16 mean position (early check: largest difference 1.2e-10 pounds, six, first 50 paths).

## Today's tax and what the limit saves

The saving at the limit is the model's incidence of the retired taxes by income decile (`tables.md`, first section). For the six taxes it is £3,076 (decile 1) and £3,609 (decile 2), 36% and 41% of the old bill. For the nine, adding income tax, NICs and VAT, it is £8,059 and £11,680, 95% and 133% of the old ETB bill. **Limitation:** a tax with no published decile split falls back to gross income, proportional. Real income tax and NICs are progressive and VAT is regressive in the ETB, so the model overstates what the low deciles save. For deciles 1 to 9 the nine-tax saving exceeds the household's whole ETB tax bill (decile 2: £11,680 against £8,757). The six-tax rows are not affected by this. Capping the saving at the ETB bill (arithmetic on the run's numbers: position + bill - saving where the saving is above the bill) leaves i better off (+£8,757 at year 200) and changes none of the (a) results; in (b) it turns iv worse off at year 100 at end thresholds of £300,000 (-£1,470) and £600,000 (-£3,205). The headline sign for i does not depend on the VAT and NI incidence; the size does.

## Verdict table, end state (limit, all nine replaced, joint reading)

Fixed threshold and one descending path (start £5m, 40 years, linear in ln W); both situations. Position is the saving less the WDT paid, with the percent of the old total tax bill and the verdict. Run 47897585699, brief 305c, commit `cf96e277`.

**Situation a, fixed** (end threshold £150,000 an adult)

| household | year 30 | year 60 | year 100 | year 200 | share of paths its WDT is paid, year 100 |
|---|---|---|---|---|---|
| i: minimum wage, no wealth | 11,680 (+133.4%) better | 11,680 (+133.4%) better | 11,607 (+132.5%) better | 11,680 (+133.4%) better | 52% |
| ii: minimum wage, owns a home | 11,022 (+125.9%) better | 10,722 (+122.4%) better | 10,433 (+119.1%) better | 11,680 (+133.4%) better | 73% |
| iii: asset-rich income-poor pensioner | 7,084 (+83.4%) better | 6,652 (+78.3%) better | 6,868 (+80.9%) better | 8,059 (+94.9%) better | 75% |
| iv: median earner | 19,283 (+118.7%) better | 18,878 (+116.2%) better | 18,578 (+114.4%) better | 19,527 (+120.2%) better | 70% |
| v: high earner | 60,712 (+85.8%) better | 61,463 (+86.8%) better | 63,772 (+90.1%) better | 63,853 (+90.2%) better | 74% |

**Situation a, descending** (end threshold £150,000 an adult)

| household | year 30 | year 60 | year 100 | year 200 | share of paths its WDT is paid, year 100 |
|---|---|---|---|---|---|
| i: minimum wage, no wealth | 11,680 (+133.4%) better | 11,680 (+133.4%) better | 11,607 (+132.5%) better | 11,680 (+133.4%) better | 52% |
| ii: minimum wage, owns a home | 11,680 (+133.4%) better | 10,599 (+121.0%) better | 10,075 (+115.1%) better | 11,680 (+133.4%) better | 74% |
| iii: asset-rich income-poor pensioner | 8,059 (+94.9%) better | 6,419 (+75.6%) better | 6,482 (+76.3%) better | 8,059 (+94.9%) better | 75% |
| iv: median earner | 19,527 (+120.2%) better | 18,832 (+115.9%) better | 18,389 (+113.2%) better | 19,527 (+120.2%) better | 70% |
| v: high earner | 62,324 (+88.0%) better | 58,943 (+83.3%) better | 63,674 (+89.9%) better | 63,853 (+90.2%) better | 74% |

**Situation b, fixed** (end threshold £150,000 an adult)

| household | year 30 | year 60 | year 100 | year 200 | share of paths its WDT is paid, year 100 |
|---|---|---|---|---|---|
| i: minimum wage, no wealth | 11,680 (+133.4%) better | 11,057 (+126.3%) better | 11,634 (+132.9%) better | 11,680 (+133.4%) better | 75% |
| ii: minimum wage, owns a home | 8,068 (+92.1%) better | 3,127 (+35.7%) better | 7,536 (+86.1%) better | 11,680 (+133.4%) better | 83% |
| iii: asset-rich income-poor pensioner | 2,632 (+31.0%) better | -3,503 (-41.2%) worse | 4,914 (+57.9%) better | 8,059 (+94.9%) better | 82% |
| iv: median earner | 17,245 (+106.2%) better | 13,349 (+82.2%) better | 14,216 (+87.5%) better | 19,527 (+120.2%) better | 83% |
| v: high earner | 51,054 (+72.1%) better | 49,442 (+69.8%) better | 63,772 (+90.1%) better | 63,853 (+90.2%) better | 81% |

**Situation b, descending** (end threshold £150,000 an adult)

| household | year 30 | year 60 | year 100 | year 200 | share of paths its WDT is paid, year 100 |
|---|---|---|---|---|---|
| i: minimum wage, no wealth | 11,680 (+133.4%) better | 11,041 (+126.1%) better | 11,634 (+132.9%) better | 11,680 (+133.4%) better | 75% |
| ii: minimum wage, owns a home | 9,823 (+112.2%) better | -493 (-5.6%) worse | 3,080 (+35.2%) better | 11,680 (+133.4%) better | 83% |
| iii: asset-rich income-poor pensioner | 5,054 (+59.5%) better | -8,958 (-105.5%) worse | -2,872 (-33.8%) worse | 8,059 (+94.9%) better | 83% |
| iv: median earner | 19,527 (+120.2%) better | 11,396 (+70.2%) better | 10,302 (+63.4%) better | 19,527 (+120.2%) better | 84% |
| v: high earner | 55,203 (+78.0%) better | 35,814 (+50.6%) better | 63,522 (+89.7%) better | 63,853 (+90.2%) better | 81% |

At the limit with only the six taxes replaced (`tables.md`): in (b), fixed, ii, iii and iv are worse off at years 60 and 100 (ii -£4,944 and -£535; iii -£8,486 and -£69; iv -£1,413 and -£547), v at years 30 and 60; descending, ii, iii and iv at years 60 and 100 (to -£13,941 for iii). In (a) no household is worse off at the six-tax limit.

## Who is worse off at the limit, and why

- **Wealth above the end threshold.** The households that lose are ii and iii, both on line D6 (£177k an adult against £150k), and in (b) with a higher end threshold, ii, iii and iv. They pay WDT on their gain each year while the retired taxes they save are the same for any wealth: ii (decile 2) saves £11,680 yet at the (b) end thresholds of £300,000 and £600,000 pays more than that at year 100 (position -£9,640 and -£19,481; iii -£13,261 and -£23,102). Reading, not tested here: the WDT on a gain falls on a line whose wealth is above the threshold in the year, and the line's wealth grows through the threshold over the horizon.
- **Low decile saving.** iii sits in decile 1, which saves the least (£8,059 nine, £3,076 six), so the same WDT bill turns the position negative first: with six taxes replaced iii is the worst off of the five (-£8,486 at year 60, (b) fixed).
- **Pace.** (b) replaces faster, so the WDT is collected when little of the saving has arrived; at the run's replaced share ii and iii are worse off in years 1 to 30 even in (a) (ii -£179, iii -£731 at year 30).
- **Decile 1 variants.** The minimum-wage owner in decile 1 (ii1) is worse off once, (b) descending at year 100 (-£541); i1 is better off in every cell.
- **The descending path** is worse than the fixed one for ii and iii in (b) at year 60 and 100 (the cause is not isolated by this run).

## What this does not show

- The joint is Table 2.6 percentiles on the nearest of 14 lines; WDT is a step function of wealth, so households in the same line share a result (ii and iii).
- The sweep of the end threshold keeps 299c's start multiple (33.3 times the end threshold) and the pace solved at £150,000.
- Median positions at year 200 are the full saving because the median WDT is zero; a share of paths still pays (5% worse off in the `tables.md` year-by-year table).
- The nine-tax saving uses the model's incidence (above).

Nothing under `model/` changed.
