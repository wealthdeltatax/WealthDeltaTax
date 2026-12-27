---
id: OA-20261226-12-company-burden-backtest
type: web-research
question: Complete 520r comparison: current corporation tax and business rates against the 517c listed-company gains levy, including annual market falls and incidence.
in-reply-to: 520r
supersedes: OA-20261226-11-company-burden-revised-data
repo-commit: db67a02
sources: https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/accd (read 2026-12-26); https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/cuky/pusf (read 2026-12-26); https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/BKTL (read 2026-12-26); https://www.ons.gov.uk/economy/investmentspensionsandtrusts/bulletins/ownershipofukquotedshares/2024 (read 2026-12-26); https://www.ons.gov.uk/economy/investmentspensionsandtrusts/bulletins/ownershipofukquotedshares/2024/pdf#page=19 (read 2026-12-26); https://www.finanzen.net/index/ftse_allshare/hochtief (read 2026-12-26); https://research.ftserussell.com/Analytics/FactSheets/temp/3b46347f-da7b-4f2d-973d-2f1dae1328dd.pdf#page=1 (read 2026-12-26); https://onlinelibrary.wiley.com/doi/10.1111/joes.12557 (read 2026-12-26); https://oxfordtax.sbs.ox.ac.uk/the-direct-incidence-of-corporate-income-tax-on-wages (read 2026-12-26); https://warwick.ac.uk/fac/soc/economics/staff/blockwood/tax_and_occupancy_nov_24.pdf#page=4 (read 2026-12-26); repo: results/517c-open-items/report.md §9; project/WDT.md §9.4; model-specs/corporate-levy.md; project/inbox/from-openai/OA-20261226-10-company-burden-incidence.md
verified: unverified
confidence: medium
status: new
---

## Answer

The 517c hand-case levy is **not an equal replacement for today's Corporation Tax and business-rates receipts at the rates currently modelled**. On a ten-year 2015-2024 back-test using annual FTSE All-Share price changes and the 517c hand-case rates, the company cash payment is estimated at **£187.9bn** and the state retains **£166.4bn**. Existing Corporation Tax and business-rates receipts over the same period total **£825.2bn**. The state-retained levy is therefore about **20.2%** of the combined receipts benchmark; gross company payments are about **22.8%**.

The back-test's average state receipt is **0.72% of GDP**. This is close to 517c's **0.68% of GDP** average when the levy is charged in full from year one. It is not close to the **0.12% of GDP** average in the older-council, one-seed comparison when the levy is coupled to tax retirement. The latter is the more relevant warning for the stated policy of phasing the levy with Corporation Tax retirement.

These are cash-receipt and statutory-payment comparisons, not estimates of ultimate economic incidence. Neither existing tax series identifies payments by the same set of listed companies.

## 1. Existing taxes: 2015-2024 annual comparison

ONS annual current-receipts series provide a consistent calendar-year basis:
- ACCD: Corporation Tax current receipts, £m, CPNSA.
- CUKY: business-rates (NNDR) current receipts, £m, CPNSA.
- BKTL: GDP at market prices, £m, current prices, non-seasonally adjusted.

The figures below are **reported** ONS annual values; the GDP shares are **derived** by dividing receipts by GDP. Amounts are £bn, rounded to three decimals.

| Year | Corporation Tax (reported) | Business rates (reported) | GDP (reported) | CT / GDP (derived) | Rates / GDP (derived) | Combined / GDP (derived) |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 40.493 | 25.404 | 1,928.920 | 2.10% | 1.32% | 3.42% |
| 2016 | 42.024 | 26.118 | 2,005.533 | 2.10% | 1.30% | 3.40% |
| 2017 | 48.920 | 26.740 | 2,102.410 | 2.33% | 1.27% | 3.60% |
| 2018 | 50.796 | 27.347 | 2,178.105 | 2.33% | 1.26% | 3.59% |
| 2019 | 53.240 | 27.765 | 2,263.433 | 2.35% | 1.23% | 3.58% |
| 2020 | 47.298 | 17.278 | 2,131.729 | 2.22% | 0.81% | 3.03% |
| 2021 | 55.435 | 20.836 | 2,332.847 | 2.38% | 0.89% | 3.27% |
| 2022 | 66.722 | 25.697 | 2,590.757 | 2.58% | 0.99% | 3.57% |
| 2023 | 82.225 | 26.198 | 2,766.446 | 2.97% | 0.95% | 3.92% |
| 2024 | 86.879 | 27.758 | 2,904.950 | 2.99% | 0.96% | 3.95% |

