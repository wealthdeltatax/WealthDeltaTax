---
id: OA-20261215-01
type: brief-deliverable
question: What evidence supports the UK and global asset-base sizes and the return-to-size elasticity used in 413c?
in-reply-to: 422r
supersedes: none
repo-commit: 49ba20df
sources: https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/bulletins/nationalbalancesheet/2025 (read 2026-12-15); https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/bulletins/thenationalbalancesheetandcapitalstockspreliminaryestimatesuk/2026/previous/ (read 2026-12-15); https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/nitf/ukea (read 2026-12-15); https://www.sifma.org/research/reports/fact-book (read 2026-12-15); https://www.msci.com/research-and-insights/paper/real-estate-market-size (read 2026-12-15); https://www.nbim.no/en/news-and-insights/reports/2025/annual-report-2025/web-report-annual-report-2025/ (read 2026-12-15); https://www.nbim.no/en/investments/investment-areas/ (read 2026-12-15); https://www.gpif.go.jp/en/performance/annual_report_fiscal_year_2024.pdf (read 2026-12-15); https://www.calpers.ca.gov/documents/calpers-trust-level-review-as-of-december-31-2025/download (read 2026-12-15); https://www.temasek.com.sg/en/news-and-resources/news-room/news/2025/temasek-net-portfolio-value-grows-to-record-high-of-434-billion (read 2026-12-15); https://yearinreviewfy26.futurefund.gov.au/annual-performance.html (read 2026-12-15); https://www.aqr.com/Insights/Research/Working-Paper/Is-Bigger-Better-Size-and-Performance-in-Pension-Plan-Management (read 2026-12-15); https://www.sciencedirect.com/science/article/pii/S0261560616300274 (read 2026-12-15); https://pubs.aeaweb.org/doi/abs/10.1257/0002828043052277 (read 2026-12-15); https://academic.oup.com/rof/article/24/3/677/5540328 (read 2026-12-15); repo: results/413c-fund-return-asset-base/report.md, map.md, tables.md, summary_*.json; results/401c-return-size/report.md; model-specs/returns-method.md, returns-gap.md; data/input-register/inputs.json (main 49ba20df)
verified: read-only
confidence: medium
status: new
---

## Answer

**The UK household net-wealth base is around £10.8tn, while global listed equity and fixed-income markets together were about $318.5tn at end-2025; neither figure validates the 413c B0 values of 40, 81 and 145 times UK GDP as direct equivalents. There is no defensible empirical estimate of z over the model's 5–30% market-share stress range.** Evidence from large pension funds mostly shows economies of scale at observed sizes; evidence of diseconomies is strongest for active strategies trading less-liquid assets. Neither body of evidence identifies the return curve for a sovereign fund owning a material fraction of global markets.

The evidence favours treating z = 0.2, 1 and 5 as hypothetical stress settings, not as an evidenced interval or calibrated central estimate. It also favours separating the investment universe by asset class and liquidity rather than applying one elasticity to a single aggregate base.

## Evidence

### 1. UK asset base: three different, non-interchangeable measures

| Measure | Value and vintage | Grade | What it measures / limitation |
|---|---:|---|---|
| UK household net worth | £10.8tn, 2025 | reported | ONS national balance sheet; closest broad national-account proxy for an individual wealth-tax base, but not identical to the model's taxable lines |
| UK total economy net worth | £13.3tn, 2025 | reported | Includes all sectors, not just wealth owned by individuals |
| Household gross financial assets | £6.639tn, 2025 | reported | Gross financial assets, not net wealth; do not add to household net worth |

ONS's 2025 preliminary national-balance-sheet estimates report household net worth of £10.8tn and total UK net worth of £13.3tn. The household total is composed approximately of £4.5tn non-produced assets, £2.1tn produced assets and £4.3tn financial net worth (reported; ONS 2026 preliminary release, household and national balance-sheet sections). The ONS household financial-assets time series reports £6,639,471m for 2025 (reported; series NITF, current-price £m, UKEA release 30 September 2026).

Sources:
- https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/bulletins/thenationalbalancesheetandcapitalstockspreliminaryestimatesuk/2026/previous/
- https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/nitf/ukea

