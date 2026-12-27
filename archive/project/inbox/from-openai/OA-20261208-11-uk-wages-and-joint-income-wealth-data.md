---
id: OA-20261208-11
type: web-research
question: What UK annual wage series can be aligned to JST, and what published or accessible data provide a joint household income–net wealth distribution?
in-reply-to: 332r
supersedes: none
repo-commit: b72f6b7
sources: Bank of England, A millennium of macroeconomic data for the UK v3.1 (updated to 2016), https://www.bankofengland.co.uk/statistics/research-datasets, read 2026-12-08; Thomas & Dimsdale (2017), A Millennium of Macroeconomic Data for the UK, https://www.bankofengland.co.uk/-/media/boe/files/statistics/research-datasets/a-millennium-of-macroeconomic-data-for-the-uk.xlsx, read 2026-12-08; EV Research, UK average weekly earnings series and metadata, https://evresearch.co.uk/v1/composite/wages.json, read 2026-12-08; ONS, Average Weekly Earnings time series and methodology, https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/averageweeklyearningsearn02, read 2026-12-08; ONS, Household total wealth in Great Britain: April 2020 to March 2022, https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/totalwealthingreatbritain/april2020tomarch2022, read 2026-12-08; ONS, Total Wealth: Wealth in Great Britain dataset (updated 3 Dec 2026), https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/totalwealthwealthingreatbritain, read 2026-12-08; ONS, Wealth and Assets Survey guide (updated 24 Jun 2026), https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/debt/methodologies/wealthandassetssurveyqmi, read 2026-12-08; UK Data Service, Study 7215, Wealth and Assets Survey Waves 1–5 and Rounds 5–8, https://datacatalogue.ukdataservice.ac.uk/studies/study/7215, read 2026-12-08; UK Data Service, Study 6709, WAS Secure Access, https://doc.ukdataservice.ac.uk/doc/6709/read6709.htm, read 2026-12-08; Resolution Foundation, Wealth on the eve of a crisis (Jan 2022), https://www.resolutionfoundation.org/app/uploads/2022/01/Wealth-on-the-eve-of-a-crisis.pdf, read 2026-12-08; IFS, Characteristics and consequences of families with low levels of financial wealth (Jun 2023), https://ifs.org.uk/publications/characteristics-and-consequences-families-low-levels-financial-wealth, read 2026-12-08; DWP, Second Pensions Commission Evidence Pack (2026), https://assets.publishing.service.gov.uk/media/6a2bd5f61f6fa5c3377e5e51/second-pensions-commission-report-evidence-pack.pdf, read 2026-12-08, p.32; OECD, Handbook on Distributional Results on Income, Consumption and Saving, https://www.oecd.org/en/publications/oecd-handbook-on-the-compilation-of-household-distributional-results-on-income-consumption-and-saving-in-line-with-national-accounts-totals_5a3b9119-en/full-report/component-4.html, read 2026-12-08; repo: project/briefs/open/332r-uk-wage-series-and-a-joint-income-and-wealth-distribution.md; model-specs/inputs.md (I-D9a–h); data/rates/totalwealthtables.xlsx; results/314c-gdp-draws/report.md; results/305c-stylised-households/report.md (main b72f6b7)
verified: unverified
confidence: medium
status: new
---

## Answer

Two parts of this request have different answers:

1. **Wages:** a long annual nominal earnings series exists in the Bank of England's *A millennium of macroeconomic data for the UK*, version 3.1, updated to 2016. It can be deflated and aligned with JST over the common period (1896–2016). ONS Average Weekly Earnings can extend the series to 2019, but the transition is not a clean continuation and must be treated as a break or sensitivity splice. A wage/GDP/asset-return correlation can be estimated once the raw series are downloaded and harmonised; I have not calculated the correlations in this note because the BoE spreadsheet was not accessible for local extraction in this session.
2. **Joint income–wealth distribution:** no complete published UK 10×10 household income-decile × net-wealth-decile matrix was found. The ONS Round 8 tables, DWP, Resolution Foundation and IFS provide useful one-way or partial cross-tabs, but not the full joint distribution. The best route is the WAS Round 8 household and person microdata, available through UK Data Service Study 7215 (End User/Safeguarded) or Study 6709 (Secure Access). The proposed 10×10 matrix and access route are specified below.

The current I-D9a–d model inputs are already a **derived approximation**, not a direct observation of income by wealth decile. They combine ONS Table 2.6's wealth distribution within gross-income deciles with a separate income-decile shape anchored to S9 quintile means. The model's ±20% range is explicitly compensating for what the published table cannot identify.