**Weighted period averages, 2015-2024 (derived):** Corporation Tax 2.47% GDP; business rates 1.08% GDP; combined 3.56% GDP. Summed receipts were £574.032bn Corporation Tax and £251.141bn business rates, £825.173bn combined.

The 2020 business-rates fall is reported in the ONS series and reflects pandemic relief and collection effects. Business rates are a tax on non-domestic property, not a company-only tax: public, charitable and other non-business occupiers are included. Corporation Tax covers listed and unlisted companies.

### Receipts as a share of listed market value

ONS Table 13 reports total market value of UK-quoted shares at biennial year-ends. Combining these reported market values with same-calendar-year ONS receipts gives the following **derived receipt-to-market-value ratios**. These are scale comparisons, not statutory tax rates on market value.

| Year | UK quoted share value (£bn, reported) | CT / market value (derived) | Rates / market value (derived) | Combined / market value (derived) |
|---|---:|---:|---:|---:|
| 2014 | 2,000.8 | 1.91% | 1.21% | 3.12% |
| 2016 | 2,040.3 | 2.06% | 1.28% | 3.34% |
| 2018 | 1,971.7 | 2.58% | 1.39% | 3.96% |
| 2020 | 2,168.5 | 2.18% | 0.80% | 2.98% |
| 2022 | 2,417.8 | 2.76% | 1.06% | 3.82% |
| 2024 | 2,535.7 | 3.43% | 1.09% | 4.52% |

Source for the market values: ONS, Ownership of UK quoted shares: 2024, Table 13, page 19. Source for receipts: ONS ACCD and CUKY; date read 26 December 2026. GDP is not used in this table.

## 2. Back-test of the 517c hand-case levy

### Inputs and method

517c §9 gives a hand case for each £100m rise in a listed company's value:
- UK holders: 41.2% share, 4% rate, £1.6m paid, all credited to holders; **reported from 517c**.
- Identified foreign holders: half of the remaining 58.8%, 15% rate, £4.4m paid and retained; **reported from 517c**.
- Unidentified foreign holders: the other half of the remaining 58.8%, 30% rate, £8.8m paid and retained; **reported from 517c**.
- Total company payment: £14.9m per £100m rise; state retains £13.2m; **reported from 517c**.

This implies a **14.9% gross company cash payment** and **13.2% state-retained receipt** on each positive market-value gain under this hand case. The figures are the hand-case's effective rates, not a general statutory rate.

For the historical proxy:
1. Start with the ONS end-2014 total UK-quoted-share market value of **£2,000.8bn** (reported).
2. Apply the annual FTSE All-Share index price changes for 2015-2024 (reported by finanzen.net from year-start and year-end index levels).
3. Apply the 517c 14.9% gross company payment and 13.2% state-retained rate only to positive annual price gains. Negative years produce zero levy, as the 517c rule specifies.
4. Compare the resulting 2024 market value with the ONS end-2024 observed value of **£2,535.7bn** (reported).

The FTSE All-Share is a reasonable broad-market proxy: FTSE Russell describes it as covering eligible LSE main-market companies and capturing about 98% of UK market capitalisation. The FTSE All-Share annual index-level changes used here are **price changes, not total returns**; dividends are not included. That is the appropriate return concept for a levy on market-value appreciation.

### Annual results

Market-cap starting values and positive gains below are **derived** by compounding the reported annual index price changes from the reported end-2014 ONS market value. Levy amounts are **derived** from the 517c effective rates. Current receipts and GDP are **reported** ONS values.

| Year | FTSE All-Share price change (reported) | Market cap at start (£bn, derived) | Positive gain (£bn, derived) | Company pays (£bn, derived) | State keeps (£bn, derived) | State receipt / GDP (derived) |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | -2.50% | 2,000.8 | 0.0 | 0.0 | 0.0 | 0.00% |
| 2016 | +12.45% | 1,950.8 | 242.9 | 36.2 | 32.1 | 1.60% |
| 2017 | +9.00% | 2,193.7 | 197.4 | 29.4 | 26.1 | 1.24% |
| 2018 | -12.95% | 2,391.1 | 0.0 | 0.0 | 0.0 | 0.00% |
| 2019 | +14.19% | 2,081.4 | 295.4 | 44.0 | 39.0 | 1.72% |
| 2020 | -12.46% | 2,376.8 | 0.0 | 0.0 | 0.0 | 0.00% |
| 2021 | +14.55% | 2,080.6 | 302.7 | 45.1 | 40.0 | 1.71% |
| 2022 | -3.16% | 2,383.4 | 0.0 | 0.0 | 0.0 | 0.00% |
| 2023 | +3.85% | 2,308.1 | 88.9 | 13.2 | 11.7 | 0.42% |
| 2024 | +5.57% | 2,396.9 | 133.5 | 19.9 | 17.6 | 0.61% |
| **Total** | | | **1,260.8** | **187.9** | **166.4** | |

