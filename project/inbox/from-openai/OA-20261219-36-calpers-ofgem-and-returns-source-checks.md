---
id: OA-20261219-36
type: source-check
question: Open CalPERS size and return evidence, Ofgem RIIO-2 data, and the sources behind C46, C48 and C49.
in-reply-to: 452
supersedes: none
repo-commit: 3c7ba4d
sources:
  - https://www.calpers.ca.gov/documents/202611-finance-agenda-item5b-03-a/download?inline=#page=119 (read 2026-12-19, draft ACFR pp. 3, 6, 116)
  - https://www.calpers.ca.gov/newsroom/calpers-news/2026/calpers-posts-preliminary-investment-return-for-fiscal-year-2025-26 (read 2026-12-19, press release search record; direct page open failed)
  - https://www.wto.org/english/res_e/booksp_e/world_trade_report14_e.pdf (read 2026-12-19, printed p. 158, Table D.7)
  - https://ppp.worldbank.org/sites/default/files/2025-05/infrastructure-monitor-2024-report.pdf (read 2026-12-19, pp. 76, 80-84)
  - https://www.iea.org/reports/world-energy-investment-2024 (read 2026-12-19, pp. 27-28)
  - https://www.iea.org/reports/cost-of-capital-observatory/dashboard (read 2026-12-19, 2025 dashboard)
  - https://www.bcg.com/publications/2023/report-on-oil-and-gas-tsr-in-volatile-times (read 2026-12-19)
  - https://www.sciencedirect.com/science/article/pii/S0265964624000213 (read 2026-12-19; publisher page and accessible article copy)
  - https://www.researchgate.net/publication/380571877_What_is_an_appropriate_investment_hurdle_rate_for_commercial_space_resource_development_projects (read 2026-12-19, full article text)
  - https://www.uk-facts.org/energy/networks-ownership (read 2026-12-19, Ofgem-derived table and methodology)
  - https://www.ofgem.gov.uk/data/riio-2-regulatory-performance-data-2025 (read 2026-12-19; XLSX download attempted, inaccessible)
verified: unverified
confidence: high
status: new
---

## Answer

The sources are accessible enough to check the principal figures, but they do **not** justify treating the C48 ranges as directly observed, net real portfolio returns. The sources mix allowed real returns, realised total returns, expected project IRRs, investor hurdle rates and nominal post-tax WACCs. Those are different quantities.

## CalPERS: size and ten-year return

The latest available CalPERS Annual Comprehensive Financial Report is the FY2025-26 document, marked **DRAFT** in the PDF. It reports:

- **Net assets:** $650.5bn as of 30 June 2026 (draft ACFR, CEO letter, printed p. 3).
- **Ten-year time-weighted annualised return:** 8.6% in the portfolio comparison table (printed p. 116).
- **Ten-year policy benchmark:** 8.3%.
- **Ten-year public-fund median:** 9.4%.

The draft report's one-year time-weighted return is 14.8%. Its separate money-weighted schedule is explicitly labelled net of investment expense; the 10-year time-weighted comparison table itself does not state fee treatment in its heading, so I have not independently labelled the 8.6% figure net of expenses.

The July 2026 preliminary release had earlier reported $637.1bn and a 10-year annualised return of 8.57%. The later draft ACFR reports $650.5bn and rounds the 10-year figure to 8.6%; use the draft ACFR figures with the draft qualification, not the earlier preliminary asset figure, when citing the latest available snapshot.

A useful distinction: CalPERS is a very large **public pension fund**, not a sovereign wealth fund. Its asset base is tied to pension liabilities and its funded status, governance and cash-flow obligations differ from an unencumbered SWF. It is a scale comparator, not a direct institutional analogue.

## C46: WTO sovereign-wealth-fund comparison

**Found.** The WTO *World Trade Report 2014*, printed p. 158, Table D.7, is the exact source. The PDF's page counter is 159 because of front matter.

The table is explicitly a **2012 snapshot**, in US$ billions and assets as a percentage of GDP. It reports:

- Norway: US$611.0bn assets, US$500.0bn GDP, 122.2% of GDP.
- United Arab Emirates: US$803.2bn, 209.3% of GDP.
- Singapore: US$404.7bn, 146.4%.
- Kuwait: US$296.0bn, 161.5%.
- Hong Kong: US$293.3bn, 111.4%.
- Saudi Arabia: US$532.8bn, 74.9%.
- Total listed SWF assets: US$4,977.1bn.
- Total oil- and gas-related assets: US$2,789.0bn.

