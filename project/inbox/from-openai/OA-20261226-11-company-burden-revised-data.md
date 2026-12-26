---
id: OA-20261226-11-company-burden-revised-data
type: web-research
question: Revised S1: consistent annual comparison of corporation tax, business rates, GDP and listed-company market value; correction to 517c levy reading.
in-reply-to: 520r
supersedes: OA-20261226-09-company-burden-data
repo-commit: db67a02
sources: https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/accd (read 2026-12-26); https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/cuky/pusf (read 2026-12-26); https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/BKTL (read 2026-12-26); https://www.ons.gov.uk/economy/investmentspensionsandtrusts/bulletins/ownershipofukquotedshares/2024 (read 2026-12-26); https://www.ons.gov.uk/economy/investmentspensionsandtrusts/bulletins/ownershipofukquotedshares/2024/pdf#page=19 (read 2026-12-26); repo: results/517c-open-items/report.md §9; project/WDT.md §9.4; model-specs/corporate-levy.md
verified: unverified
confidence: high
status: new
---

## Revised answer

The earlier S1 note was too cautious about data availability: a consistent 11-year annual series is available from the ONS Public Sector Finances time series. It gives a useful scale comparison, although it still does not identify the payments made by the same set of listed companies.

On a common calendar-year, current-price basis for 2015-2025, corporation tax averaged **2.52% of GDP**, business rates **1.07%**, and the two together **3.59%** (weighted by GDP across the period). These are receipts from the whole UK tax base, not the burden of listed companies alone.

The key correction from rereading 517c §9 is that **0.68% of GDP is the levy average when charged in full from year one; the phased-to-retirement version averaged only 0.12% of GDP over years 1-100** in the cited older-council, one-seed comparison. The top-up reached 1.1-1.6% of GDP in years 91-100 in the inspected steep-curve cells. The 0.12% result is the relevant warning for the stated policy of phasing the levy with corporation tax retirement, but it is not a current definitive run.

## Annual receipts comparison

ONS series used:
- Corporation tax: ACCD, “Current receipts: Taxes on income: Corporation tax: £m CPNSA”.
- Business rates: CUKY, “Current receipts: Taxes on production: Business rates (NNDR): £m CPNSA”.
- GDP: BKTL, “Gross Domestic Product at market prices: CP: NSA £m”.

All three series are annual calendar-year figures in current prices. The ratios below are calculated from the published ONS values. Figures are £bn, rounded to three decimals; GDP shares are rounded to two decimals.

| Year | Corporation tax | Business rates | GDP | CT / GDP | Rates / GDP | Combined / GDP |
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
| 2025 | 87.413 | 30.017 | 3,048.107 | 2.87% | 0.98% | 3.85% |

**2015-2025 weighted averages:** Corporation Tax 2.52% GDP; business rates 1.07% GDP; combined 3.59% GDP. These are ratios of summed receipts to summed GDP, not unweighted averages of annual percentages.

### Interpretation

- Corporation Tax is the larger of the two streams. Business rates are a material additional stream, but they are not paid only by companies: the tax applies to non-domestic occupiers and includes third-sector and public-sector property as well as business premises.
- The 2020 business-rates fall is visible in the annual series and reflects pandemic relief and collection effects. The ONS series is therefore preferable to treating gross rateable liability as actual receipts.
- If the levy is intended to replace both streams, the aggregate receipt benchmark is about 3.6% of GDP. If it is intended to replace Corporation Tax alone, the benchmark is about 2.5% of GDP.
- The model's phased levy average of 0.12% GDP is about 4.8% of the Corporation Tax benchmark and 3.3% of the combined benchmark. The unphased 0.68% GDP average is about 27% and 19% respectively. These are scale comparisons, not proof of an equivalent company burden: the tax bases, remitters and periods differ.
- The levy top-up's 1.1-1.6% GDP in years 91-100 is a late-period result, not a 100-year average and not evidence that the early transition is funded at the current tax-receipt level.

## Listed-company market value

ONS's 2024 ownership survey gives an especially relevant series: total market value of ordinary shares in UK-incorporated companies listed on the London Stock Exchange. The total is estimated from Euroclear data covering companies representing roughly 80% of UK share value, with adjustments for beneficial ownership.