## 1. Annual UK wage series for JST

### 1.1 Best long-run source

The Bank of England's *A millennium of macroeconomic data for the UK*, version 3.1, is the best available long-run source. The Bank says the dataset covers a wide range of UK macroeconomic and financial variables and is updated to **2016**. It includes historical average-earnings data. [Reported; Bank of England Research Datasets page; read 2026-12-08.]

The wage series metadata describes the historical measure as **nominal average weekly earnings per person**, not adjusted for inflation. It is a historical aggregate series compiled from the Bank of England's Millennium database and related sources. [Reported; EV Research composite metadata, which credits Thomas and Dimsdale (2017), FRED and ONS; read 2026-12-08.]

For the JST comparison:
- retain the annual nominal earnings observations from 1896 to 2016;
- deflate with a consistent UK consumer-price index from the Millennium dataset (CPI/RPI sensitivity if both are available);
- construct a real wage index and annual log growth;
- align with JST annual real GDP growth and the relevant real asset-return series over the common sample.

This provides a usable **1896–2016** common period, subject to checking missing observations and the precise earnings-series definition in the workbook.

### 1.2 Extending to 2019

ONS Average Weekly Earnings (AWE) provides a modern whole-economy earnings series at monthly frequency. Annual averages can be calculated for 2017–2019 and deflated with the same price index. However, the historical and modern series should not be assumed to join seamlessly.

The EV Research composite wage series explicitly warns that its historical annual series and the modern ONS AWE series are not a continuation: where they overlap they differ by an average of **9.0%**, and by up to **50.4% in 1921**. The modern series is spliced from February 2017, but the splice is not proof of comparability. [Reported; EV Research wage-series metadata; read 2026-12-08.]

Recommended treatment:
- **Primary correlation sample:** 1896–2016, using the Bank of England historical annual series only.
- **Extended sensitivity:** 1896–2019, adding ONS AWE from 2017 after a documented bridge; show results both with and without the bridge.
- Do not silently level-splice the series or interpret the 2017 transition as a genuine wage-growth event.
- Use annual log changes, not wage levels, for correlations with GDP growth and asset returns. Level correlations would be dominated by common long-run trends.

### 1.3 What the correlation would and would not show

The following correlations can be estimated on the common annual sample:
- real wage growth versus JST real GDP growth;
- real wage growth versus real equity returns;
- real wage growth versus real housing returns;
- real wage growth versus real bond/bill returns;
- optionally, wage growth against one- and two-year leads/lags of returns.

Report Pearson and Spearman correlations, sample size, confidence intervals and structural-break sensitivities. The main break periods should be marked: First World War, interwar years, Second World War, post-war reconstruction, 1970s inflation, 2008–09 crisis and the 2020 pandemic.

The wage series is an **average earnings measure**, not household disposable income. It excludes or inadequately captures:
- self-employment income;
- investment and property income;
- pensions and benefits;
- household composition and multiple earners;
- distributional changes within the workforce.

It is therefore suitable for testing the relationship between labour earnings and aggregate GDP/asset returns. It is not a substitute for the household income–wealth joint distribution required by the WDT household model.

### 1.4 Correlation result

No correlation coefficients are reported here. The Bank of England workbook could not be extracted locally during this research pass, and the modern AWE splice needs to be treated carefully. It would be misleading to invent coefficients from a chart or to calculate them from a non-comparable splice.

The data source and method are identified, so this is a tractable follow-up calculation rather than a missing-data problem.

## 2. Published UK evidence on income and wealth together

### 2.1 ONS WAS Round 8

The ONS Wealth and Assets Survey Round 8 covers **April 2020 to March 2022** and has an achieved sample of **15,100 households**. It measures:
- net property wealth;
- net financial wealth;
- physical wealth;
- private pension wealth;
- household and individual characteristics;
- high-level household income.

The ONS says household income has been collected since 2010, but its income measure is primarily intended as a classificatory variable for wealth analysis, rather than a fully detailed continuous disposable-income measure. [Reported; ONS Wealth and Assets Survey guide, updated 24 Jun 2026; read 2026-12-08.]

The current WDT data workbook's Table 2.6 provides wealth percentiles within gross-household-income deciles. This is useful for estimating **wealth conditional on income decile**, but it does not reveal the full 10×10 distribution of wealth decile by income decile. In particular, it does not identify the distribution of income within each wealth decile without additional assumptions.

