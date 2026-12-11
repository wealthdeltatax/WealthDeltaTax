---
id: OA-20261211-03
type: web-research
question: What UK evidence exists for the joint household income–wealth distribution, and what should replace or validate the model's derived I-D9 inputs?
in-reply-to: 369r
supersedes: none
repo-commit: a9b0e70
sources: OECD, Balestra and Oehler (2023), Measuring the joint distribution of household income, consumption and wealth at the micro level, https://doi.org/10.1787/f9d85db6-en, read 2026-12-11, Tables 3.1 and 4.1, Figures 4.1 and B.1; UK Data Service Study 7215, https://datacatalogue.ukdataservice.ac.uk/studies/study/7215 and Round 8 user guide https://doc.ukdataservice.ac.uk/doc/7215/mrdoc/pdf/7215_was_userguide_round_8.pdf, read 2026-12-11; ONS Wealth and Assets Survey guide https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/debt/methodologies/wealthandassetssurveyqmi, read 2026-12-11; OSR Assessment Report 396 https://osr.statisticsauthority.gov.uk/publications/statistics-from-the-wealth-and-assets-survey/, read 2026-12-11; Advani, Bangham and Leslie (2021), https://doi.org/10.1111/1475-5890.12286, read 2026-12-11; DWP Second Pensions Commission Evidence Pack 2026, https://assets.publishing.service.gov.uk/media/6a2bd5f61f6fa5c3377e5e51/second-pensions-commission-report-evidence-pack.pdf, p.32, read 2026-12-11; IFS (2023), https://ifs.org.uk/publications/characteristics-and-consequences-families-low-levels-financial-wealth, read 2026-12-11; repo: model-specs/inputs.md (I-D9a–n), model-specs/lever-register.md, model-specs/assumptions-ledger.md, project/decisions.md, project/inbox/from-openai/OA-20261208-11-uk-wages-and-joint-income-wealth-data.md (main a9b0e70; prior note on inbox/openai)
verified: unverified
confidence: high
status: new
---

## Answer

**A published UK joint income–wealth distribution does exist, but the best identified source is older and coarser than the model needs.** The OECD/Eurostat 2023 working paper publishes a Great Britain 2015 joint income-and-wealth distribution: a 5-by-5 quintile cross-tab in Annex B (Figure B.1), plus a top-decile overlap measure. Its UK source is the Wealth and Assets Survey (WAS), which already observes income and wealth for the same households; the statistical matching in the UK exercise adds consumption from the Living Costs and Food Survey, not income to wealth. This corrects the earlier note's broad statement that no published joint table was found. I did not find a published current-year 10-by-10 income-decile × wealth-decile matrix.

For a current, directly relevant table, the best route remains to construct a weighted 10-by-10 table from the WAS Round 8 microdata (UK Data Service Study 7215). However, Round 8 has serious quality caveats: its response rate was 41%, and the OSR suspended accredited-statistics status from Round 8 onwards. The microdata are usable for research, but a fine-grained table should carry uncertainty and non-response caveats rather than be treated as ground truth.

**Recommendation:** use the OECD 2015 table as an immediate independent check; retain current I-D9 as a labelled derived approximation for the 288c baseline; then commission or build a Round 8 microdata table as a separate empirical upgrade, with Round 7 and top-tail sensitivities. Do not silently replace the existing central inputs until the new table's definitions and weighted results have been checked against the current pack.

## Evidence

### 1. A published joint distribution was missed in the earlier search

Balestra and Oehler's OECD/Eurostat working paper (2023), Table 3.1, identifies the UK national exercise as 2015, with:
- recipient data: WAS income and wealth;
- donor data: Living Costs and Food Survey consumption;
- method: random hot-deck statistical matching;
- matching variables for consumption: total income, property income, wages, self-employment income, benefits, age, council tax, pension, gender, ethnicity, marital status and region.

The important distinction is that income and wealth are already jointly observed in WAS. The hot-deck procedure adds consumption; it does not manufacture the income–wealth relationship. The data cover Great Britain, not Northern Ireland. [Reported; OECD/Eurostat (2023), Table 3.1 and Annex A, read 2026-12-11.]

The paper publishes the UK joint distribution by income and wealth quintile in Annex B Figure B.1. Figure 4.1 also reports the proportion simultaneously in the top income and wealth groups. Table 4.1 reports that, in the UK 2015 exercise, the households in the intersection of the top income and top wealth quintiles account for 7.6% of households, 19.6% of income and 36.8% of wealth. [Reported; OECD/Eurostat (2023), Figure 4.1, Figure B.1 and Table 4.1, read 2026-12-11.]

This is useful evidence that income and wealth are positively associated, but not interchangeable. The quintile cross-tab also shows that households are spread across off-diagonal cells; the relationship is not a deterministic ranking. The OECD paper notes that the association is stronger at the tails than around the middle. Do not turn the UK top-quintile overlap into a correlation coefficient or assume that it supplies the missing 10-by-10 conditional means.