| Year-end | UK quoted share value (£bn) | GDP (£bn) | Market value / GDP |
|---|---:|---:|---:|
| 2014 | 2,000.8 | 1,877.0 | 106.6% |
| 2016 | 2,040.3 | 2,005.5 | 101.7% |
| 2018 | 1,971.7 | 2,178.1 | 90.5% |
| 2020 | 2,168.5 | 2,131.7 | 101.7% |
| 2022 | 2,417.8 | 2,590.8 | 93.3% |
| 2024 | 2,535.7 | 2,905.0 | 87.3% |

Values are ONS biennial snapshots, not annual returns. The total market value rose 26.7% from 2014 to 2024, while the market-value/GDP ratio fell from 106.6% to 87.3%. The 2024 market-value base is therefore close to, but somewhat above, the model's 84.1%-of-GDP anchor. The intervening variation also shows why a fixed market-cap/GDP ratio should be treated as an assumption rather than a historical constant.

The snapshot series cannot be used directly as an annual price-return series. It changes with prices, new listings, delistings, issuance, buybacks, mergers and other changes in the listed-company population. It is nevertheless a better check on the model's market-cap scale than the capital total-return proxy that includes dividends and housing.

### Ownership cross-check

The ONS 2024 survey reports that overseas beneficial owners held **58.8%** of UK quoted shares at end-2024, up from 57.7% in 2022. UK-resident individuals held 11.6%; the rest of the domestic share is held by other domestic sectors. The model's 41.2% domestic / 58.8% foreign split in the 517c hand case therefore matches the ONS's 2024 broad domestic/foreign split. That supports the ownership-share input, but it does not validate the levy rates applied to foreign owners or the assumed identification split.

## Correction to the previous S1 note

OA-20261226-09 incorrectly described the 0.7% GDP figure as “before any top-up” without distinguishing the full-from-year-one and phased cases. 517c §9 says:
- full from year one: about **0.68% GDP** average;
- coupled to tax retirement: **0.12% GDP** average over years 1-100, in an older-council, one-seed comparison;
- with the top-up, the inspected steep-curve cells reached **1.1-1.6% GDP in years 91-100**.

Use these labels in any further comparison. Do not treat 0.12% as a current definitive result: 517c itself says the current-policy dependence has not been measured.

## What this establishes

1. There is now a defensible 11-year aggregate receipts comparison: 2015-2025, calendar years, current prices, ONS current receipts and GDP.
2. The current combined Corporation Tax and business-rates receipt benchmark is about 3.6% GDP, but that is not the same as the direct burden on listed companies.
3. The current model's phased levy result is much smaller than the existing receipts benchmark. The equal-burden assumption is therefore not supported by the current model outputs; if anything, the model currently shows a substantial revenue gap.
4. The model's 84.1% GDP market-cap anchor is in the vicinity of the 2024 ONS UK-quoted-share market value (87.3% GDP), but the historic ONS snapshots show meaningful variation.
5. The foreign-holder share input is supported by ONS's 2024 ownership estimate; the foreign levy rates, identification split, behavioural response and economic incidence remain unvalidated.

## Remaining limits

- The receipts series does not identify the share of Corporation Tax paid by LSE-listed firms, or the share of business rates paid by them.
- Business rates apply to non-domestic property occupiers and owners, not only companies. The aggregate series cannot be called a company-only tax burden.
- The ONS share-value series is biennial and is a market-size measure, not a price-return series. A true annual levy back-test still needs an annual GBP price-return or market-cap-change series with corporate actions and new issues handled.
- The 0.12% GDP phased-levy result comes from an older council and one seed. The current-policy model must rerun the coupled levy before a definitive replacement claim is made.
- The incidence findings in OA-20261226-10 remain separate: statutory payments do not establish who ultimately bears the tax.

### Proposed references for the project bibliography

- ONS, Public Sector Finances time series ACCD, Corporation Tax current receipts, accessed 26 December 2026.
- ONS, Public Sector Finances time series CUKY, Business rates (NNDR) current receipts, accessed 26 December 2026.
- ONS, UK Economic Accounts time series BKTL, GDP at market prices, accessed 26 December 2026.
- ONS, Ownership of UK quoted shares: 2024, 29 January 2026, especially Table 13.
- ONS, Ownership of UK quoted shares: 2024, 29 January 2026, main points and data-quality section.
