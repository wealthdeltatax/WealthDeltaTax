# 428c rough sweep: route mix (A, B, C, D) against declaration

ROUGH. 200 paths, one seed (20261118), 300 years, the headline point cell of `results/292c-headline/run.py` (household arm, **unreactive** council, x 10, N1). Driver `sweep.py`; every number in `sweep_a.csv` and `sweep_b.csv`. Not a result for a paper.

## What is anchored and what is not

- Which assets are fungible (Routes A and C) or not (B and D) follows the asset class. UK composition anchors that share. The household arm routes **non-pension** wealth only.
  - ONS Wealth and Assets Survey 2020-22: property 40, private pension 35, financial 14, physical 10 (% of total). Fungible share of non-pension 14/64 = **22%**. ONS has suspended accredited status for this round. <https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/totalwealthingreatbritain/april2020tomarch2022>
  - Wealth Tax Commission evidence paper 1, Table 1, 2016-18, with business wealth (GBP tn): property 5.1, financial 1.7, business 1.0, physical 0.5. Fungible (financial + business) 2.7/8.3 = **33%**. <https://warwick.ac.uk/fac/soc/economics/research/centres/cage/manage/publications/wp576.2021.pdf>
  - The register (I-D13a to d, a framing judgement) puts 58% on A and C. That is above both.
  - Counting all business and financial wealth as fungible is generous (a sole trader's assets may not be).
- **Self-declared or professionally valued is a choice, and no UK data say what people would choose.** Register take-up (14% of fungible to C, 40% of non-fungible to D), 10% of each, and 100% of each.

| Mix | A | B | C | D |
|---|---|---|---|---|
| Register (model today) | 50.0 | 25.0 | 8.0 | 17.0 |
| UK with business wealth, little self-declaring | 29.7 | 60.3 | 3.3 | 6.7 |
| UK with business wealth | 28.4 | 39.9 | 4.6 | 27.1 |
| UK household survey | 19.0 | 46.4 | 3.0 | 31.6 |
| UK with business wealth, all self-declared | 0.0 | 0.0 | 33.0 | 67.0 |

## 1. The mix on its own (everyone honest)

Net wealth delta tax, % of GDP, mean over paths and years; the median year the nine taxes are all retired.

| Mix | a: years 1-30 | a: years 31-100 | a: nine retired | b: years 1-30 | b: years 31-100 | b: nine retired |
|---|---|---|---|---|---|---|
| Register (model today) | 4.69 | 3.72 | 230 | 6.66 | 9.62 | 195 |
| UK with business wealth, little self-declaring | 5.08 | 3.55 | 228 | 7.15 | 9.29 | 195 |
| UK with business wealth | 4.32 | 3.88 | 230 | 6.18 | 9.92 | 195 |
| UK household survey | 4.15 | 3.95 | 230 | 5.97 | 10.05 | 195 |
| UK with business wealth, all self-declared | 2.84 | 4.50 | 230 | 4.28 | 11.00 | 192 |

## 2. Everyone misdeclares their C and D assets

Change against the honest run of the same mix, %. "Grandfathered": the opening value is declared at the same ratio; "honest open": true at the start, the ratio from year 1. Declared / true: 0.8, 1.25, 0.5.

### Situation a

| Mix | declared, opening | tax, years 1-30 | tax, years 31-100 | payers' wealth, year 30 | payers' wealth, year 100 |
|---|---|---|---|---|---|
| Register (model today) | 0.8, grandfathered | +1.4 | -1.0 | -0.4 | -0.1 |
| Register (model today) | 0.8, honest open | +0.8 | -0.5 | -0.2 | -0.1 |
| Register (model today) | 1.25, grandfathered | -1.2 | +0.8 | +0.4 | +0.1 |
| Register (model today) | 1.25, honest open | +0.4 | -0.3 | -0.1 | -0.0 |
| Register (model today) | 0.5, grandfathered | +3.2 | -2.2 | -1.0 | -0.4 |
| UK with business wealth, little self-declaring | 0.8, grandfathered | +0.5 | -0.4 | -0.2 | -0.1 |
| UK with business wealth, little self-declaring | 0.8, honest open | +0.3 | -0.2 | -0.1 | -0.0 |
| UK with business wealth, little self-declaring | 1.25, grandfathered | -0.2 | +0.2 | +0.1 | +0.0 |
| UK with business wealth, little self-declaring | 1.25, honest open | +0.3 | -0.2 | -0.1 | -0.0 |
| UK with business wealth, little self-declaring | 0.5, grandfathered | +1.1 | -0.9 | -0.4 | -0.2 |
| UK with business wealth | 0.8, grandfathered | +2.3 | -1.4 | -0.6 | -0.2 |
| UK with business wealth | 0.8, honest open | +1.5 | -0.8 | -0.3 | -0.1 |
| UK with business wealth | 1.25, grandfathered | -2.2 | +1.3 | +0.6 | +0.2 |
| UK with business wealth | 1.25, honest open | +0.5 | -0.3 | -0.2 | -0.0 |
| UK with business wealth | 0.5, grandfathered | +5.4 | -3.1 | -1.4 | -0.5 |
| UK household survey | 0.8, grandfathered | +2.8 | -1.5 | -0.7 | -0.2 |
| UK household survey | 0.8, honest open | +1.9 | -1.0 | -0.4 | -0.1 |
| UK household survey | 1.25, grandfathered | -2.7 | +1.5 | +0.7 | +0.2 |
| UK household survey | 1.25, honest open | +0.6 | -0.3 | -0.2 | -0.0 |
| UK household survey | 0.5, grandfathered | +6.6 | -3.6 | -1.6 | -0.6 |
| UK with business wealth, all self-declared | 0.8, grandfathered | +10.8 | -3.7 | -1.8 | -0.5 |
| UK with business wealth, all self-declared | 0.8, honest open | +8.6 | -2.9 | -1.4 | -0.3 |
| UK with business wealth, all self-declared | 1.25, grandfathered | -12.5 | +4.3 | +2.1 | +0.5 |
| UK with business wealth, all self-declared | 1.25, honest open | +0.8 | -0.2 | -0.2 | -0.3 |
| UK with business wealth, all self-declared | 0.5, grandfathered | +23.9 | -8.3 | -3.9 | -1.0 |

### Situation b

| Mix | declared, opening | tax, years 1-30 | tax, years 31-100 | payers' wealth, year 30 | payers' wealth, year 100 |
|---|---|---|---|---|---|
| Register (model today) | 0.8, grandfathered | +1.0 | -0.6 | -0.4 | -0.2 |
| Register (model today) | 0.8, honest open | +0.6 | -0.2 | -0.1 | -0.1 |
| Register (model today) | 1.25, grandfathered | -1.1 | +0.6 | +0.4 | +0.2 |
| Register (model today) | 1.25, honest open | +0.3 | -0.3 | -0.2 | -0.0 |
| Register (model today) | 0.5, grandfathered | +2.1 | -1.4 | -0.8 | -0.4 |
| UK with business wealth, little self-declaring | 0.8, grandfathered | +0.4 | -0.3 | -0.2 | -0.1 |
| UK with business wealth, little self-declaring | 0.8, honest open | +0.3 | -0.1 | -0.0 | -0.0 |
| UK with business wealth, little self-declaring | 1.25, grandfathered | -0.2 | +0.1 | +0.0 | +0.1 |
| UK with business wealth, little self-declaring | 1.25, honest open | +0.3 | -0.3 | -0.2 | -0.0 |
| UK with business wealth, little self-declaring | 0.5, grandfathered | +0.7 | -0.6 | -0.3 | -0.2 |
| UK with business wealth | 0.8, grandfathered | +1.6 | -0.9 | -0.6 | -0.2 |
| UK with business wealth | 0.8, honest open | +1.1 | -0.4 | -0.2 | -0.1 |
| UK with business wealth | 1.25, grandfathered | -1.9 | +0.9 | +0.6 | +0.2 |
| UK with business wealth | 1.25, honest open | +0.5 | -0.4 | -0.2 | -0.1 |
| UK with business wealth | 0.5, grandfathered | +3.7 | -2.0 | -1.3 | -0.6 |
| UK household survey | 0.8, grandfathered | +2.0 | -1.0 | -0.6 | -0.2 |
| UK household survey | 0.8, honest open | +1.4 | -0.5 | -0.3 | -0.1 |
| UK household survey | 1.25, grandfathered | -2.3 | +1.0 | +0.7 | +0.2 |
| UK household survey | 1.25, honest open | +0.6 | -0.4 | -0.3 | -0.1 |
| UK household survey | 0.5, grandfathered | +4.6 | -2.3 | -1.5 | -0.6 |
| UK with business wealth, all self-declared | 0.8, grandfathered | +6.8 | -2.4 | -1.6 | -0.3 |
| UK with business wealth, all self-declared | 0.8, honest open | +5.1 | -1.7 | -1.1 | -0.2 |
| UK with business wealth, all self-declared | 1.25, grandfathered | -9.0 | +3.1 | +2.1 | +0.3 |
| UK with business wealth, all self-declared | 1.25, honest open | +0.7 | -0.5 | -0.4 | -0.3 |
| UK with business wealth, all self-declared | 0.5, grandfathered | +15.1 | -5.4 | -3.5 | -0.7 |

## What it suggests (provisional)

- **The mix matters more than misdeclaration.** Honest tax in years 1-30 runs from 2.8% to 5.1% of GDP across mixes in situation a. More self-declared non-fungible wealth (D) moves tax from early to late, since D pays only on realisation.
- **With UK-anchored mixes and register take-up, a 20 to 25% error moves tax by under 3% either way**, in opposite directions early and late. With everything self-declared it is up to 13%, and 24% at a ratio of 0.5 (situation a).
- Understating raises tax in years 1-30 and lowers it in years 31-100. Grandfathered overstating does the reverse.
- Payers' wealth moves by under 4% at year 30 and about 1% at year 100.
- The nine are retired in much the same year within a mix. Refunds go unpaid on no path; the government borrows on at most 1.5% of paths.

## Limits

- One ratio for everyone, fixed for life; no detection, penalty, behaviour or change of route.
- Payers' wealth is a mean over paths, not a welfare or discounted measure: it cannot show honesty cheapest.
- Year 100 to 300 and the fund's size are left out: mechanical extrapolation.
- In situation a the nine are not retired by year 300 on 11 to 20% of paths, under the unreactive council used here.
- The route mix is patched in the driver; the register is unchanged.