The £10.8tn household net-worth measure includes housing/land, produced assets and net financial wealth. It is a useful first proxy for the broad individual wealth base, but the model's tax base needs to be matched to the ownership and valuation rules: pension entitlements, owner-occupied housing, business equity, trusts, debts and assets held through companies must be treated consistently. The £13.3tn whole-economy number is not a suitable substitute for an individual tax base. Gross financial assets are a separate balance-sheet measure and cannot be added to net worth without reconciling liabilities and inter-sector positions.

The older 413c base settings (B0 = 40, 81 and 145 UK GDPs) are much larger than these two UK net-worth aggregates. I could not find a reproducible definition in the cited 413c report or map that maps each B0 directly to a UK statistical series. Treat the three B0 values as scenario denominators until their original web-read definitions are recovered. Do not label B0=40 as UK household wealth, or B0=81/145 as specific global universes, without that reconciliation.

### 2. Global investable markets

| Market | Latest value | Grade | Coverage |
|---|---:|---|---|
| Global equity market capitalisation | $157.8tn, 2025 | reported | Listed equities |
| Global fixed-income securities outstanding | $160.7tn, 2025 | reported | Debt securities outstanding |
| Listed equity + fixed income | $318.5tn, 2025 | derived | Arithmetic sum of the two SIFMA series; broad public securities denominator |
| Professionally managed global real estate | $13.5tn, 2025 | reported | Institutional investment property universe; not all property |

SIFMA's 2026 Capital Markets Fact Book reports 2025 global equity market capitalisation of $157.8tn and fixed-income securities outstanding of $160.7tn. Their sum is $318.5tn (derived). MSCI's 2026 market-size research reports $13.5tn of global commercial property managed by institutional investors for investment returns in 2025. This property measure is not additive to the securities total without adjustment: listed property companies/REITs are already represented in equity capitalisation, and property financing can be represented in debt securities.

Sources:
- https://www.sifma.org/research/reports/fact-book
- https://www.msci.com/research-and-insights/paper/real-estate-market-size

These figures give a defensible public-markets scale comparator, not a single complete global wealth base. The WDT fund may hold equities, bonds, real estate, infrastructure and private assets, but market values overlap and differ in liquidity and capacity. A global personal-wealth measure is conceptually closer to a broad household wealth stock, but it is not the same thing as an investable securities universe. UBS's 2026 release says its analysis covers 56 markets representing over 92% of world wealth, but the public release page read here does not state a global total suitable for this table.

### 3. What the largest funds demonstrate

| Fund | Reported scale and date | Return / portfolio evidence | What it establishes |
|---|---|---|---|
| Norway GPFG | NOK 21,268bn, end-2025 | 4.3% annual net real return since 1998 after inflation and management costs; 71.3% equities, 26.5% fixed income | A very large diversified global investor can operate at scale; not evidence for 20% market ownership |
| Japan GPIF | JPY 249,782bn, end-FY2024 (March 2025) | 4.20% annual rate since FY2001; 0.71% in FY2024 | Another large, diversified pension portfolio |
| CalPERS | $600.2bn, 31 Dec 2025 | 8.3% 10-year total return; 1.4x 30-day Tier 1 stress liquidity coverage | Large pool with explicit liquidity monitoring |
| Temasek | S$434bn, 31 Mar 2025 | 7% 20-year and 5% 10-year total shareholder return | Large global direct-investment portfolio; not a pure passive market portfolio |
| Australia's Future Fund | A$289.7bn, 30 Jun 2026 | 9.0% 10-year return; mandate CPI + 4–5% | Large sovereign fund with an explicit long-term return objective |

Sources:
- GPFG: https://www.nbim.no/en/news-and-insights/reports/2025/annual-report-2025/web-report-annual-report-2025/
- GPIF: https://www.gpif.go.jp/en/performance/annual_report_fiscal_year_2024.pdf
- CalPERS: https://www.calpers.ca.gov/documents/calpers-trust-level-review-as-of-december-31-2025/download
- Temasek: https://www.temasek.com.sg/en/news-and-resources/news-room/news/2025/temasek-net-portfolio-value-grows-to-record-high-of-434-billion
- Future Fund: https://yearinreviewfy26.futurefund.gov.au/annual-performance.html

