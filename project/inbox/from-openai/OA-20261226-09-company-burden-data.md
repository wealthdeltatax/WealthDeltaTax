---
id: OA-20261226-09-company-burden-data
type: web-research
question: Do current corporation tax and business-rates receipts support the assumption that companies carry a burden comparable to the proposed listed-company gains levy?
in-reply-to: 520r
supersedes: none
repo-commit: db67a02
sources: https://www.gov.uk/government/statistics/corporation-tax-statistics-2015/corporation-tax-statistics-commentary-2015 (read 2026-12-26); https://questions-statements.parliament.uk/written-questions/detail/2026-11-03/40286/ (read 2026-12-26); https://www.gov.uk/government/statistics/hmrc-tax-and-nics-receipts-for-the-uk/hmrc-tax-receipts-and-national-insurance-contributions-for-the-uk-new-annual-bulletin (read 2026-12-26); https://www.gov.uk/government/statistics/national-non-domestic-rates-collected-by-councils-in-england-2024-to-2025/national-non-domestic-rates-collected-by-local-authorities-in-england-2024-to-2025 (read 2026-12-26); https://www.gov.scot/publications/scottish-local-government-finance-statistics-2024-25/pages/2--revenue-expenditure-and-income/ (read 2026-12-26); https://data.worldbank.org/indicator/CM.MKT.LCAP.CD?locations=GB (read 2026-12-26); repo: project/WDT.md §9.4 and §12; results/517c-open-items/report.md §9; model-specs/corporate-levy.md
verified: unverified
confidence: medium
status: new
---

## Answer

The equal-burden assumption is **not established by the available evidence**. The first problem is definitional: corporation tax is paid by companies on profits, business rates are paid by occupiers of non-domestic property (including some public and charitable occupiers), while the proposed levy is paid by listed companies on positive market-value gains. These are different tax bases and different populations. The available official series establish the broad scale of the existing taxes, but do not yet provide a clean ten-year comparison for the same listed-company population. They therefore cannot support an equal-burden claim without further work.

## Evidence

### What the repository currently assumes

- `project/WDT.md` §9.4 calls the corporate levy “scaled and phased in as corporation tax and business rates retire” and says the assumption that companies carry “about the same burden as today” is “not yet measured”.
- `results/517c-open-items/report.md` §9 gives a hand case for a £100m rise in a company's value: UK holders (41.2%) are credited at 4%; identified foreign holders (half of the remaining 58.8%) pay 15%; unidentified foreign holders pay 30%. The company pays £14.9m and the state keeps £13.2m. These are **model hand-case outputs**, not observed historical receipts.
- The same section reports an average levy of about 0.7% of GDP before the top-up, with no levy in a falling market year. With the top-up, 505c reached 1.1 to 1.6% of GDP in years 91 to 100. These are model results under specified assumptions, not a historical back-test.
- `model-specs/corporate-levy.md` says the model's return series is a capital total return, not an equity-price return: it includes dividends and housing. The market-cap/GDP ratio is anchored at 84.1% by default. The native-holder share and foreign-holder rates are partly judgement inputs. This is a material mismatch for a levy on listed-company market-value gains.

### Existing corporation tax: reported figures

- HMRC's 2015 Corporation Tax statistics commentary reports **£43.0bn** of net Corporation Tax receipts in 2014-15 (reported; historical release). Source: https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/744870/Corporation_Tax_Statistics_August_2015.pdf#page=8 (read 2026-12-26).
- A November 2026 parliamentary answer reports UK Corporation Tax receipts of **£90.915bn** in 2024-25 (reported; cash receipts). Source: https://questions-statements.parliament.uk/written-questions/detail/2026-11-03/40286/ (read 2026-12-26).
- The 2026 HMRC annual bulletin gives a broader “all corporate taxes” series: **£85.0bn** in 2022-23, **£94.1bn** in 2023-24 and **£97.5bn** in 2024-25 (reported). This is not pure Corporation Tax: the category includes other corporate taxes and levies. It must not be substituted for Corporation Tax without labelling. Source: https://www.gov.uk/government/statistics/hmrc-tax-and-nics-receipts-for-the-uk/hmrc-tax-receipts-and-national-insurance-contributions-for-the-uk-new-annual-bulletin (read 2026-12-26).
- The HMRC bulletin says receipts are cash-basis and that the annual statistics table contains a twenty-year series. The current downloadable table is the right source for a consistent year-by-year Corporation Tax series. I did not extract the ODS workbook in this stage. HMRC notes that recent Corporation Tax totals are subject to revision because of provisional tax-credit estimates and lags in returns.

**Do not read the endpoint comparison as real growth:** £43.0bn in 2014-15 and £90.915bn in 2024-25 are reported nominal receipts from different publication vintages. Their ratio is about 2.11 (derived), but this is not inflation-adjusted and does not isolate listed companies.

### Business rates: reported figures and coverage