The ONS Round 8 release gives useful aggregate context:
- median household wealth: **£293,700**;
- top wealth decile threshold: **£1,200,500**;
- bottom wealth decile threshold: **£16,500**;
- total wealth composition: net property 40%, private pensions 35%, net financial 14%, physical 10%. [Reported; ONS Household total wealth in Great Britain, 24 Jan 2025; read 2026-12-08.]

The ONS release's Table 2.6 is not a complete joint decile matrix. The published material does not provide the 100 cells needed to calculate both income-by-wealth and wealth-by-income distributions.

### 2.2 DWP Second Pensions Commission Evidence Pack (2026)

The DWP's Second Pensions Commission Evidence Pack, page 32, contains a chart titled **Household wealth by income decile**, using WAS Round 8. It displays the composition of household wealth by income decile (pension, property, physical and financial). The approximate total bar heights read from the chart are:

| Gross/household income decile | Approximate household wealth |
|---|---:|
| D1 | £10,000 |
| D2 | £20,000 |
| D3 | £55,000 |
| D4 | £130,000 |
| D5 | £210,000 |
| D6 | £320,000 |
| D7 | £450,000 |
| D8 | £600,000 |
| D9 | £880,000 |
| D10 | £1,550,000 |

[Approximate values read from the chart; DWP Second Pensions Commission Evidence Pack 2026, p.32; read 2026-12-08.]

This is a helpful new independent cross-check of the positive relationship between income and wealth. It is a one-way table of wealth by income decile, not a 10×10 joint distribution. The exact underlying table should be requested from DWP or reconstructed from WAS microdata rather than treating chart-read heights as precise cell values.

### 2.3 Resolution Foundation

The Resolution Foundation's *Wealth on the eve of a crisis* (January 2022), Figure 4, reports **median household wealth by equivalised net regular household income decile**, before housing costs, for 2010–12 and 2018–20. It shows a clear gradient: median wealth rises from roughly £100,000 in the lowest income decile to just over £1m in the highest decile in 2018–20. [Reported; RF, Figure 4, pp.17–18; read 2026-12-08.]

This is a useful published wealth-by-income table and uses net regular income rather than the gross-income classification used in the current WDT derivation. It is still a one-way conditional median, not a joint matrix, and its latest data period is 2018–20.

The Resolution Foundation's later *Before the fall* report uses WAS 2020–22 and reports wealth by wealth decile, age and income groups, but it does not publish the complete household income-decile × wealth-decile matrix required here. [Reported; RF, Before the fall, 2025; read 2026-12-08.]

### 2.4 Institute for Fiscal Studies

The IFS report *Characteristics and consequences of families with low levels of financial wealth* (June 2023), Figure 2.1, gives a useful partial cross-tab:
- **70%** of people in the lowest income decile had less than £2,000 of financial wealth;
- **9%** of people in the highest income decile had less than £2,000.

It also reports that **43%** of people in the fifth income decile had less than £2,000 in financial wealth. [Reported; IFS, June 2023, Figure 2.1 and accompanying text; read 2026-12-08.]

This is a direct conditional relationship between income decile and a low-financial-wealth threshold, but it is not total net wealth and does not provide a complete wealth-decile distribution.

### 2.5 ONS and national-accounts distributional products

The ONS publishes wealth by wealth percentile/decile and household characteristics, but I did not find an official UK 10×10 income–wealth joint table. Its distributional wealth products are primarily one-dimensional wealth distributions or cross-tabs by age, tenure and income group.

The OECD's distributional national-accounts programme is developing methods to produce regular household distributional information, including wealth. Its 2024 handbook describes the expert group's work towards distributional wealth results at decile level. The recent ECB/Eurosystem work demonstrates a joint income–wealth distribution methodology for the euro area, but it is not a UK dataset. [Reported; OECD Handbook and ECB/Eurosystem 2025–26 work; read 2026-12-08.]

### 2.6 HMRC administrative data

HMRC has detailed administrative data on taxable income from PAYE and Self Assessment, and it supplies a wealth index used to oversample high-wealth addresses in WAS. But no public HMRC table was found that links household net wealth deciles to household income deciles.

The ONS Administrative Based Income Statistics (ABIS) combine PAYE, Self Assessment and benefit data and publish income percentiles by individual or occupied address for England and Wales. They do not contain a matched household net-wealth measure, and users cannot access ABIS microdata. [Reported; ONS Guide to sources of earnings and income, updated 2026; read 2026-12-08.]