NBIM says the GPFG owns on average about 1.5% of all listed companies (reported; its investment-areas page, values at 30 June 2026). This is the clearest observed market-share comparator found. It is far below the 5–30% market-share region explored by 413c. The GPFG's end-2025 annual report also reports management costs of 0.05% of assets under management over 2013–2025. Its 4.3% net real return since 1998 is not directly comparable with the WDT model's 4.74% historical arithmetic mean: the currencies, return definition, asset mix, period and cost treatment differ.

Other funds' total AUM cannot be translated into a share of the same investable universe without asset-class holdings and consistent market denominators. They are evidence that hundreds of billions or trillions can be managed, not evidence that a single fund can hold 20% of every market and retain its current return.

### 4. Evidence on returns and fund size

**Positive scale effects in pension funds.** Dyck and Pomorski's *Is Bigger Better? Size and Performance in Pension Plan Management* (AQR-hosted 2011 working paper) finds that the largest defined-benefit pension plans outperform the smallest by 43–50 basis points per year. The authors attribute part of the effect to greater internal management and the ability to access alternatives. This is a result within their pension-plan sample, not a result at 5–30% of global market ownership.

Source: https://www.aqr.com/Insights/Research/Working-Paper/Is-Bigger-Better-Size-and-Performance-in-Pension-Plan-Management

A 2016 study of Dutch pension funds finds that a fund ten times larger has, on average, 7.67 basis points lower annual investment costs. It reports no evidence of diminishing cost economies for very large pension funds, although it finds diseconomies in performance fees for some alternative classes. This is cost evidence, not proof that gross investment returns are scale-independent.

Source: https://www.sciencedirect.com/science/article/pii/S0261560616300274

**Negative scale effects in less-liquid active strategies.** Chen, Hong, Huang and Kubik (2004), *Does Fund Size Erode Mutual Fund Performance?*, find that active mutual-fund returns decline with fund size, with the strongest effect among funds investing in small and illiquid stocks. They also find that performance does not deteriorate with the size of the wider fund family, indicating that organisational structure matters.

Source: https://pubs.aeaweb.org/doi/abs/10.1257/0002828043052277

A study of international mutual funds finds that trading in more crowded markets is associated with a larger subsequent performance drag: its reported interaction implies around 6 basis points lower subsequent-quarter returns for a one-standard-deviation increase in active ownership in markets where active funds own 1% of assets, versus 29 basis points where they own 5%. The mechanism is trading/market crowding, not simply the stock of assets held.

Source: https://academic.oup.com/rof/article/24/3/677/5540328

**Synthesis:** the literature does not support a universal monotonic return penalty as a function of total AUM. Scale can reduce costs and improve access to investments, while active trading in illiquid markets can erode returns. Portfolio composition, turnover, market depth, internal capability and organisational design matter. These studies do not estimate the WDT parameter z.

### 5. What 413c actually tests

The 413c report states: “The fund's share s = fund / base lowers the mean return by (r0 - g) x (1 - (1 - s)^(1/z)).” The report defines the share as fund divided by the external asset base. A smaller z creates a sharper return reduction as the fund's share rises; a larger z makes the reduction gentler.

The 413c report used one seed (20261118), 1,000 paths and a 300-year horizon. It says that with z=5 the fixed-return results hold to roughly 20% of the base in situation a and 35% in b at year 100; with z=1, roughly 10% and 17%; with z=0.2, the results move materially even below 3% and 5%. These are model outputs, not empirical market-capacity limits.

For a concrete reading of the stored per-path outputs, the table below gives median fund share at years 50 / 100 / 300 for the 2.5% base-growth case. Each cell is a percentage. It is the unreactive council; the asset-share path is common to the council setting in the stored driver outputs. These are scenario results, not estimates of actual future market share.