The OECD table is a published, usable benchmark, not a current substitute for Round 8. Its reference year is 2015, and its definitions and wealth components must be checked before comparing it with WDT's gross household income and total net wealth definitions.

### 2. What the current model uses

The main I-D9 income rows are not observed conditional means from a joint microdata table:
- I-D9a–d give mean gross household income for wealth bands D4–5, D6–7, D8–9 and D10. Their central values are £50,300, £63,000, £71,500 and £71,400 respectively (FYE 2024 level). They are derived from ONS Table 2.6 by inverting wealth quartiles within gross-income deciles and applying an income-decile shape anchored to separate income quintile means.
- The ledger gives a ±20% judgement range around the derived central values. The register itself flags I-D9d as the weakest: the top income decile's anchor mean is £155,000 and the very rich are not captured.
- I-D9i–k extend the same method to wealth deciles D1–D3, with central means £25,500, £31,000 and £37,500. Their high cases are pulled towards independence to match a Resolution Foundation low-income share; the register records a 24-point disagreement between that source and the other method.
- I-D9e–h are not income data. They are net financial wealth as a share of total wealth within wealth bands, used as an upper-side proxy for liquid assets.

[Repo facts; model-specs/inputs.md, I-D9a–n and its B1 gaps; main a9b0e70. The numbers above are copied from the register.]

The current approximation therefore has two distinct weaknesses: the conditional income means are derived rather than observed, and the income/wealth marginals come from different reference periods (GB wealth 2020–22 and UK income FYE 2024). The existing ±20% range is a judgement allowance, not a confidence interval. It does not demonstrably cover missing top-tail households or the possibility that the joint relationship differs from the interpolation.

The model's use case is not just a descriptive correlation. The joint table would support:
1. mean and distribution of gross household income within each wealth decile, for the household tax-burden and net-effective-rate calculations;
2. income distribution conditional on wealth for income-based offsets and household-level comparisons;
3. the cross-classification needed to assess how the political bloc's wealth position overlaps with income position;
4. a defensible link between wealth-band households and income-decile incidence assumptions.

A 10-by-10 table should therefore report weighted household counts and income sums in each cell, not just average wealth by income decile or a single correlation coefficient. At minimum, derive conditional mean income by wealth decile and conditional mean wealth by income decile, plus medians and cell shares. Keep household and person units distinct.

### 3. What the available evidence says about likely error

**Middle of the distribution.** DWP's 2026 Second Pensions Commission Evidence Pack, page 32, publishes a chart of total household wealth by gross-income decile from WAS Round 8. Its approximate D5 bar is about £210,000, with a clear wealth gradient across income deciles. This validates the broad positive association but does not identify the income distribution inside a wealth decile. [Approximate chart reading; DWP Evidence Pack, p.32, read 2026-12-11.]

The IFS 2023 report finds that 43% of people in the fifth income decile have less than £2,000 of financial wealth. The measure is financial wealth, not total net wealth, and the unit is people, not households. It nevertheless illustrates why an average relationship cannot be treated as a tight mapping: a substantial share of middle-income people have very little financial wealth. [Reported; IFS (2023), Figure 2.1 and accompanying text, read 2026-12-11.]

The OECD 2015 joint table is the strongest direct published evidence for the shape of the joint distribution. It shows a positive relationship with substantial off-diagonal mass, and specifically says the relationship is stronger at the tails than around the middle. This suggests that an independence assumption would be a poor representation, but it does not give a sourced numeric error band for the WDT D5 mean.

**Top wealth bands.** The top tail is a more serious problem. Advani, Bangham and Leslie (2021) combine WAS with the Sunday Times Rich List and a Pareto correction. Their adjusted estimate adds nearly £800bn (about 5% of total wealth) and moves the top 1% wealth share from 18% to 23%, and the top 10% share from 51% to 55%. These are estimates for the earlier 2016–18 period and a different wealth definition, not correction factors that can simply be applied to Round 8. [Reported/estimated by authors; Fiscal Studies 42(3–4), read 2026-12-11.]

This adjustment improves the wealth marginal, but does not establish the incomes of the missing wealthy households. It therefore cannot, by itself, repair income conditional on wealth D10 or the top 1%. Nor did I find a credible published UK joint income–wealth table that resolves the top 0.1%. The Rich List is not a substitute for household income records; do not attach top incomes to rich-list wealth without a separate method and evidence.

### 4. Microdata route and quality limits

UK Data Service Study 7215 contains WAS Waves 1–5 and Rounds 5–8, including Round 8 (April 2020 to March 2022). The Round 8 sample was 15,128 households and 32,271 individuals. The survey has linked household and person files; the household file contains property/physical wealth and derived household wealth and income variables, while the person file contains person-level financial wealth, pension wealth and income components. The user guide explains that person-level variables must be aggregated to household level before merging to the household file. Household weights are used for household-level analysis. [Reported; UKDS Study 7215 catalogue and Round 8 user guide, read 2026-12-11.]