The 2024 market-cap path implied by the FTSE price returns is **£2,530.4bn** (derived), compared with the ONS end-2024 value of **£2,535.7bn** (reported): a difference of about **0.2%** (derived). This is a surprisingly close aggregate cross-check, though it does not prove that the index and ONS population are identical or remove the effects of corporate actions.

Across the ten years:
- Positive price gains occurred in **six** years; the levy was zero in **four** falling years (reported returns; derived count).
- Positive gains totalled **£1,260.8bn** (derived).
- Gross company cash paid totalled **£187.9bn** (derived).
- The state retained **£166.4bn** after the UK-holder credits (derived).
- State receipts averaged **0.72% of GDP** across the ten years (derived, weighted by GDP); gross company payments averaged **0.81% of GDP** (derived).

A 2025 extension is possible but is not included in the ten-year comparison: finanzen.net reports a +19.75% FTSE All-Share price change for 2025. Applying it to the ONS end-2024 market value would imply a **£500.8bn** positive gain and a **£66.1bn** state receipt under the same hand case (both derived). The 2025 end-year market value is not yet available in the ONS 2024 ownership survey, so this is a price-index projection, not an observed market-cap result.

### Comparison with existing receipts

Over the same 2015-2024 period:
- Corporation Tax receipts: **£574.0bn** (reported ONS series).
- Business-rates receipts: **£251.1bn** (reported ONS series).
- Combined receipts: **£825.2bn** (derived sum).
- Gross company levy payments: **£187.9bn** (derived).
- State-retained levy receipts: **£166.4bn** (derived).

Therefore:
- State-retained levy receipts equal **29.0%** of Corporation Tax receipts and **20.2%** of combined Corporation Tax and business-rates receipts (derived).
- Gross company levy payments equal **32.7%** of Corporation Tax receipts and **22.8%** of combined receipts (derived).
- To match Corporation Tax receipts alone on this same historical path, the 517c hand-case rates would need to be multiplied by about **3.45** (derived arithmetic).
- To match combined Corporation Tax and business-rates receipts, the rates would need to be multiplied by about **4.96** (derived arithmetic).

The latter multipliers would imply an effective gross company payment of about **51.4% of positive gains** to match Corporation Tax alone, or **73.9%** to match the combined receipts. The corresponding state-retained shares would be about **45.5%** and **65.5%** of positive gains. These are arithmetic equivalence thresholds, **not recommended rates**. They assume no change in listing, ownership, valuation, investment, dividends or other behaviour as rates rise.

## 3. Incidence: who ultimately bears the cost

The literature does not supply one common incidence percentage for these three taxes.

### Corporation Tax

Corporation Tax is legally paid by companies, but economic incidence can fall on shareholders, workers and consumers. The OECD review describes the division as dependent on mobility, market conditions and price responsiveness.

- Arulampalam, Devereux and Maffini's firm-level study across nine European countries estimates a long-run wage-bill effect equivalent to about **49p less wage bill per £1 of additional tax** at the mean (reported estimate, not a universal split).
- A 2024 meta-regression of 31 studies finds heterogeneity and publication bias; after correcting for publication bias, the average wage association is not statistically distinguishable from zero (reported study finding).
- The evidence therefore spans a material wage-bill channel in some firm-level settings to no statistically detectable average effect after correction. It does not justify one fixed split between shareholders, workers and consumers.

### Business rates

Business rates are legally paid by the occupier, or by the owner where the property is owner-occupied. The cost can be capitalised into rents and property values.

- UK evidence finds that a £1 retail business-rates relief is associated with a **£0.70-£1.00 rise in rent** (reported estimate).
- For Small Business Rate Relief, the corresponding estimate is **£0.15-£0.32 per £1 of relief** (reported estimate).
- These are relief-specific estimates, not a universal national incidence split. They show that landlords may capture part of the relief through higher rents, while occupiers retain the remainder.

### Proposed listed-company gains levy