The table's source line is “Sovereign Wealth Fund Institute and World Development Indicators (WDI).” It says the asset value sums multiple funds where a country has more than one, and that the UAE combines Abu Dhabi and Dubai.

**Interpretation limit:** this is a historical comparison, not a current valuation. The source itself says the average assets of an SWF in an oil-rich country were above 100% of GDP in 2012. That statement is not about every SWF, nor does the table show a common definition of liabilities, liquidity or investable assets. It should not be used as evidence that a new fund can immediately reach the same ratio.

## C48: infrastructure, energy and extractive-return evidence

### World Bank, *Infrastructure Monitor 2024*

**Found.** The report is directly accessible. The important observations are:

- Printed p. 76: the chart compares annual total returns for listed equities, listed economic infrastructure equities and unlisted infrastructure equities over 3-, 5- and 10-year horizons. The ten-year figures shown are approximately 10% for all listed equities, 7% for listed economic infrastructure and 10% for unlisted infrastructure equities.
- Printed p. 80: the text reports global annual total return on unlisted infrastructure equities of 10.8% over the ten years to October 2024 and 13.6% over the preceding three years. Developed-market values are 10.1% and 12.3%; emerging-market values are 15.5% and 24.4%.
- Printed p. 81: a separate comparison reports 10-year returns of 9.8% for all unlisted infrastructure equities and 10.0% for green unlisted infrastructure equities. The corresponding 5-year values are 7.8% and 5.4%; 3-year values are 12.2% and 10.1%.
- Printed p. 83: listed economic infrastructure equities returned an annual average of 10-11% globally over the preceding 25 years; emerging-market economic infrastructure equities returned 4-5% across varying periods in the preceding decade. The source labels the chart's returns “gross annual average returns” in US dollars, as of October 2024.

**Caution:** the p. 80 text's 10.8% global ten-year unlisted return and the p. 81 text's 9.8% ten-year return for all unlisted infrastructure equities are not the same figure. The report does not explain the difference in the prose immediately around the two passages. Keep the specific series and page attached to any number; do not collapse them into one universal infrastructure return.

The report does not label these historical total returns as CPIH-real or net of fees. The 4-8% real portfolio range is therefore not a figure printed by this source. It would require an explicit inflation adjustment, fee treatment, leverage treatment and portfolio-composition assumption.

### IEA, *World Energy Investment 2024*

**Found.** Printed pp. 27-28 discuss expected equity internal rates of return for utility-scale solar PV. The report states that US utility-scale solar PV expected equity IRRs reached 8-9% in 2023, around half the return foreign investors require for similar projects in some emerging and developing economies.

This is an **expected project equity IRR**, not a realised return on a diversified infrastructure portfolio. The source's USD-based comparison is project- and jurisdiction-specific; it does not establish a general 4-8% real return for an infrastructure fund.

### IEA Cost of Capital Observatory

**Found, with a scope update.** The live dashboard now identifies itself as the 2025 edition. Its table gives 2024 cost-of-capital ranges for 50-100 MW solar PV projects:

- Brazil 11.5-12.5%.
- India 10.0-11.5%.
- Indonesia 8.5-11.0%.
- Mexico 9.5-11.5%.
- South Africa 11.0-13.5%.

The dashboard explicitly says these are **nominal, local-currency, post-tax WACCs**. It estimates financing cost as the weighted average of after-tax debt cost and the minimum expected equity IRR. It also publishes 2024 minimum equity IRRs separately: Brazil 13.5-14.5%, India 12.0-14.0%, Indonesia 13.0-15.0%, Mexico 11.5-12.5%, South Africa 12.5-13.5%.

These are financing-cost and required-equity-return observations for specified project types and countries, not realised asset returns and not real rates. The dashboard's 2025 update also expanded the technology and country coverage; the 2024 table should be labelled as 2024 data within the 2025 dashboard.

### BCG, oil and gas investor hurdle rates

**Found.** The BCG report's survey of 250 institutional investors (September 2022) reports weighted-average hurdle rates of roughly 14-18% for new oil and gas development projects, depending on project type. The report says sector returns had been below these hurdle rates since 2011 but were on track to exceed them in 2022.