Access to Study 7215 is through UKDS registration and the End User Licence / safeguarded data. Commercial use requires approval from the data owner or nominee. Study 6709's Secure Access route requires a DEA Research Project Application, Safe Researcher Training and DEA Accredited Researcher status; the user must be UK-based when accessing the data, and commercial use is not permitted. [Reported; UKDS Study 7215 and Study 6709 read files, read 2026-12-11.]

The Round 8 quality caveat is material:
- the overall response rate was 41%, down from 58% in Round 7 and 66% in Round 4;
- OSR suspended accredited-statistics status from Round 8 onwards after finding declining response rates and quality problems;
- ONS identifies lower precision for granular breakdowns, differential non-response among renters and very high-wealth households, telephone interviewing and a shortened questionnaire during COVID, and a funding interruption that meant no Wave 1 quotas were issued in the second year;
- Round 8 also introduced a new defined-benefit pension valuation basis, so total wealth is not directly comparable with Round 7 without adjustment.

[Reported; ONS WAS guide, OSR review and ONS quality guide, read 2026-12-11.]

These caveats do not mean the microdata should be discarded. They mean the resulting 10-by-10 table needs weighted uncertainty estimates, sensitivity to Round 7, and explicit treatment of the top tail. A larger table does not automatically mean a more accurate table.

### 5. Options, in order of cost

1. **Immediate, no new data work:** extract the OECD 2015 5-by-5 joint income–wealth table and top-decile overlap. Compare its broad pattern with the current D9 construction. This is a useful external check, but too old and too coarse to replace current D9.
2. **Retain current D9, improve its presentation:** keep the present central inputs for the 288c baseline, label them as derived, preserve the ±20% range as a judgement rather than a statistical interval, and explicitly flag D10 as a separate top-tail weakness. This avoids changing the baseline before the new evidence is understood.
3. **Build a current 10-by-10 table from Study 7215:** use Round 8 household weights and household-level gross income and total net wealth; verify variable definitions against the Round 8 derived-variable specifications. Aggregate person-level income components to household level before joining, and avoid counting a household once per adult. Produce cell counts, income sums, means, medians, standard errors or bootstrap intervals, and the two conditional distributions. Compare the derived D9a–n values with the direct conditional means.
4. **Robustness rather than false precision:** reproduce the table for Round 7 as a comparison, while handling the DB pension valuation break and any changes in definitions. Show R7 and R8 separately; do not splice them as if they were one homogeneous sample. Use the OECD 2015 table as a further historical benchmark.
5. **Top-tail extension:** assess a separate Rich List/Pareto or administrative-data adjustment. Keep this as a distinct sensitivity until a defensible way to assign income to the additional wealth is established. A wealth-only top-tail correction should not be presented as a joint-distribution correction.
6. **Synthetic matching/copula:** only use this if a necessary variable is absent from the same-household microdata. It is not the first choice for income and wealth, since WAS already observes both. Any synthetic match should preserve the observed marginals and be tested against the OECD joint table and plausible dependence bounds.

## What I could not check

I did not download or inspect the UKDS microdata, calculate a 10-by-10 table, estimate standard errors, or quantify how far the current I-D9 values differ from direct conditional means. I did not obtain the underlying data files behind the OECD published figure or verify whether a separately downloadable microdata extract is available. I did not find a current published 10-by-10 matrix or a defensible joint top-0.1% income-and-wealth correction. The exact Round 8 variable names and the treatment of household gross income need to be checked against the variable specifications before any extraction.

The repository branch is substantially behind and diverged from main: comparison at the time of writing showed inbox/openai at 774 commits ahead and 89 behind main, with merge base 1e260a2. Main was read at a9b0e70; this note is written to inbox/openai only, as required. Main has moved materially since the branch diverged.

## Suggested next step

The guru should use the OECD 2015 joint table as an immediate benchmark, then brief a controlled Study 7215 extraction: weighted Round 8 10-by-10 household income × net-wealth table, Round 7 comparison, bootstrap uncertainty, and a separately labelled top-tail sensitivity. Do not alter I-D9 or the 288c baseline until that comparison is reviewed.

## Proposed references

- Balestra, C. and Oehler, F. (2023), *Measuring the joint distribution of household income, consumption and wealth at the micro level: Methodological issues and experimental results*, OECD Papers on Well-being and Inequalities, No. 11. https://doi.org/10.1787/f9d85db6-en
- Office for National Statistics, *Wealth and Assets Survey guide* (updated 24 June 2026). https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/debt/methodologies/wealthandassetssurveyqmi
- Office for Statistics Regulation (2025), *Statistics from the Wealth and Assets Survey*, Assessment Report 396. https://osr.statisticsauthority.gov.uk/publications/statistics-from-the-wealth-and-assets-survey/
- UK Data Service, Study 7215, *Wealth and Assets Survey, Waves 1–5 and Rounds 5–8, 2006–2022*. https://datacatalogue.ukdataservice.ac.uk/studies/study/7215
- Advani, A., Bangham, G. and Leslie, J. (2021), 'The UK's wealth distribution and characteristics of high-wealth households', *Fiscal Studies*, 42(3–4), 397–430. https://doi.org/10.1111/1475-5890.12286