No study located directly estimates incidence for the WDT design. The levy is legally paid by the listed company; it could reduce the amount accruing to equity holders through lower share values or returns. It may also change company investment, payouts, listings, ownership and financing. The UK AIM tax-reform evidence that investor taxes can be capitalised into share prices is adjacent evidence, not a direct estimate of this company-paid levy.

The WDT's UK-holder credit also means the company remittance and the state's retained revenue are not the same quantity. The hand case's £14.9m company payment and £13.2m state retention must remain separate.

## 4. Is equal burden supported?

**No, not at the current hand-case rates.** The historical back-test suggests the unphased levy is materially smaller than existing receipts: about one-fifth of combined Corporation Tax and business-rates receipts on a state-retained basis. The phased-to-retirement model result of 0.12% GDP is smaller again.

There are three important qualifications:

1. Corporation Tax and business rates are collected from all companies and non-domestic occupiers; the levy applies only to listed-company market-value gains. The current datasets do not isolate Corporation Tax or business-rates payments by the same listed-company population.
2. Business rates are not company-only receipts. A combined CT-plus-rates benchmark therefore overstates the amount that can fairly be described as today's company burden.
3. Equal statutory cash cost is not equal economic incidence. Corporation Tax and business rates have different pass-through channels; the proposed levy has no direct incidence estimate.

The hand-case rates would need a material increase to match the broad receipts benchmark: approximately 3.45 times for Corporation Tax alone, or 4.96 times for Corporation Tax plus business rates, using the same ten-year price path. These multipliers are useful boundaries for the design discussion, not a rate recommendation. The appropriate target cannot be settled until the listed-company share of current taxes is estimated and the incidence question is kept separate.

## 5. What I could not check

- I did not find a dataset splitting Corporation Tax receipts between LSE-listed and unlisted companies.
- I did not find business-rates receipts split by listed-company occupiers; the ONS series covers all non-domestic rates.
- The market-cap back-test uses the FTSE All-Share index as a broad price-return proxy. The index includes eligible LSE main-market companies and captures about 98% of UK market capitalisation, but its constituent universe is not identical to the ONS survey's UK-incorporated company population.
- The back-test applies one aggregate 517c effective rate to the whole market. It does not model different companies' growth rates, ownership mixes, identification status, or company-level levy thresholds.
- The back-test assumes no behavioural response. At the 3.45x or 4.96x equivalence multipliers, that assumption is particularly implausible.
- The incidence estimates are setting-specific and heterogeneous; no direct incidence estimate exists for the WDT levy.
- The 0.12% GDP phased-levy result comes from 411c, an older council and one seed, as 517c §9 states. It is not a current-policy rerun.

## Suggested next step

For the guru/full agent: retain the 2015-2024 back-test as a hand-check, then have the current policy run report the coupled levy and a small-levy bound beside the current baseline. Keep the 0.12% older-council result labelled as provisional. Separately seek HMRC or company-level data that could isolate listed-company Corporation Tax, and do not call all business-rates receipts a company burden. Any revised levy scale should be presented as a range with explicit behavioural and incidence assumptions.

### Proposed references for the project bibliography

- ONS, Public Sector Finances time series ACCD, Corporation Tax current receipts, accessed 26 December 2026.
- ONS, Public Sector Finances time series CUKY, Business rates (NNDR) current receipts, accessed 26 December 2026.
- ONS, UK Economic Accounts time series BKTL, GDP at market prices, accessed 26 December 2026.
- ONS, Ownership of UK quoted shares: 2024, 29 January 2026, especially Table 13 and the main points.
- FTSE Russell, FTSE All-Share Index factsheet, 2025/2026 editions, coverage and price/total-return methodology.
- finanzen.net, FTSE All-Share annual high/low and year-start/year-end index levels, accessed 26 December 2026.
- Knaisch, J. and Pöschel, C., Wage response to corporate income taxes: A meta-regression analysis, Journal of Economic Surveys, first published 7 May 2023.
- Arulampalam, W., Devereux, M.P. and Maffini, G., The direct incidence of corporate income tax on wages, European Economic Review 56(6), 2012.
- Lockwood, B., Simmler, M. and Tam, E.H.F., Tax and Occupancy of Business Properties: Theory and Evidence from UK Business Rates, CESifo Working Paper 10252, 2023 (updated working-paper version November 2024).
- UK Parliamentary Office of Science and Technology, Impacts of taxation on small businesses: Business rates in the UK, 22 May 2026.