This is a **required hurdle rate**, not a realised return forecast for an institutional portfolio. The survey is from 2022 and the report is about oil-and-gas shareholder returns in a volatile period. It is not evidence that a diversified fund should expect 14-18%.

### McKeown et al., *What is an appropriate investment hurdle rate for commercial space resource development projects?*

**Found.** The accessible full article confirms:

- Junior miners: 25 mine-development projects; expected IRRs 15-80%, median 28%, mean 33%.
- Major miners: 29 greenfield and brownfield projects by six major miners; expected IRRs 15-80%, with one BHP Jansen Stage 1 exception at 12-14%.
- The paper says 97% of the major-miner projects had expected IRRs above 15%.
- The article's suggested starting hurdle rate for hypothetical commercial space-resource development projects is 25%.

These are **selected project expected IRRs**, not realised returns, and the sample is not a representative broad-market infrastructure portfolio. The 25% proposal concerns hypothetical space-resource projects, not an ordinary long-duration infrastructure fund.

## C49: Ofgem RIIO-2 data

**Official data page found; XLSX itself unreachable through the reader.** Ofgem's page, *RIIO-2 regulatory performance data: 2025*, is dated 13 February 2026. It explains that the XLSX consolidates individual licensee RFPR publications, with actual performance through 2024-25 and forecast data through the end of the relevant price-control period. It defines RoRE as the financial return achieved by a licensee's shareholders during the price-control period, and says RoRE reflects allowed returns, actual versus planned expenditure, incentives, financing costs and tax. It also notes that high inflation can cause outperformance through the debt-allowance methodology, with a symmetric effect if inflation is lower.

The XLSX link returned an internal error and could not be inspected directly. The accessible UK Facts page reproduces the Ofgem figures and gives its method and source link:

- Geography: Great Britain electricity transmission and distribution licensee groups.
- Period: 2024-25, year to 31 March 2025.
- Measure: % per year, CPIH-real.
- Allowed equity return after indexation: 5.20% transmission and 5.59% distribution.
- Achieved RoRE: 8.0% SP Energy Networks distribution; 7.9% National Grid Electricity Transmission; 7.6% National Grid Electricity Distribution; 7.5% Northern Powergrid; 7.4% Electricity North West; 7.2% SSEN Transmission; 7.1% UK Power Networks; 6.5% SSEN Distribution; 5.2% SP Transmission.
- Eight of nine groups beat their allowed return by 0.9-2.7 percentage points.

The 5.20% and 5.59% figures are **year-specific allowed equity returns after indexation**, not a long-run observed return series. The 5.2-8.0% values are achieved RoRE for one year at Ofgem's notional gearing; they include financing and tax effects and are not directly comparable with a pure investment IRR. The UK Facts page says the data exclude gas networks, offshore transmission owners, independent network operators and interconnectors.

## Implication for the return ranges

The evidence supports using several distinct reference points, not one blended “infrastructure return”:

1. **Mature regulated UK networks:** 5.20-5.59% CPIH-real allowed equity return in 2024-25; achieved RoRE was 5.2-8.0% for one year, with inflation/financing and incentive effects.
2. **Diversified unlisted infrastructure:** World Bank/EDHECInfra historical annual total returns around 9.8-10.8% over ten years to October 2024, but the source does not label these CPIH-real or net of fees. Five-year returns were materially lower.
3. **Listed economic infrastructure:** World Bank/FTW GLIO reports 10-11% gross annual average US-dollar returns over 25 years globally, but only 4% in developed markets over the latest three years to October 2024.
4. **Renewable project finance:** IEA expected equity IRRs and WACCs are project-specific, mostly nominal and local-currency in the live dashboard.
5. **Extractive projects:** BCG and McKeown report hurdle rates or selected project expected IRRs, not realised returns for a diversified SWF.

Accordingly, **3-6% real for mature regulated infrastructure** can be retained as a cautious scenario range, but it is a judgement around Ofgem's allowed real equity returns, not a source-reported market average. **4-8% real for a broad unlisted infrastructure portfolio** is also a judgement/haircut, not a directly measured figure from the cited studies. Any model using these should state the inflation, fee, leverage, liquidity and selection assumptions that translate gross historical or expected project returns into a net real portfolio return.