| Situation a: B0 (UK GDPs) | z=0.2 | z=1 | z=5 |
|---|---:|---:|---:|
| 40 | 6.1 / 10.3 / 4.4 | 6.6 / 15.0 / 40.1 | 6.8 / 16.9 / 78.3 |
| 81 | 3.2 / 6.3 / 8.8 | 3.3 / 8.0 / 35.8 | 3.4 / 8.5 / 67.4 |
| 145 | 1.8 / 4.0 / 9.8 | 1.9 / 4.6 / 30.6 | 1.9 / 4.8 / 53.7 |

| Situation b: B0 (UK GDPs) | z=0.2 | z=1 | z=5 |
|---|---:|---:|---:|
| 40 | 8.9 / 15.4 / 15.0 | 10.0 / 24.4 / 56.5 | 10.3 / 29.1 / 96.8 |
| 81 | 4.7 / 9.7 / 15.8 | 5.0 / 13.5 / 51.5 | 5.1 / 14.8 / 91.0 |
| 145 | 2.7 / 6.4 / 15.5 | 2.8 / 7.9 / 45.2 | 2.9 / 8.4 / 79.2 |

The year-300 shares are not a simple capacity ceiling: they can fall where the fund itself has been depleted by weak returns and shortfalls. The report also says the base-growth and return blocks were not crossed, and the asset-base block used one base and one elasticity for all assets. This means the current sweep is a useful stress test, but it is not a calibrated model of market impact.

Repo evidence (read-only, main commit 49ba20df):
- results/413c-fund-return-asset-base/report.md, “Against the asset base”: “The fund's share s = fund / base lowers the mean return by (r0 - g) x (1 - (1 - s)^(1/z)).”
- results/413c-fund-return-asset-base/report.md, “Read with care”: “One seed.”
- results/413c-fund-return-asset-base/report.md, “Read with care”: “The asset-base block was not crossed with the return or wealth axes.”
- results/413c-fund-return-asset-base/run.py: B0 grid is (40.0, 81.0, 145.0) UK GDPs; growth grid is 1.57%, 2.50%, 3.00%; z grid is 0.2, 1.0, 5.0.
- results/413c-fund-return-asset-base/summary_a_unreactive_base.json and summary_b_unreactive_base.json: the year 50, 100 and 300 median shares used above.
- results/401c-return-size/report.md: the fixed-return comparison and the return-floor stress.
- model-specs/returns-method.md and model-specs/returns-gap.md: historical return series and its limits; the return mean is not a global institutional-fund size study.

## What I could not check

- I could not recover the exact original source definitions for 413c's B0 = 40, 81 and 145 UK-GDP denominators. The brief's early check should therefore record them as not confirmed until the original URLs or calculations are recovered.
- I did not find a study estimating the return elasticity z for a fund at 5%, 10%, 20% or 30% of a broad global securities/property universe. Existing fund studies cover much smaller and more specialised samples.
- The GPFG's 1.5% listed-company ownership is a portfolio-wide average; it does not disclose a comparable global market-share measure for every asset class or the marginal return impact of increasing ownership.
- I did not derive a UK WDT-taxable-wealth total from the ONS balance sheet. That requires matching the WDT ownership, debt, pension, housing and business-equity definitions to national accounts.
- The market values have different dates and definitions. The global market data are 2025; the ONS household financial-asset series is 2025; the ONS national balance sheet is a preliminary 2025 estimate. They are useful scale anchors, not one perfectly synchronised stock-flow dataset.

## Suggested next step

For run 10, keep z = 0.2, 1 and 5 as explicitly hypothetical stress cases, not as a probability range. Add evidence-led market-share anchors around observed institutional ownership (the GPFG's approximately 1.5% of listed companies), and report shares separately for listed equity, fixed income, professionally managed real estate and private/alternative assets. Have the next specialist research task identify the relevant market-impact and capacity measures for each asset class: annual turnover, fund trading as a share of market volume, ownership concentration, liquidity and the ability to use passive/internal management. Do not turn the pension-fund scale studies into a higher z without a direct calibration. First reconcile the B0 denominators with their original sources; if that cannot be done, replace the labels with the new sourced base definitions and retain the old B0 cases only as legacy sensitivity cases.