HMRC data could improve the top-tail income measurement if linked to WAS inside the Secure Research Service under a separately approved project. This would require data-owner approval and a lawful research purpose; it is not a public download.

## 3. Best route: build the 10×10 joint distribution from WAS microdata

### 3.1 Dataset and access

The most direct source is:

- **UK Data Service Study 7215:** *Wealth and Assets Survey, Waves 1–5 and Rounds 5–8, 2006–2022*, 20th edition, May/June 2026.
- DOI: **10.5255/UKDA-SN-7215-20**.
- Contains household and person files, derived household/person wealth and income variables, and Round 8 documentation.
- Access: UK Data Service registration and End User Licence (EUL) or Safeguarded access. Commercial use requires approval from the data owner or nominee. [Reported; UKDS Study 7215 catalogue and Read file; read 2026-12-08.]

For more detailed, less anonymised access:
- **UK Data Service Study 6709:** WAS Secure Access.
- Requires a DEA Research Project Application, Safe Researcher Training and DEA Accredited Researcher status.
- The researcher must be UK-based when accessing the data; commercial use is not permitted. [Reported; UKDS Study 6709 Read file; read 2026-12-08.]

The ONS guide confirms that WAS microdata are available through the UK Data Service and the Secure Research Service. It also provides the ONS contact address **wealth.and.assets.survey@ons.gov.uk** for questions about the data and bespoke tables. [Reported; ONS WAS guide; read 2026-12-08.]

### 3.2 The exact table to produce

Build a weighted 10×10 table for Great Britain, Round 8 (April 2020–March 2022):

- **Rows:** household total net wealth deciles D1–D10.
- **Columns:** equivalised household gross-income deciles D1–D10.
- **Cell values:** weighted household count, share of all households, mean and median net wealth, mean and median gross household income, share of aggregate net wealth and share of aggregate gross income.

Then publish the same cells in both normalisations:
1. (P(\text{wealth decile}\mid\text{income decile})): each income-decile column sums to 100%.
2. (P(\text{income decile}\mid\text{wealth decile})): each wealth-decile row sums to 100%.

This provides the two conditional distributions needed by the model. The same 100 cells can also be used to calculate the mean income of each wealth decile and mean wealth of each income decile without interpolating between unrelated marginals.

Recommended additional cuts:
- wealth including and excluding private pension wealth;
- net financial wealth separately;
- household reference person age group;
- employment status and retirement status;
- owner-occupier/renter;
- household size and equivalisation;
- top 1% and top 0.1% sensitivity, where the survey can support it.

For the WDT tax base, household-level totals should be supplemented by individual ownership/wealth information where possible. Simply dividing joint household wealth equally between adults would be a modelling assumption, not an observed allocation.

### 3.3 Weighting and definitions

Use the Round 8 cross-sectional household weight, not unweighted decile counts. The decile cut-offs should be calculated from the same weighted Round 8 sample and the same income definition used in the matrix.

The first version should use:
- gross household income (the closest match to the current I-D9 inputs);
- total household net wealth (property + financial + physical + private pension wealth, net of liabilities);
- equivalised gross income as a sensitivity;
- wealth excluding private pension wealth as a sensitivity.

A second version using disposable income would require more complete tax and benefit data than the high-level WAS income classification. If HMRC administrative data cannot be linked, do not label gross income as disposable income.

The output should report standard errors or confidence intervals for cell estimates. A 15,100-household sample spread over 100 cells averages only about 150 observations per cell before weighting and non-response, with far fewer in some tails. Do not overinterpret individual cells without uncertainty measures.

### 3.4 Quality caveats

Round 8 is the best available joint source, but it has serious limitations:
- its collection was telephone-only during the Covid period;
- response rate fell to **43%** in Round 8 and **29%** in Round 9;
- accredited official-statistics status was suspended from Round 8 in June 2025 because of concerns about granular estimates and falling response rates;
- renters were underrepresented and outright owners overrepresented, requiring additional tenure weighting;
- London estimates are particularly uncertain;
- very wealthy households may still be underrepresented despite HMRC-based oversampling;
- the new defined-benefit pension valuation methodology creates a break with earlier rounds;
- 665 variables required some imputation in Round 8, although most had under 10% imputed;
- the ONS corrected a small number of pension categorisation and valuation cases on 3 December 2026, affecting Rounds 7 and 8.

