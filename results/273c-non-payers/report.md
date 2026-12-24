# 273c: non-payer wealth and saving paths

Driver `crossing.py`, tables `tables.py`; files `crossing.json`, `crossing.csv` (every year, every scenario), `tables.md` (the tables quoted here). Nothing under `model/` changed; the driver imports the model's base and the 217c rate function and runs in about 10 seconds, so it ran in the session, not on Actions (the brief asks for Actions only over about 10 minutes; no workflow added).

## Verdict

**The omission of non-payer paths is not harmless for the tax base, and is second order for the boundary.** The brief's falsifier (crossings add under 1% to the base over 30 years) fails on wealth: net of turnover, the people who cross add 3.6 to 4.4% of payer wealth at 1.1% growth and 4.9 to 6.3% at 2.1% by year 30, and nothing at zero growth. On revenue weight (a proxy: rate(W) times W with the 217c rate, because newcomers sit at the bottom of a rising schedule) the addition is 0.6 to 0.8% and 0.9 to 1.2% at year 30, about half of that on average over the 30 years. The arm therefore understates the base a little, in the direction of the conservative side of the boundary: a revenue gain of about 0.3 to 0.6% on average would move a boundary near x = 5% by a few hundredths of a point (arithmetic, proportional; I did not rerun the model), well inside the study's step of 0.5 and its seed noise. Where non-payer saving enters is not the boundary but the question of adequacy (section 3), which the arm cannot answer.

## 1. Who crosses W_min

**Data.** ONS Wealth and Assets Survey Round 8, Table 2.11 (April 2020 to March 2022): 52.04 million adults aged 16 and over by age band and household wealth band (integer percentages as printed). The household equivalent of W_min = £150,000 is £267,412 (I-D4c central, 1.78 times W_min); the table puts 55.7% of adults at or above it, against 52.4% in I-D4b (central; the table counts adults in households, rounded percentages). The wealth is total wealth including private pensions (below).

**Method (a synthetic cohort).** An adult below the threshold keeps their rank within their age group as they age (cross-sectional age profile of the table, log-linear between band edges), and their wealth also grows by the case's extra growth over GDP (W_min indexed to GDP per head, the model's reading). Two lenses, because they answer different questions:
- *Net* (life-cycle weight 0): ranks fixed, the whole non-payer distribution moves up with growth. This is the addition to the base in a population whose age structure stays as it is: the people who age into wealth replace those who die, so the net effect is growth alone.
- *Gross* (weight 1): the closed cohort follows the age gradient too. Of the people who are non-payers today, so many reach the threshold (28% at zero growth in 30 years) that most of it is turnover; it is an upper bound on crossings, not an addition to the base, and it mixes cohort effects (older cohorts are richer for housing reasons) with life-cycle accumulation.
Reading A puts the growth case on all wealth (the 237c and 252c reading); reading B is the corrected one (254c: the reinvestment is on net financial and pension), scaled by the share of those two classes in non-payer wealth (D4 to D7: 42%) over payers' (D8 to D10: 52%): 0.81.

**Share of today's non-payers at or above W_min** (adults in millions in brackets; `tables.md` section 1):

| | y5 | y10 | y20 | y30 |
|---|---|---|---|---|
| 1.1%, reading A, net | 2.9% (0.67) | 5.8% (1.35) | 11.7% (2.70) | 16.8% (3.86) |
| 1.1%, reading B, net | 2.4% (0.54) | 4.7% (1.08) | 9.4% (2.18) | 14.1% (3.26) |
| 2.1%, reading A, net | 5.6% (1.29) | 11.1% (2.57) | 19.8% (4.56) | 26.8% (6.19) |
| 2.1%, reading B, net | 4.5% (1.04) | 9.0% (2.07) | 17.0% (3.93) | 22.7% (5.24) |
| no extra growth, net | 0 | 0 | 0 | 0 |
| no extra growth, gross | 6.5% (1.50) | 12.3% (2.83) | 21.5% (4.95) | 28.0% (6.46) |
| 2.1%, reading A, gross | 11.0% (2.53) | 21.6% (4.98) | 38.4% (8.86) | 49.9% (11.51) |

**Added base** (crossers' wealth per adult over payer wealth, which grows at the case's rate by definition), year 30, net: 1.1%: 4.38% (A) and 3.55% (B); 2.1%: 6.29% (A) and 4.94% (B). Tax-weight proxy: 0.81, 0.63, 1.24 and 0.90%. By year: 10 years 1.3 to 3.1% of the base and 0.2 to 0.6% on the proxy; the path is near linear (`tables.md` section 3). The crossers hold £172,000 to £217,000 each on average at year 30 (per adult), just above W_min, which is why the proxy is about a fifth of the wealth share.

