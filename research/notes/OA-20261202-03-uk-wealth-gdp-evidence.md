<!-- Ingested by the guru on 2026-12-02 from branch inbox/openai; the text below is the note as written. -->
---
id: OA-20261202-03
type: web-research
question: What does UK evidence imply for the historical and plausible long-run growth of household wealth relative to GDP, and what drives it?
in-reply-to: 236r
supersedes: none
repo-commit: 465687b
sources: OBR Fiscal Risks and Sustainability July 2026 (https://obr.uk/frs/fiscal-risks-and-sustainability-july-2026/; read 2026-12-02); ONS National Balance Sheet 2026 (https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/bulletins/thenationalbalancesheetandcapitalstockspreliminaryestimatesuk/2026/; read 2026-12-02); ONS GDP series YBHA (https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/ybha/bb; read 2026-12-02); ONS household saving ratio DG5H (https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/dg5h/bb; read 2026-12-02); ONS holding gains CWUR (https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/cwur/ukea; read 2026-12-02); ONS Wealth and Assets Survey Round 8 (https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/totalwealthingreatbritain/april2020tomarch2022; read 2026-12-02); Resolution Foundation, Peaked interest? (https://www.resolutionfoundation.org/app/uploads/2023/07/Peaked-interest.pdf; read 2026-12-02); IFS, The use of financial wealth in retirement (https://ifs.org.uk/publications/use-financial-wealth-retirement; read 2026-12-02); repo: model-specs/returns-method.md, research/notes/100r-jst-cash-yield-and-gain-split.md, research/notes/146r-gdp-growth-process.md, research/notes/174r-wealth-saving-evidence.md, model-specs/inputs.md (main at 465687b)
verified: read-only
confidence: medium
status: new
---

## Answer

**A reasonable evidence-led central scenario is household wealth/GDP growing by about 1.1% a year in log terms; a defensible broad range is 0% to about 2.1% a year.** These are scenario anchors, not a statistically estimated confidence interval. The 1.1% central is derived from the OBR's July 2026 illustrative assumption that the historical differential between household-wealth growth and GDP growth persists at roughly half its pace over the next 50 years. The 2.1% upper case is the full historical pace implied by the OBR's description of the ratio rising from around 300% to 700% over about 40 years. Zero is a stabilisation case, not a claim that the ratio has historically been flat. A downside sensitivity of -0.5% a year is also reasonable given the recent valuation reversal and the earlier 174r scenario work.

The evidence therefore does **not** support treating a flat wealth/GDP ratio as the only or central historical pattern. It does support keeping it as a legitimate conservative scenario: much of the observed rise was passive asset revaluation, and the OBR itself halves the historical differential rather than extrapolating it unchanged.

## Evidence

### 1. Household wealth relative to GDP: the historical path

**OBR, July 2026.** The OBR states that wealth captured in household survey and similar data rose from around **300% of GDP in 1980 to around 700%** in the following four decades. It explicitly treats this as the combined effect of cohort accumulation and wealth growth outpacing GDP, rather than a pure demographic effect. [Reported; OBR FRS 2026, section 4, paragraphs 4.25–4.28; read 2026-12-02.]  
Source: https://obr.uk/frs/fiscal-risks-and-sustainability-july-2026/

- The implied annualised growth in the ratio is **2.12% a year**: ln(700/300) / 40. [Derived from OBR's rounded endpoints and approximate period; not an OBR-published annual rate.]
- The OBR's illustrative forward scenario carries forward roughly **half** that differential for 50 years. [Reported; para 4.28.] That implies approximately **1.06% a year**. [Derived.]
- The OBR's stated reason for halving it is that some past drivers, particularly the fall in interest rates from very high levels in the early 1980s, are unlikely to continue at the same pace. It presents this as an illustrative scenario, not its central baseline forecast.
- In the same scenario, combined IHT and CGT receipts reach 2.7% of GDP at the end of the projection, against 2.0% under the standard demographic scenario. This is a fiscal consequence of the wealth-ratio assumption, not a direct wealth forecast.

The Resolution Foundation's July 2023 report independently describes household wealth rising from around **three times GDP in the mid-1980s to seven times GDP immediately before the pandemic**. [Reported; executive summary, p. 4; read 2026-12-02.] It also describes the recent reversal as the first break in the long rising trend in living memory.  
Source: https://www.resolutionfoundation.org/app/uploads/2023/07/Peaked-interest.pdf

An older ONS national-balance-sheet series, reproduced in *Measuring the Economy*, chapter 10, figure 10.6, gives household wealth/GDP of **319% in 1995, 453% in 2007, 392% in 2008 and 541% in 2021**. [Reported by the secondary source; ONS National Balance Sheet Table 11, 1995–2021; see https://measuringtheeconomy.uk/book/text/10.html.] This shows the sharp fall in the financial crisis and subsequent recovery. It should not be spliced mechanically to the OBR's household-survey series: concepts, coverage and revisions differ.

### 2. A second measure: the national balance sheet

The ONS's latest preliminary national balance sheet puts UK household net worth at **£10.8 trillion in 2025**. Its components are approximately **£2.1tn produced assets**, **£4.5tn non-produced assets** (mainly land), and **£4.3tn financial net worth**. [Reported; ONS National Balance Sheet 2026, section 4, figure 4; read 2026-12-02.]  
Source: https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/bulletins/thenationalbalancesheetandcapitalstockspreliminaryestimatesuk/2026/

ONS annual GDP at current market prices was **£3,044.6bn in 2025**. [Reported; ONS series YBHA, 2025 observation; read 2026-12-02.]  
Source: https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/ybha/bb

Dividing the rounded ONS household net-worth estimate by nominal GDP gives approximately **355% of GDP in 2025**. [Derived: £10.8tn / £3.0446tn.] This is much lower than the roughly 700% household-survey ratio quoted by the OBR. It is not evidence that one source is wrong. ONS explicitly warns that national-balance-sheet estimates and the Wealth and Assets Survey are not directly comparable because they use different concepts, sources and methods. The national balance sheet's land, dwellings and financial-sector accounting boundaries differ from the survey's household asset coverage.

The distinction matters for WDT: the model's wealth base is closer to a household-wealth concept than to the narrower national-account balance-sheet total. Do not calibrate the model's payer-wealth/GDP ratio directly to the £10.8tn NBS stock without reconciling coverage.

### 3. What drove the increase: revaluation dominated active saving

The strongest decomposition located is the Resolution Foundation's reconstruction using UK national-account household net lending and asset-price changes.

It estimates that nearly four decades of active saving from the mid-1980s to 2021 accounted for only **one quarter of the increase in household wealth/GDP**. The other **three quarters** came from passive gains that raised the market value of existing holdings. [Reported; Broome, Mulheirn and Pittaway, *Peaked interest?*, July 2023, p. 30; read 2026-12-02.] Without those gains, it estimates household wealth would have been nearly **£8tn lower**. [Reported; same source, p. 30; the extracted sentence continues onto the following page.]  
Source: https://www.resolutionfoundation.org/app/uploads/2023/07/Peaked-interest.pdf

This is a model-based decomposition, not a directly observed national-accounts identity. The authors assume past active saving grows in line with GDP absent interest-rate-driven valuation effects; their active-saving estimate uses household-sector net lending/net borrowing. Their passive side rolls forward observed asset holdings using broad asset-price growth. It is therefore a useful order-of-magnitude explanation, but not a clean causal estimate separating all saving, debt changes, pension accrual and transfers.

The ONS accounts provide the accounting distinction: changes in net worth come from transactions/saving, holding gains and other changes in volume. The ONS notes that the sectoral financial and non-financial accounts do not always match exactly because of source differences. [Reported; ONS quarterly sector accounts QMI, section on the other changes in assets account.]  
Source: https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/methodologies/quarterlysectoraccountsqmi

The latest annual ONS holding-gains series for households plus NPISH shows how volatile valuation effects can be. Nominal holding gains/losses were **-£1,169bn in 2022**, **-£83bn in 2023**, **-£168bn in 2024**, and **+£14bn in 2025**. [Reported; ONS series CWUR, B.10.3, 2022–25; read 2026-12-02.]  
Source: https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/cwur/ukea

Caution: CWUR is households plus non-profit institutions serving households (S.14+S.15), nominal, and the aggregate series includes liabilities and multiple asset classes. It is not a real capital-gains rate for the WDT payer base. It nevertheless demonstrates that nominal revaluation can overwhelm annual saving in individual years.

The ONS 2025 household balance-sheet update gives a concrete asset illustration: household net worth rose by £146.1bn; produced assets rose 3.3% to £2.1tn, non-produced assets fell 0.9% to £4.5tn, and financial net worth rose 2.9% to £4.3tn. [Reported; ONS 2026 bulletin, section 4.] Land and dwelling values are important components, not just returns on financial portfolios.

### 4. Asset composition and market returns

ONS Wealth and Assets Survey Round 8 (Great Britain, April 2020–March 2022) reports household wealth composition as **40% net property, 35% private pensions, 14% net financial wealth and 10% physical wealth**. [Reported; ONS Round 8 main points, read 2026-12-02; shares sum to 99% due to rounding.]  
Source: https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/totalwealthingreatbritain/april2020tomarch2022

The ONS suspended accredited status for the Wealth and Assets Survey from Round 8 in June 2025, citing concerns about granular quality and falling response rates. [Reported; notice on the same ONS bulletin.] Treat these component shares as descriptive context, not a precise calibration target. The survey is Great Britain, whereas the NBS is UK-wide.

The project's JST return work provides a long historical market-return reference:

- UK real total return on wealth, 1896–2019: arithmetic mean **4.742%**, geometric mean **4.420%**, standard deviation **8.219%**, lag-1 autocorrelation **0.30**; 117 usable observations, with 1940–46 absent. [Reported from the held JST sample and derived in the project; model-specs/returns-method.md, sections 1–4; main commit 465687b.]
- The reconstructed average portfolio weights are approximately **28.6% equity, 41.2% housing, 15.1% bonds and 15.1% bills**. [Derived; research/notes/100r-jst-cash-yield-and-gain-split.md, section 3; main commit 465687b.]
- The project's GDP-per-head series averages **1.5704% real growth** over the same 117 usable years. [Derived from the JST pack; research/notes/146r-gdp-growth-process.md, section 3; main commit 465687b.]

Do **not** subtract GDP growth from the JST total return and call the result the household wealth/GDP drift. JST is a market portfolio return, not a household stock-growth identity: it does not include household-specific asset weights, saving, pension accrual, consumption, borrowing, transfers, or the full GDP denominator. The RF decomposition is the more direct evidence for the realised aggregate wealth/GDP trend.

### 5. Saving and consumption / decumulation

The ONS household saving ratio (Blue Book series DG5H) is highly variable. Selected annual observations are **5.2% in 1999, 7.8% in 2007, 10.8% in 2009, 5.7% in 2019, 16.5% in 2020, 5.0% in 2022 and 9.6% in 2025**. [Reported; ONS series DG5H, read 2026-12-02.]  
Source: https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/dg5h/bb

This is an aggregate national-accounts saving ratio, not a saving rate by wealth band and not a consumption/depletion rate on wealth. It includes pension accumulation and imputed items under national-account definitions. The pandemic peak is exceptional and should not be treated as a long-run parameter. It does not identify whether richer households save more of their wealth or income.

For decumulation, the IFS study by Rowena Crawford uses longitudinal English Longitudinal Study of Ageing data (2002–03 to 2014–15):

- Median real net financial wealth declined by **14%** over 12 years for the 1930–34 birth cohort, **13%** for 1925–29, and **1%** for 1920–24. [Reported; IFS, *The use of financial wealth in retirement*, published 11 June 2018; read 2026-12-02.]
- Applying observed age-specific drawdown patterns across ages 70–90 implies a **31%** average decline in real net financial wealth over those 20 years; the implied decline is **17%** from 70 to 80. [Reported model-based extrapolation from observed cohort changes, not a direct observation of every individual over 20 years.]
- The wealthiest half showed a larger decline, about **39%** from 70 to 90, compared with **13%** for the least wealthy half. [Reported; same source.]

Source: https://ifs.org.uk/publications/use-financial-wealth-retirement

These are changes in net financial wealth, not pure consumption rates. They include investment returns and any saving or transfers, exclude housing and some pension-wealth issues, and describe older English cohorts before pension freedoms had fully changed access to defined-contribution pots. The IFS also cautions that slow drawdown may reflect precautionary saving and bequest motives. It is not defensible to turn 31% over 20 years into a universal annual consumption parameter c.

### 6. Forward scenarios and what they imply

Two published scenario exercises illustrate how sensitive wealth/GDP is to asset valuations and interest rates:

- **OBR, July 2026:** carries forward about half the historical wealth-growth/GDP-growth differential for 50 years, on the reasoning that the exceptional fall in interest rates since the early 1980s is unlikely to repeat. This implies about **+1.06% annual log growth** in wealth/GDP. [Reported assumption and derived annual rate; OBR FRS 2026, para 4.28.]
- **Resolution Foundation, July 2023:** its then-current-market-rate 'new normal' scenario had wealth settling around **550% of GDP**; a lower-interest-rate scenario had it eventually settling around **ten times GDP**. [Reported; section 4, pp. 44–45.] These are conditional scenarios built from 2023 market expectations, not current forecasts, and should be used to demonstrate valuation sensitivity rather than as fresh central estimates.

A useful evidence-led set of annual log-drift scenarios for a long model horizon is therefore:

| Scenario | Annual log drift in wealth/GDP | Evidence class | Interpretation |
|---|---:|---|---|
| Downside | -0.5% | Scenario | Persistent relative decline; consistent with a sustained valuation correction. Retain as a stress case, not the central low. |
| Flat | 0.0% | Scenario | Wealth and GDP grow at the same rate; defensible if valuation gains cease and active accumulation merely maintains the ratio. |
| OBR-style central | +1.1% | Derived from reported OBR assumption | Half the historical differential, rounded; the best published forward anchor located. |
| Historical-persistence high | +2.1% | Derived from reported OBR endpoints | Full continuation of the approximate 1980–2020 differential; a high case, not a safe 100-year forecast. |

These are scenario anchors, not a confidence interval. Compounding matters: +1.06% a year multiplies the wealth/GDP ratio by about **1.70 over 50 years** and **2.89 over 100 years**. [Derived using exp(drift × years).] The full historical +2.12% pace multiplies it by about **2.89 over 50 years** and **8.33 over 100 years**. [Derived.] This is why a 100-year model should not silently treat even a modest positive differential as innocuous.

## What I could not check

1. I did not download and reconcile the ONS National Balance Sheet annual CSV against the current GDP series row by row. The 2025 NBS ratio above is a simple division of the published rounded stock and ONS annual GDP.
2. I did not construct a complete 1986–2025 active-saving/passive-gain decomposition from the current ONS sector accounts. The RF estimate is the best published decomposition found, but it has an explicit assumption that past active saving earns GDP growth.
3. I did not find a robust UK estimate of saving as a share of opening wealth by wealth decile. The ONS aggregate saving ratio cannot fill that gap. Project note research/notes/174r-wealth-saving-evidence.md and the earlier household-flow evidence map reach the same boundary.
4. I did not find a direct OBR, Bank of England or IMF 100-year projection for household wealth/GDP. The OBR scenario is 50 years; RF's scenarios are conditional on 2023 interest-rate expectations.
5. The IFS drawdown evidence is older and covers net financial wealth, not total wealth or pure consumption. It cannot calibrate a universal c.
6. I did not independently verify the full JST source workbook or reproduce the project's existing calculations; those figures are quoted from the repository's read-only research record.

## Suggested next step

The guru should decide whether 236r's +1.1% central and 0% to +2.1% main range should replace or supplement the earlier 174r illustrative -0.5%, 0%, +0.5% wealth/GDP drift set. For the 100-year model, show the compounded ratio multipliers explicitly and keep the +2.1% case labelled as historical persistence, not a forecast.