- England's collected non-domestic rates were **£22.868bn** in 2014-15, **£23.177bn** in 2015-16 and **£23.914bn** in 2016-17 (reported). Source: https://assets.publishing.service.gov.uk/media/5a81f12440f0b62305b91a1e/Collection_Rate_Statistics_Release_2016-17_June_2017.pdf#page=3 (read 2026-12-26).
- The latest England outturn reports **£26.4bn** net income in 2024-25. Its table gives £35.439bn gross rates payable, £8.588bn reliefs and £26.419bn net rates yield (reported). Source: https://www.gov.uk/government/statistics/national-non-domestic-rates-collected-by-councils-in-england-2024-to-2025/national-non-domestic-rates-collected-by-local-authorities-in-england-2024-to-2025 (read 2026-12-26).
- Scotland reports **£3.146bn** of net contributable non-domestic-rates income in 2024-25 (reported). Source: https://www.gov.scot/publications/scottish-local-government-finance-statistics-2024-25/pages/2--revenue-expenditure-and-income/ (read 2026-12-26). England plus Scotland therefore gives at least **£29.565bn** (derived), but this is not a UK total: Wales and Northern Ireland are not included, and the Scottish measure is not exactly the same accounting measure as England's net rates yield.
- The 2024-25 England release explicitly says rates are paid by occupiers of non-domestic property and that the system includes reliefs, public and charitable properties, and changes in revaluations and transitional arrangements. The year-to-year series is therefore not a clean measure of the burden on companies alone.
- England's 2020-21 to 2024-25 series is available in the same release: net rates yield was £15.095bn, £20.708bn, £23.162bn, £23.659bn and £26.419bn respectively (reported). The 2020-21 pandemic relief shock is obvious; comparing only gross receipts would conceal the policy reliefs.

### Listed-company market value

- The World Bank's listed-domestic-company market-capitalisation indicator is sourced from the World Federation of Exchanges and currently runs through 2022. It reports UK market capitalisation of about **US$3.57tn in 2014**, **US$3.8tn in 2021** and **US$3.096tn in 2022** (reported). The 2021-22 fall is about **18.5%** (derived). A separate World Bank historical result gives about US$3.95tn in 2013, implying a fall of about **9.6%** from 2013 to 2014 (derived). Sources: https://data.worldbank.org/indicator/CM.MKT.LCAP.CD?locations=GB and https://chartegy.com/data/series/WB%3ACM.MKT.LCAP.CD%3AGBR (read 2026-12-26).
- This gives evidence that the levy base can contract materially and that loss years cannot be treated as ordinary positive-receipt years. It is not yet a full annual back-test: the World Bank page's series ends in 2022, values are converted to current US dollars, and changes in market capitalisation can reflect listings, delistings, issuance, buybacks and currency movements as well as price returns.
- The UK market-cap series should be obtained in GBP, with the same financial-year boundaries as the receipts series, before calculating the historical levy. A price-return series is preferable to a total-return series because dividends are not themselves a rise in market capitalisation.

### What the first-stage comparison can and cannot say

The evidence supports three limited conclusions:

1. Existing Corporation Tax is a large, recurring receipts stream, while business rates are also material but have a broader non-domestic-occupier base than companies alone.
2. A listed-company gains levy is structurally more volatile: it raises nothing in a falling market under the current rule. Its receipts also depend heavily on the foreign-holder attribution and rate assumptions.
3. The current model's use of a capital total-return proxy is not adequate evidence for the historical yield of a market-cap gains levy. It risks counting dividends and non-listed capital returns as if they were listed-equity price gains.

It does **not** yet establish whether the levy is larger or smaller than the current company burden over a full cycle. The missing comparable time series and the different taxpayer populations prevent that conclusion.

## What I could not check

- I did not extract the HMRC ODS workbook, the World Bank downloadable annual observations, or the full annual business-rates tables for 2017-18 to 2019-20. The numbers above are selected reported observations, not a completed ten-year annual panel.
- I did not obtain a complete UK-wide business-rates series (England, Scotland, Wales and Northern Ireland) on a harmonised accounting basis.
- No source located in this stage splits Corporation Tax receipts between listed and unlisted companies or business-rates receipts between listed-company occupiers and other occupiers.
- The World Bank/WFE market-cap series ends in 2022 on the page inspected; I did not obtain a consistent GBP market-cap series through 2024-25.
- The 517c figures are read from the repository report; I did not recompute the hand cases or model runs.

## Suggested next step

For a defensible S1 table, extract the HMRC annual statistics workbook and the full MHCLG/Devolved Administrations business-rates series; obtain annual GBP market capitalisation (or a UK listed-equity price-return series) for matching financial years; then calculate the levy under the 517c tranche assumptions with zero receipts in negative years. Keep separate columns for (a) legal company cash paid, (b) credits to UK holders, and (c) net receipts retained by the state. Do not label the result “equal burden” until the same listed-company population and the incidence question are separately addressed.

### Proposed references for the project bibliography

- HMRC, *Corporation Tax Statistics 2015*, August 2015.
- HMRC, *Tax receipts and National Insurance contributions for the UK*, annual bulletin and accompanying statistics table, updated 22 December 2026.
- MHCLG, *National non-domestic rates collected by local authorities in England 2024 to 2025*, updated 27 January 2026.
- Scottish Government, *Scottish Local Government Finance Statistics 2024-25*, revenue expenditure and income, 2026.
- World Bank / World Federation of Exchanges, World Development Indicators, *Market capitalization of listed domestic companies (current US$)*.