**Pension and the threshold.** The rule is in the repo: `project/decisions.md` line 36 (author): "pension wealth is inside the WDT base", and the model's threshold test is on total wealth, which in WAS and the pack's `wealth_total` includes private pensions (I-D4a); the kernel adds the pension balance to the assessed base (`kernel.py` `book.pen`). No policy text I found states the threshold test in words (the model is the rule); if the author means a pension-exclusive threshold, the non-payer share would rise (pension is 35% of household wealth) and this table and I-D4b would change. No NEEDS THE AUTHOR for the model; the policy wording is for the guru to confirm.

**What I could not build.** The brief asks for wealth path by age, saving rate by income decile and pension accrual from the register's WAS tables. The repo holds no joint table of age, income and saving, so the age-wealth cross-section (Table 2.11) carries saving and pension accrual implicitly (it is where people end up), and the explicit saving flows enter only through the adequacy arithmetic in section 2. Not modelled, and each adds crossers: inheritance (heirs of wealthy parents, a transfer the age gradient does not carry), household formation, house-price gains above the case's growth, and a threshold indexed to prices (crossings rise) or to nothing (they rise a lot). Mortality is ignored (heirs take the quantile). Percentages in the table are integers, so the cdf near the threshold (the 200,000 to 300,000 band, 10% of persons) is interpolated from a rounded value; a point of rounding there is about 1 point of the crossing share.

## 2. Are non-payer savings adequate, with and without WDT

**Without.** The Resolution Foundation figures read in 259c (working-age adults, GB, 2018 to 2020; not re-fetched): 30% hold under £1,000 in savings (45% in the bottom income third, 26% middle, 18% top) and 51% have under three months' income. Non-payers are 47.6% of adults. If every adult under £1,000 is a non-payer, at most 63% of non-payers are under £1,000; the real share is lower if some payers (asset-rich, liquidity-poor) are also there. Fifty-one percent without three months' income is more than the non-payer share, so some payers also lack three months' of liquid cover: the group is not the non-payers alone. I have no cross-tabulation of savings by wealth band, so the baseline for non-payers is a bound, not an estimate.

**With WDT** (tax saving alone; the model has no non-payer behaviour, so this is arithmetic on its M4b and M4c, run 5, S_central, p10 and p90; the model gives no central; `tables.md` section 4). The reference worker's saving is £99 to £331 a month at the 25th percentile of income (£110 to £397 at the median); non-payers overall save 2.3 to 8.4% of income (D1: 5.8 to 17.1%).
- A £1,000 buffer from the saving alone: if a half of the saving is kept, 6 to 20 months at the 25th percentile; if all, 3 to 10 months; if only the ONS household saving ratio 6.6% is kept, 46 to 153 months (4 to 13 years). Of the people under £1,000, taken as spread evenly from 0 to £1,000, 59% to all are lifted above it within a year at a half kept; 24 to 79% within three years at 6.6% kept.
- Three months' income: 3.0 to 10.8 years if all the saving is kept (overall), 5.9 to 21.6 at a half, 45 to 163 at 6.6%; D1 1.5 to 4.3 years if all kept.
So the saving is large enough to close the £1,000 gap for most within a few years but a three-month buffer only if most of it is saved, a large share of the long horizon. How much non-payers would save of it is the open number: it is a behaviour the model has no handle on.

## 3. What this means for the boundary, and what it cannot say

The omission leaves out about 0.3 to 0.6% of average revenue and 3.6 to 6.3% of the wealth base by year 30 on net counts; it is not a reason to change a boundary result, but the next time the arm is extended the crossing path is the first non-payer addition worth making (the numbers above are its target). The adequacy question has no effect on the boundary at all: non-payer saving does not enter the fund. It matters for the claim that WDT leaves non-payers better off, where M4b and M4c are the evidence and the table in section 2 is the arithmetic of what that means for a buffer.
Cannot show: who crosses (the age table is a cross-section of households, not people followed), whether crossers avoid the threshold (a bunching response is not in it), non-payer saving behaviour.

## Sources
ONS, Household total wealth in Great Britain, April 2020 to March 2022, Table 2.11 (`data/rates/totalwealthtables.xlsx`); register rows I-D4a, I-D4b, I-D4c, I-D4h; `data/country-packs/GBR/decile_composition.csv`, `wealth_distribution.csv`; `results/255c-headline-corrected/solve.json`, `results/181c-final-run/2026-12-03-run5/outputs.json` (OL1, O4b); `results/259c-welfare-check/report.md` section 5 (Resolution Foundation, *Precautionary tales*, as read there); `project/decisions.md` line 36.
