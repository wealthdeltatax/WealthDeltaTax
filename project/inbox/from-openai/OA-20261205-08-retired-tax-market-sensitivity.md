---
id: OA-20261205-08
type: web-research
question: How have receipts from the six retired tax groups moved with UK asset prices and downturns, and what can be said about their incremental market risk?
in-reply-to: 289r
supersedes: none
repo-commit: dd46c4a
sources: ONS GDP YBHA (https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/ybha; read 2026-12-05); ONS council tax NMHM (https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/nmhm/bb; read 2026-12-05); ONS business rates CUKY (https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/cuky; read 2026-12-05); ONS stamp duty shares BKST (https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/bkst; read 2026-12-05); ONS stamp duty land/property MM9F (https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/mm9f/pusf; read 2026-12-05); ONS UK HPI annual bulletin (https://www.ons.gov.uk/economy/inflationandpriceindices/bulletins/housepriceindex/latest; read 2026-12-05); HMRC annual tax receipts bulletin (https://www.gov.uk/government/statistics/hmrc-tax-and-nics-receipts-for-the-uk/hmrc-tax-receipts-and-national-insurance-contributions-for-the-uk-new-annual-bulletin; read 2026-12-05); HMRC annual stamp tax statistics (https://www.gov.uk/government/statistics/uk-stamp-tax-statistics; read 2026-12-05); OBR EFO March 2026 (https://obr.uk/efo/economic-and-fiscal-outlook-march-2026/; read 2026-12-05); MHCLG Local Government Financial Statistics England No.36 (https://assets.publishing.service.gov.uk/media/6a3e22f6da47783d87723b65/Local_Government_Financial_Statistics_England_No.36_2026.pdf; read 2026-12-05); State Integrity transcriptions of HMRC receipt series (CGT, IHT, SDLT, share stamp, CT; read 2026-12-05); UK Parliament PAC Second Report (https://publications.parliament.uk/pa/cm200910/cmselect/cmpubacc/97/9708.htm; read 2026-12-05); repo: model-specs/inputs.md rows I-D7b and I-T3h to I-T3n; data/rates/Revenue composition spreadsheet.xlsx (main dd46c4a)
verified: read-only
confidence: medium
status: new
---

## Answer

The evidence supports a **large difference in market exposure across the retired taxes**. CGT, property stamp duties and stamp taxes on shares are visibly cyclical and/or directly tied to gains, property transactions and securities turnover. IHT is asset-value-sensitive, but its receipts are filtered through deaths, estate composition, thresholds, reliefs and payment timing. Corporation Tax is profit-sensitive and falls in recessions, but equity prices are only an indirect proxy for its base. Council tax is close to insensitive to current market prices. Business rates have a lagged property-rental-value link, but recent receipts are dominated by relief and valuation policy.

**The requested regression slopes with confidence intervals are not reported here.** The source series have different accounting bases, periods and tax-year/calendar-year timing; there are large, overlapping policy and behavioural breaks; and the held IFS workbook could not be opened as data in this session. A slope from a raw regression would be a descriptive co-movement, not an asset-price elasticity. The best published quantitative sensitivity is the OBR's 2026 CGT analysis: a 1% equity-price increase is estimated to raise CGT liabilities on financial assets by 2.7% (a gearing effect), not 2.7% of all CGT receipts.

## 1. Coverage and data construction

- **HMRC taxes:** HMRC's annual receipts release provides a 20-year cash-receipts series, 2006-07 to 2025-26, and receipts as a share of GDP. The latest year is provisional. The bulletin explains that the figures are cash receipts, not liabilities, and that recent CT totals are subject to revision. [Reported; HMRC annual bulletin, About this release, read 2026-12-05.] https://www.gov.uk/government/statistics/hmrc-tax-and-nics-receipts-for-the-uk/hmrc-tax-receipts-and-national-insurance-contributions-for-the-uk-new-annual-bulletin
- **Longer calendar-year series:** ONS publishes annual current-receipt series from 2000 for stamp duty on shares (BKST), stamp duty on land and property (MM9F), council tax (NMHM), business rates (CUKY), GDP (YBHA), and Corporation Tax (ACCD, whose accessible series excerpt runs through 2013). These are national-accounts/current-receipt series, not necessarily the same cash basis as HMRC's fiscal-year tables. [Reported; ONS time-series pages, read 2026-12-05.]
- **Real terms:** the underlying annual values are nominal cash/current-price values. A consistent real series would deflate each receipt by the GDP deflator; receipts/GDP would divide by same-period current-price GDP. I did not perform those full 2000-to-latest transformations here. Do not treat the nominal downturn percentages below as real-terms falls.
- **Timing:** HMRC fiscal years (April-March) and ONS calendar years (January-December) are not spliced into one regression. Stamp duty on shares and property have ONS calendar-year series; HMRC's other heads are cited on fiscal-year basis. The UK property tax geography changes from April 2015 (Scotland) and April 2018 (Wales) because devolved land transaction taxes replace SDLT there. [Reported; HMRC stamp-tax commentary §1, read 2026-12-05.]

## 2. Receipt movements in downturn windows

All percentage changes in this section are **nominal cash/current-price changes**, reported by the cited series or derived from the adjacent reported receipts. They are not real-terms changes.

| Tax head | 2008-10 movement | 2020-21 movement | 2022-24 movement | What the series says |
|---|---:|---:|---:|---|
| Capital Gains Tax | 2009-10: **-68.3%** after +49.1% in 2008-09 | 2020-21: **+13.3%** | +10.9% in 2022-23; **-14.4%** in 2023-24 | Very volatile; cash timing, realisations and policy responses complicate the link to same-year prices |
| Inheritance Tax | 2008-09: **-25.8%**; 2009-10: **-16.0%** | 2020-21: **+4.0%** | +17.1% in 2022-23; +5.8% in 2023-24 | Asset values matter, but not in a one-for-one annual way |
| Stamp Duty Land Tax / property transaction taxes | 2008-09: **-51.8%** | 2020-21: **-25.3%**; 2021-22 then +62.6% | +8.9% in 2022-23; **-24.4%** in 2023-24 | Strong property-market and transaction-volume exposure; policy holidays and thresholds dominate some years |
| Stamp duty on shares | 2008-09: **-23.1%**; 2009-10: **-5.8%** | 2020-21: **+1.6%** | **-13.4%** in 2022-23; **-15.4%** in 2023-24 | Equity-market activity exposure, but turnover and transaction volume matter alongside prices |
| Corporation Tax | 2008-09: **-6.6%**; 2009-10: **-16.6%** | 2020-21: **-18.0%** | +22.2% in 2022-23; +10.0% in 2023-24 | Profits are cyclical; tax-rate changes, energy profits and payment timing also matter |
| Council tax | ONS current receipts: +2.7% in 2009 vs 2008 | +5.6% in 2021 vs 2020 | +5.3% in 2022; +5.8% in 2023 | No visible nominal downturn fall in this series; mostly driven by bills, dwelling count and collection |
| Business rates | ONS current receipts: +2.9% in 2009 vs 2008 | **-37.8%** in 2020 vs 2019 | +23.3% in 2022; +1.9% in 2023 | The 2020 collapse is relief-driven, not a clean market-price response |

Sources and flags:
- CGT, IHT, SDLT, share stamp and CT changes: **reported** HMRC cash-receipt series, transcribed from the HMRC annual statistics table; the full series and annual changes are reproduced at State Integrity, with source link back to HMRC. Read 2026-12-05. CGT: https://stateintegrity.org.uk/tax/capital-gains-tax ; IHT: https://stateintegrity.org.uk/tax/inheritance-tax ; SDLT: https://stateintegrity.org.uk/tax/stamp-duty-land-tax ; shares: https://stateintegrity.org.uk/tax/stamp-duty-on-shares ; CT: https://stateintegrity.org.uk/tax/corporation-tax
- Council tax and business rates: **reported** ONS annual current-receipt series NMHM and CUKY; percentage changes **derived** from the annual values. Read 2026-12-05. https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/nmhm/bb ; https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/cuky
- The 2008-09 SDLT fall: the Public Accounts Committee attributed £3.5bn of the £5.1bn fall to fewer transactions, £1.3bn to lower property values and £0.3bn to policy changes. [Reported; PAC Second Report, §4, para 17, read 2026-12-05.] This is a useful decomposition: roughly 69% transaction count, 25% property values and 6% policy, **derived** from the reported components. https://publications.parliament.uk/pa/cm200910/cmselect/cmpubacc/97/9708.htm
- The 2020 business-rates fall: MHCLG says the reduction in 2020-21 was largely due to additional COVID-19 business-rates relief, estimated by local authorities to cost around £11.1bn. [Reported; Local Government Financial Statistics England No.36, §2.6.3, read 2026-12-05.] This must not be used as an estimate of market-price elasticity. https://assets.publishing.service.gov.uk/media/6a3e22f6da47783d87723b65/Local_Government_Financial_Statistics_England_No.36_2026.pdf
- The 2008-09 housing price shock: UK HPI annual changes were -4.3% in 2008 and -8.6% in 2009. [Reported; HM Land Registry/ONS UK HPI annual review, 2006-16 table, read 2026-12-05.] https://www.gov.uk/government/news/uk-house-price-index-hpi-annual-review-2016
- FTSE All-Share price-index returns (excluding dividends) were -32.8% in 2008, +25.0% in 2009, -12.5% in 2020, -3.2% in 2022 and +3.9% in 2023. [Reported; secondary historical index table, read 2026-12-05.] https://www.1stock1.com/1stock1_2593.htm. FTSE Russell confirms the index's historical series begins in 1984, but the full data were not retrieved from FTSE in this pass. https://research.ftserussell.com/Analytics/FactSheets/temp/76253f44-6879-4e0a-b424-f0434d57b1db.pdf

## 3. Asset-price sensitivity: what can and cannot be estimated

| Tax head | Estimated share of receipts with an asset-price link (low / central / high) | Slope and interval | Assessment |
|---|---:|---|---|
| CGT | **60 / 80 / 100%** [estimated] | No like-for-like regression estimated. OBR's published financial-asset liability elasticity is **2.7% CGT liabilities per 1% equity-price growth** [reported], not a receipts/GDP regression slope or all-CGT elasticity. | Strongest direct asset-price channel. OBR says equity prices materially alter CGT receipts; its 2026 forecast attributes around £3.7bn annual average additional CGT receipts to higher equity prices, reaching £5bn in 2030-31. |
| IHT | **20 / 40 / 60%** [estimated] | Not estimated: no matched annual series of estate asset values, taxable estates, deaths, reliefs and receipts on a consistent basis. | The tax is charged on estate values, but receipts are lumpy and lagged; thresholds, residence nil-rate band, transferable nil-rate band and estate composition confound the relationship. |
| Property stamp duties | **60 / 80 / 100%** [estimated] | Not estimated: price-only slope would omit transaction counts, tax thresholds, buyer mix, reliefs and devolved-tax coverage. | The 2008-09 decomposition shows transaction volume was the largest component of the fall, not property prices alone. |
| Stamp taxes on shares | **40 / 70 / 90%** [estimated] | Not estimated: the 0.5% tax is on share transactions; the price index omits turnover, issuance, buybacks, market mix and transaction timing. | Market-linked, but not a pure price tax. The 2020-21 rise despite a negative calendar-year FTSE price return is a warning against using a simple price-only slope. |
| Corporation Tax | **5 / 15 / 30%** [estimated] | Not estimated: corporate profits, energy prices, tax rates, instalment timing and losses are not controlled for in a simple equity-price regression. | Indirect link. The 2008-10 and 2020 falls are evidence of cyclical profit exposure, not evidence that market-cap prices mechanically determine CT receipts. |
| Council tax | **0 / 2 / 5%** [estimated] | Not estimated; expected close to zero in the short run. | Council tax is based on property bands and locally set charges, not annual house-price appreciation. The ONS current-receipt series rises through 2008-09 and 2020. |
| Business rates | **5 / 10 / 20%** [estimated] | Not estimated: rental values enter rateable values through periodic revaluations, while multipliers, reliefs and retention arrangements also affect receipts. | Lagged property-market exposure, not contemporaneous house-price beta. The 2020 fall is mainly policy relief, and the ONS series does not isolate a pure revaluation effect. |

The low/central/high figures in the second column are **judgement ranges**, not published estimates or regression results. They express a rough share of receipts with a plausible direct or indirect asset-price channel. They should not be used as model coefficients without a separate measurement exercise. Confidence: low for all seven rows.

### The strongest external quantitative result: CGT

The OBR's March 2026 EFO, Box 3.1, says a 1% rise in equity prices results in 2.7% growth in CGT liabilities on financial assets. It estimates higher equity prices add around £3.7bn a year on average to CGT receipts over the forecast, reaching £5bn in 2030-31. It also says a 10.3% lower equity-price path could leave receipts around £10bn lower in 2030-31. [Reported; OBR EFO March 2026, Box 3.1, read 2026-12-05.] https://obr.uk/efo/economic-and-fiscal-outlook-march-2026/

This is much more useful than a raw historical correlation, but it is still a forecast sensitivity exercise. The 2.7 coefficient applies to CGT liabilities on financial assets, not all CGT receipts; the OBR explicitly notes that many financial assets in the CGT base are unlisted shares and that the FTSE All-Share is used as a proxy because of data limitations. The result should not be read as a universal elasticity for the whole CGT base.

## 4. A comparison with the project's held revenue baseline

The repo's held 2025-26 receipts baseline gives the following shares of GDP. These are **copied**, not recomputed, from model-specs/inputs.md at main commit dd46c4a; the source is the held IFS/OBR Revenue composition spreadsheet, whose post-2022 forecast vintage is OBR EFO March 2023.

| Tax head | Held 2025-26 share of GDP | Row and caveat |
|---|---:|---|
| Corporation Tax | 3.37% | I-D7b; one point, no interval, forecast vintage unknown |
| CGT | 0.77% (0.73-0.82) | I-T3h; low/high are 2024-25/2026-27 forecast years, not uncertainty bounds |
| IHT | 0.27% | I-T3i; same vintage caveat |
| Property transaction taxes | 0.50% (0.43-0.57) | I-T3k; property transactions only |
| Stamp taxes on shares | 0.16% | I-T3l |
| Business rates | 1.29% (1.26-1.33) | I-T3m |
| Council tax | 1.75% (1.72-1.78) | I-T3n |

These rows show why the risk comparison needs to be weighted by receipts as well as by sensitivity. CGT and stamp duties have the clearest market link, but their baseline shares are much smaller than CT, council tax and business rates. The three larger heads are not wholly insulated from downturns: CT is profit-sensitive, business rates can be affected by rental-value revaluations and reliefs, and council tax can be affected by collection and local policy. Still, the asset-price exposure of the replacement basket is not equivalent to the exposure of its most volatile component.

## 5. Summary

| Tax | Asset-price-linked share (low / central / high) | Observed downturn fall | Slope evidence | Confidence |
|---|---:|---:|---|---|
| CGT | 60 / 80 / 100% | -68.3% (2009-10 nominal receipts) | OBR financial-CGT liability elasticity 2.7; not all-CGT receipts/GDP slope | Medium for OBR sensitivity; low for share |
| IHT | 20 / 40 / 60% | -25.8% then -16.0% (2008-10) | Not estimable from matched data in this pass | Low |
| Property stamp duties | 60 / 80 / 100% | -51.8% (2008-09) | Price-only regression omitted; transactions drove ~69% of 2008-09 fall | Medium for decomposition; low for share |
| Stamp taxes on shares | 40 / 70 / 90% | -23.1% (2008-09) | Not estimable from price-only series; turnover is missing | Low |
| Corporation Tax | 5 / 15 / 30% | -16.6% (2009-10); -18.0% (2020-21) | Not estimable as asset-price slope; profits and policy dominate | Low |
| Council tax | 0 / 2 / 5% | No nominal fall in cited downturn years | Expected near-zero short-run slope; not estimated | Medium for near-zero short-run link |
| Business rates | 5 / 10 / 20% | -37.8% (2020 calendar year, policy-driven) | Lagged rental-value channel; not estimated | Medium for policy explanation; low for share |

## What I could not check

1. I did not obtain and process the OBR Public Finances Databank workbook or the held data/rates/Revenue composition spreadsheet.xlsx as a numerical workbook. The I-T3 and I-D7 values above were copied from the repository's written input register, not independently re-read from the workbook.
2. I did not construct a complete annual 2000-to-latest real-terms and receipts/GDP table for every tax. HMRC's comparable annual cash series begins in 2006-07; ONS calendar-year series extend further for some heads but use a different accounting basis. The full 2000-05 split for CGT and IHT was not reconstructed.
3. I did not run regressions or calculate confidence intervals. The slopes are deliberately left blank rather than fabricated. A proper model needs a common calendar-year or fiscal-year panel, consistent real receipts and GDP, equity and housing indices, lags, and controls for rates, thresholds, exemptions, transaction volumes, corporate profits, energy prices and reliefs. The short 2008-10 / 2020 / 2022-23 event windows are not enough to estimate a stable beta.
4. The UK HPI annual-change table accessed here covers 2006-16; the ONS bulletin provides the 2006-23 chart, but the annual numeric download was not extracted. The FTSE All-Share annual-return series used for the selected shock years is a secondary source and is a price-only series, excluding dividends.
5. The tax heads do not share the same geography. SDLT applies to England and Northern Ireland after devolved land transaction taxes were introduced in Scotland and Wales. Council tax and business-rates series are England-only in MHCLG collection tables, while the ONS national-accounts series have their own UK coverage. The regression dataset must resolve that before comparing levels.

## Suggested next step

For a proper regression deliverable, have the research agent extract the OBR databank and HMRC ODS tables into one tidy annual panel, choose either calendar years or fiscal years consistently, deflate all receipts and divide by matching nominal GDP, then estimate each tax's change in receipts/GDP against annual FTSE All-Share and UK HPI changes with HAC or bootstrap intervals. Include transaction counts for SDLT and turnover/value traded for share stamp duty; corporate profits and energy receipts for CT; deaths and taxable estate values for IHT; and the policy/relief dummies for council tax and business rates. Until that is done, the qualitative ranking and the OBR CGT sensitivity are evidence, not a measured set of comparable slopes.