[Reported; ONS Household Total Wealth release, ONS WAS guide and ONS Total Wealth dataset notices; read 2026-12-08.]

The matrix should therefore be treated as the best available survey estimate, not a definitive census of UK household wealth and income. The top 1%/0.1% should be triangulated with HMRC/administrative data or external wealth-distribution estimates.

## 4. What this means for current I-D9a–h

The current inputs are:

| Input | Current central | What it represents |
|---|---:|---|
| I-D9a | £50,300/year | Mean gross household income, wealth D4–D5 |
| I-D9b | £63,000/year | Mean gross household income, wealth D6–D7 |
| I-D9c | £71,500/year | Mean gross household income, wealth D8–D9 |
| I-D9d | £71,400/year | Mean gross household income, wealth D10; top-tail estimate is weak |
| I-D9e | 6.6% | Net financial wealth as share of total wealth, wealth D4–D5 |
| I-D9f | 9.3% | Same, wealth D6–D7 |
| I-D9g | 12.8% | Same, wealth D8–D9 |
| I-D9h | 19.3% | Same, wealth D10 |

[Reported; model-specs/inputs.md, I-D9a–h; main b72f6b7.]

I-D9a–d are derived by combining ONS Table 2.6 with a separate income-decile shape anchored to S9 quintile means. The model records that interpolation scenarios move the central by only 1.5%, but uses a ±20% range to cover the inability to identify gross versus disposable income and the survey linkage. I-D9d is especially weak because the income anchor's top decile mean is only £155,000 and does not capture the very rich. [Reported; model-specs/inputs.md, I-D9a–d; main b72f6b7.]

I-D9e–h are direct wealth-component shares from ONS Tables 2.2 and 5.12 across Rounds 6–8. They are **net financial wealth**, not immediately liquid wealth. The Round 8 top wealth decile holds around £1.067tn of the £1.915tn net financial total, but a substantial part of total household wealth is pensions and property. [Reported; model-specs/inputs.md, I-D9e–h; main b72f6b7.]

The current approach is a defensible provisional approximation, but it is not a full joint distribution. In particular, it cannot identify:
- the fraction of top-wealth households in each income decile;
- the fraction of high-income households with low net wealth;
- the share of wealth decile D10 that is in the top income decile;
- the distribution of income within each wealth decile;
- the top-tail income distribution among very wealthy households.

## 5. Recommendation

The next data step should be a WAS Round 8 10×10 joint distribution from Study 7215, with a top-tail sensitivity if access permits. Before that, ask ONS whether it can supply or confirm a bespoke weighted cross-tab from Round 8 using:
- total net wealth decile;
- gross household income decile;
- weighted household count and share;
- mean/median wealth and income;
- wealth and income shares;
- standard errors.

If the bespoke table is not available, apply for Study 7215 EUL/Safeguarded microdata and build the matrix directly. If WDT requires the very top tail or more detailed tax income, apply for Study 6709/SRS or seek a linked-data project with HMRC/ONS, subject to the access conditions.

For wages, download the Bank of England Millennium spreadsheet, deflate the annual earnings series consistently, and calculate the JST correlations over 1896–2016. Extend to 2019 only as a separate AWE-bridge sensitivity. Do not use the wage correlation as a substitute for the joint household distribution.

## What I could not check

1. The Bank of England Millennium spreadsheet could not be extracted locally in this pass, so no wage-growth/GDP/asset-return correlation coefficients are reported.
2. The exact annual missing-value pattern and series definition for the historical earnings column need checking in the workbook before using it as a 1896–2016 continuous series.
3. No complete public UK 10×10 household income-decile × net-wealth-decile matrix was found.
4. The DWP 2026 evidence-pack chart provides wealth by income decile, but exact underlying cell values were not available in the PDF chart; chart-read values are approximate.
5. The ONS Round 8 income variables are high-level and intended primarily for classification; a fully detailed disposable-income measure may require administrative linkage.
6. No HMRC public data table links the household net-wealth distribution to household income deciles.
7. No full top 1%/0.1% joint distribution was found; WAS may underrepresent very high wealth even with oversampling.

## Suggested next step

The guru should retain I-D9a–h as provisional, with the current ±20% uncertainty on I-D9a–d, and request a WAS Round 8 10×10 joint table or obtain Study 7215 microdata. The wage series can be added independently: BoE Millennium annual earnings to 2016, deflated and aligned to JST, with ONS AWE 2017–19 shown as a separate splice sensitivity.
