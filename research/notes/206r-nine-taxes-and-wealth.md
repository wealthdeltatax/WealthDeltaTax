# 206r: Nine taxes against GDP and wealth, and the per-tax link to wealth

Accessed 2026-11-29; completed 2026-11-29 (brief 206r, Agent 2). Extends `174r-retired-tax-trends.md` and brief 175r with income tax, National Insurance and VAT, and measures each tax's link to household wealth, house prices and equity prices. **Descriptive evidence only; no recommendation on indexation** (the author's call).

Status: complete. All numbers regenerate from `research/tables/174r-evidence/` (section 8).

## 1. Summary

- **Nine taxes, one method.** Income tax, NI and VAT are now in the same series and statistics files as the six retired taxes (cash basis, IFS workbook, outturn 1978-79 to 2020-21, 43 years). First three against last three outturn years, share of GDP: income tax 9.22 to 8.88, NI 5.20 to 6.50, VAT 3.38 to 5.57 (these reproduce the guru's table of 2026-11-29).
- **Neither rule fits the nine as a group.** Eight of the nine moved by more than 0.15 points between the first and last three years; only inheritance tax stayed within it (+0.06), and council tax (+0.30) and business rates (-0.49) moved in opposite directions. See section 3.
- **The link to wealth is weak and tax-specific.** On the common window (tax years 2000-01 to 2020-21, n = 21) the annual change in a tax's share has a 95% HAC interval excluding zero in 14 of 81 regressions against household wealth to GDP, house prices to GDP and equity prices to GDP, where about 4 are expected by chance; 7 qualify on both the common and the own window with a positive slope and r-squared of at least 0.15. They are inheritance tax (wealth, r +0.50 lag 0 and +0.51 lag 1), capital gains tax (wealth and equity, lag 1, r +0.65 and +0.64), stamp duties (equity, lag 0, +0.64), income tax (wealth, lag 1, +0.44) and National Insurance (wealth, lag 0, +0.50). Corporation tax, business rates, council tax and VAT have no qualifying link.
- **Shared denominator.** Tax shares and the wealth ratios both divide by nominal GDP. Nominal GDP growth alone has an interval excluding zero for corporation tax, stamp duties, council tax and VAT, so those links, and the VAT and corporation tax non-links, are not clean evidence about wealth. Section 5.
- **Steps.** The largest year-on-year steps are policy-driven for income tax (1979-80, -0.87 points), VAT (1979-80, +0.88), business rates (2020-21, -0.44, pandemic reliefs) and capital gains tax (2009-10, -0.34, forestalling reversal); for NI the largest cash step (+0.54, 2007-08) has no counterpart on the national accounts basis (-0.02) and the largest documented policy step is the 2016-17 contracting-out change (+0.29, OBR: about 0.3). 2020-21 (pandemic) is the largest step for business rates and VAT and the second largest for income tax and NI. Section 4.
- **Per-tax answer, descriptive** (section 6): capital gains tax, inheritance tax, stamp duties, income tax and NI co-move in sign with a wealth-type measure; corporation tax, business rates, council tax and VAT do not; inheritance tax alone is also near a fixed share.

## 2. Sources, bases and samples

- **Tax shares.** `data/rates/Revenue composition spreadsheet.xlsx` (IFS, "Composition of UK revenue"; read only), sheet `% GDP (cash)` rows: income tax 4, NICs 8, VAT 9 (the six as in 174r). The national accounts sheet (rows 4, 21, 22) is held for the three new taxes in the same CSV and used only for the cash-against-national-accounts comparison (3.2). Series are percent of GDP, four decimals; outturn years only (the sheet's own flag); forecasts (2021-22 to 2027-28, OBR EFO March 2023 and later) are in the CSV and not in any statistic. Sheet notes for the new rows: income tax before 1999-00 is from private correspondence and not consistent with ONS series RURC (note row 82); NICs before 1999-00 from private correspondence, excludes the NI surcharge (rows 64, 88); VAT net of refunds to other parts of government, before 1999-00 consistent with ONS series EYOO (rows 65, 89; on the national accounts sheet the refunds are shown separately, row 74).
- **GDP.** The workbook's own implied nominal GDP: tax in GBP bn (sheet `Composition (cash)`) divided by its share. The four rows used (income tax, NICs, VAT, total HMRC) imply the same GDP for every outturn year (largest disagreement 0.0000 bn, `gdp-implied.csv`); 965.5 bn in 1978-79, 2,086.5 bn in 2020-21.
- **Household wealth.** ONS UK National Balance Sheet, total net worth of households and NPISH (S.14+S.15, B.90, end-year stock, GBP m, series CGRC) from `data/uk-wealth-tables/097r/ons_nbs_household_stocks_annual.csv`, 1997 to 2025, divided by the GDP of the financial year that starts in the same calendar year. Wealth to GDP is 3.18 in 1997, 4.28 in 2007, 3.79 in 2008, 4.28 in 2012 and 5.44 in 2020. **Overlap with outturn tax years: 1997-98 to 2020-21, 24 years** (the 2021-22 onwards values are forecasts). The series includes pension entitlements on the national accounts basis and non-financial assets; it is not the WAS wealth of the household-flow work. It differs from the 453% (2007) in `174r-wealth-saving-evidence.csv`, a published chart figure of a different measure; not reconciled here.
- **House and equity prices.** JST release 6 UK, as in 174r: `hpnom` and the cumulated `eq_capgain`, each divided by JST nominal GDP (`data/jst/jst_r6.json`, ends 2020), scaled to 1.0 in 2010 for the level regressions. 1978 to 2020. House prices are used as a rough proxy for council tax, business rates and property transaction taxes; no commercial property or land series is held.
- **Matching.** Financial year 20XX-YY is matched to calendar year 20XX (as 174r). Lag k = 0, 1, 2 relates the share of financial year y to the driver of calendar year y minus k (the driver leads). Forms: the share on the driver's level; the annual change in the share (points) on the annual log change of the driver.
- **Windows.** *Common*: tax years 2000-01 to 2020-21 for every driver, lag and form (n = 21), so the three drivers are compared on the same years. *Own*: every year with both series (wealth n = 21 to 24; house and equity n = 42 to 43).
- **Inference.** OLS slope with the classical interval and a Newey-West (Bartlett, lag floor(4(n/100)^(2/9))) interval, t critical value on n-2 degrees of freedom. "Excludes zero" uses the HAC interval, which is still optimistic at n of 21 to 43.

## 3. The nine taxes: level, trend, volatility, extremes (cash basis, outturn 1978-79 to 2020-21)

Source: `retired-tax-stats.csv` (rows per tax and basis; fields as 174r), from `retired-tax-gdp-annual-full.csv`. Percent of GDP. Verdict by the 174r rule (change of 0.15 points or less is "about steady").

| Tax | first 3 yrs | last 3 yrs | change | lowest (year) | highest (year) | trend, pts per decade | volatility (sd of annual change) | verdict (174r rule) |
|---|---:|---:|---:|---|---|---:|---:|---|
| Corporation tax (total) | 1.91 | 2.56 | +0.65 | 1.64 (1981-82) | 3.41 (1989-90) | +0.07 | 0.273 | rose |
| Capital gains tax | 0.19 | 0.46 | +0.28 | 0.09 (1993-94) | 0.53 (2020-21) | +0.05 | 0.080 | rose |
| Inheritance tax | 0.18 | 0.24 | +0.06 | 0.15 (2009-10) | 0.26 (2020-21) | +0.01 | 0.017 | about steady |
| Stamp duties (total) | 0.24 | 0.70 | +0.46 | 0.17 (1992-93) | 0.90 (2007-08) | +0.14 | 0.095 | rose |
| Business rates | 1.75 | 1.26 | -0.49 | 0.96 (2020-21) | 2.11 (1982-83) | -0.14 | 0.117 | fell |
| Council tax | 1.32 | 1.62 | +0.30 | 1.05 (1991-92) | 1.75 (2020-21) | +0.06 | 0.101 | rose |
| Income tax (gross of credits) | 9.22 | 8.88 | -0.34 | 7.47 (1993-94) | 9.93 (2006-07) | +0.14 | 0.348 | fell |
| National Insurance | 5.20 | 6.50 | +1.30 | 4.96 (1993-94) | 6.88 (2020-21) | +0.24 | 0.203 | rose |
| VAT | 3.38 | 5.57 | +2.20 | 2.55 (1978-79) | 6.07 (2018-19) | +0.45 | 0.320 | rose |

The six retired taxes together are 5.60 to 6.85 (174r). Income tax, NI and VAT together are 17.79 to 20.96 (first three to last three), a rise of 3.17 points against the six's 1.25.

### 3.2 Cash against national accounts for the three new taxes
National accounts basis from 1999-00 (outturn to 2021-22). Both bases are given and not mixed; the cash rows are the ones used in sections 4 to 6.

| Tax | cash first 3 / last 3 (1978-81 / 2018-21) | national accounts first 3 / last 3 (1999-2002 / 2019-22) | national accounts min (yr) | max (yr) |
|---|---|---|---|---|
| Income tax (gross of credits) | 9.22 / 8.88 | 9.39 / 9.18 | 8.56 (2019-20) | 10.03 (2007-08) |
| National Insurance | 5.20 / 6.50 | 5.48 / 6.73 | 5.25 (2002-03) | 6.92 (2020-21) |
| VAT | 3.38 / 5.57 | 5.34 / 5.91 | 4.71 (2009-10) | 6.13 (2018-19) |

The two bases differ most for NI in 2007-08 (cash step +0.54, national accounts -0.02; section 4). Income tax falls on the national accounts basis over 1999-2021 (-0.30 points a decade) and rises on the cash basis over 1978-2021 (+0.14): different windows, not compared further here.

## 4. Step sizes: year-on-year changes and the largest policy-driven step per tax

Annual change in the share (points of GDP, cash basis, outturn, 42 changes each): `tax-steps.csv`; the cause table is `tax-step-causes.csv` (cause text and status per row). Status: `hansard-read` and `obr-read` are statements read for this brief on 2026-11-29; `via-174r` is the OBR statement as recorded in `174r-retired-tax-trends.md` section 4 and not re-read; `basis` means visible in the data; `none` means no source read states a cause and none is inferred. The workbook's own footnotes state sources and definitions, not causes of single years.

| Tax | median abs change | 90th pct abs change | largest step (pts, into year) | largest step with a documented policy cause (pts, into year) | cause and status |
|---|---:|---:|---|---|---|
| Corporation tax (total) | 0.231 | 0.427 | -0.607 into 1991-92 | -0.227 into 2008-09 | largest: not stated in the workbook notes or in the OBR pages read [none]; policy: OBR: onshore corporation tax fell 0.6 points of GDP in 2008-09 "partly following" the main rate cut from 30% to 28% [via-174r] |
| Capital gains tax | 0.038 | 0.123 | -0.336 into 2009-10 | -0.336 into 2009-10 | largest: OBR: the sharp 2009-10 base fall reflects the financial crisis and the unwinding of forestalling around the abolition of taper relief [via-174r]; policy: as above (forestalling reversal after the 2008 rate and taper-relief change) [via-174r] |
| Inheritance tax | 0.009 | 0.026 | -0.065 into 2008-09 | none found | largest: not stated in the sources read; OBR (via 174r) attributes the later rise to asset prices and the frozen nil-rate band, which is a drift, not a step [none]; policy: no step with a documented policy cause found [none] |
| Stamp duties (total) | 0.051 | 0.126 | -0.396 into 2008-09 | none found | largest: OBR: property prices and transactions fell in the financial crisis (market, not policy) [via-174r]; policy: no step with a documented policy cause found in the sources read [none] |
| Business rates | 0.044 | 0.193 | -0.437 into 2020-21 | -0.437 into 2020-21 | largest: pandemic reliefs (174r note: 0.96 in 2020-21) [via-174r]; policy: as above [via-174r] |
| Council tax | 0.038 | 0.121 | -0.482 into 1991-92 | none found | largest: not stated in the workbook notes; the sheet label spans domestic rates, community charge and council tax, so a regime change is possible but is not documented in the notes read [none]; policy: no step with a documented policy cause found in the sources read [none] |
| Income tax (gross of credits) | 0.233 | 0.566 | -0.865 into 1979-80 | -0.865 into 1979-80 | largest: June 1979 Budget: basic rate cut from 33% to 30%, top rate on earned income from 83% to 60%, higher-rate threshold from 8,000 to 10,000 pounds (the same Budget raised VAT, see VAT). The sheet states that pre-1999-00 income tax comes from private correspondence and is not consistent with ONS series RURC [hansard-read]; policy: as above [hansard-read] |
| National Insurance | 0.130 | 0.337 | +0.542 into 2007-08 | +0.285 into 2016-17 | largest: cash-basis step with no counterpart on the national accounts basis (see basis_note): a timing difference between the two sheets, not a rate change [basis]; policy: OBR: abolition of the contracting-out rebate raised receipts by around 0.3 points of GDP in 2016-17 [obr-read] |
| VAT | 0.111 | 0.619 | -0.902 into 2020-21 | +0.881 into 1979-80 | largest: OBR: consumer spending fell more steeply than GDP in the pandemic (receipts fell in cash and as a share of GDP); a deferral scheme and a 5% rate for hospitality from July 2020 also applied [obr-read]; policy: June 1979 Budget: one unified VAT rate of 15% in place of two rates, effective the following Monday (18 June 1979 by inference from the statement date) [hansard-read] |

Reading the table. For income tax and VAT the largest steps are the same June 1979 Budget (basic rate 33% to 30%; two VAT rates replaced by one at 15%, from 18 June 1979 by inference from the statement date) and the 2020-21 pandemic. The corporation tax step in 2008-09 (-0.23 on the workbook's total cash series) is smaller than the OBR's -0.6 for onshore corporation tax in the same year quoted in 174r, which is a different series (OBR onshore, accruals); not reconciled. 2020-21 is the largest step for business rates and VAT and the second largest for income tax (+0.69; OBR: PAYE receipts rose "more sharply as a share of GDP", largely pandemic-related measures such as the furlough scheme, and high-paying sectors were less affected) and NI (+0.52, no cause read). The share also moves because nominal GDP fell in 2020-21 (`gdp-implied.csv`).

## 5. The link to wealth: household wealth, house prices and equity prices against GDP

Descriptive. 81 common-window change regressions per form (nine taxes, three drivers, three lags); 81 common-window change regressions, 14 with a HAC interval excluding zero (about 4.0 expected by chance), 7 qualifying on both windows with a positive slope and r2 of at least 0.15. A star marks a HAC 95% interval that excludes zero. n = 21 in every cell of 5.1; the full intervals, OLS intervals, slopes, r-squared and slope per standard deviation are in `tax-wealth-links.csv` (378 rows).

### 5.1 Annual changes, common window (tax years 2000-01 to 2020-21), correlation of the change in the share with the log change of the driver

| Tax | wealth/GDP lag 0 | lag 1 | lag 2 | house/GDP lag 0 | lag 1 | lag 2 | equity/GDP lag 0 | lag 1 | lag 2 | GDP growth lag 0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Corporation tax (total) | -0.12 | +0.41 | -0.14 | -0.04 | +0.21 | +0.19 | +0.33 | +0.44* | -0.16 | +0.44* |
| Capital gains tax | -0.34 | +0.65* | -0.02 | +0.15 | +0.18 | -0.21 | -0.38 | +0.64* | +0.10 | +0.11 |
| Inheritance tax | +0.50* | +0.51* | -0.14 | +0.46 | +0.07 | +0.02 | +0.33 | +0.42* | -0.17 | +0.07 |
| Stamp duties (total) | +0.43 | +0.12 | +0.11 | +0.22 | -0.06 | +0.19 | +0.64* | +0.24 | -0.21 | +0.42* |
| Business rates | -0.61 | -0.11 | +0.43 | -0.44 | +0.09 | +0.01 | -0.07 | -0.17 | +0.43 | +0.61 |
| Council tax | +0.27 | -0.32* | -0.01 | +0.32 | +0.24 | +0.16 | -0.37* | -0.29 | -0.15 | -0.64* |
| Income tax (gross of credits) | +0.17 | +0.44* | -0.10 | +0.43 | +0.13 | +0.22 | -0.08 | +0.46* | -0.32* | -0.21 |
| National Insurance | +0.50* | -0.01 | +0.14 | +0.34 | +0.24 | +0.07 | +0.25 | +0.01 | -0.01 | -0.20 |
| VAT | -0.38 | +0.37* | +0.08 | -0.04 | +0.06 | -0.34 | -0.05 | +0.30 | +0.00 | +0.59* |

The last column is the control: the annual log change of nominal GDP itself (lag 0 only). Because every ratio has GDP below the line, a share that is a fixed number of pounds, or that does not follow GDP, moves against GDP growth, and the ratios inherit part of that.

### 5.2 Annual changes, each driver's own window
Wealth n = 21 to 23, house and equity n = 42.

| Tax | wealth/GDP (n 21-23) lag 0 | lag 1 | lag 2 | house/GDP (n 42) lag 0 | lag 1 | lag 2 | equity/GDP (n 42) lag 0 | lag 1 | lag 2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Corporation tax (total) | -0.12 | +0.47* | -0.14 | +0.13 | +0.11 | -0.07 | +0.24 | +0.37* | +0.12 |
| Capital gains tax | -0.30 | +0.59* | -0.02 | +0.21 | +0.15 | -0.14 | -0.34 | +0.53* | +0.07 |
| Inheritance tax | +0.48* | +0.52* | -0.14 | +0.30 | +0.01 | -0.01 | +0.30 | +0.37* | -0.02 |
| Stamp duties (total) | +0.46 | +0.24 | +0.11 | +0.16 | -0.14 | -0.01 | +0.53* | +0.24* | -0.00 |
| Business rates | -0.58 | -0.07 | +0.43 | -0.19 | -0.05 | +0.11 | +0.10 | -0.28 | +0.17 |
| Council tax | +0.30 | -0.30* | -0.01 | +0.23 | +0.35* | -0.02 | -0.16* | +0.05 | -0.22 |
| Income tax (gross of credits) | +0.28 | +0.48* | -0.10 | +0.09 | +0.19 | +0.26 | -0.05 | +0.28* | -0.20 |
| National Insurance | +0.47* | -0.08 | +0.14 | +0.07 | -0.01 | +0.02 | +0.08 | +0.02 | -0.04 |
| VAT | -0.35 | +0.39* | +0.08 | +0.06 | -0.05 | -0.33 | +0.05 | +0.05 | +0.12 |

### 5.3 Levels, common window (n = 21): slope of the share on wealth to GDP, lag 0
Two trending levels correlate spuriously, so the levels are shown for completeness and are not used for the answer in section 6. Slope in points of GDP per 1.0 of wealth to GDP (that is, 100 points of wealth to GDP).

| Tax | slope on wealth/GDP, lag 0 (pts of GDP per 1.0 of wealth/GDP) | HAC 95% interval | OLS 95% interval | r2 | slope per sd | levels corr with house/GDP | levels corr with equity/GDP |
|---|---:|---|---|---:|---:|---:|---:|
| Corporation tax (total) | -0.20 | -0.422 to +0.031 | -0.484 to +0.093 | 0.10 | -0.086 | (+0.20) | (+0.45) |
| Capital gains tax | +0.16 | +0.055 to +0.270 | +0.064 to +0.261 | 0.39 | +0.071 | (+0.17) | (-0.20) |
| Inheritance tax | +0.04 | +0.023 to +0.060 | +0.015 to +0.069 | 0.36 | +0.018 | (+0.37) | (+0.14) |
| Stamp duties (total) | +0.09 | -0.035 to +0.213 | -0.037 to +0.215 | 0.10 | +0.039 | (+0.30) | (+0.48) |
| Business rates | -0.17 | -0.376 to +0.042 | -0.276 to -0.058 | 0.35 | -0.073 | (-0.46) | (+0.13) |
| Council tax | +0.15 | +0.024 to +0.276 | +0.065 to +0.235 | 0.42 | +0.066 | (+0.56) | (-0.63) |
| Income tax (gross of credits) | -0.47 | -0.932 to +0.002 | -0.855 to -0.075 | 0.25 | -0.204 | (+0.34) | (+0.22) |
| National Insurance | +0.64 | +0.334 to +0.935 | +0.402 to +0.868 | 0.63 | +0.279 | (+0.57) | (-0.33) |
| VAT | +0.34 | -0.328 to +0.997 | -0.119 to +0.789 | 0.11 | +0.147 | (-0.19) | (-0.03) |

Levels correlations with house and equity ratios are in brackets for the same lag and window. All lags are in the CSV.

### 5.4 Policy-break caveat
No policy-break indicator is held. Every series in section 3 has documented rate, threshold or base changes (section 4), and a step in a share that coincides with a step in a price is attributed here to the price. The two windows give the same sign for most qualifying links but the sample is one country over 21 to 43 years with serial correlation; 14 of 81 against about 4 expected shows that something co-moves in a few taxes, not that any tax is proportional to wealth. The slopes (for example income tax +3.05 points of GDP per unit of log change in wealth to GDP at lag 1) are not effects to carry into a model.

## 6. Answer per tax (descriptive)

Rule, fixed before reading the results: a tax "co-moves with" a driver and lag if its annual-change regression has a HAC 95% interval excluding zero, a positive slope and r-squared of at least 0.15 on **both** the common and the own window. "Fixed share fits" only if no link qualifies and the first-to-last change is 0.15 points or less. Otherwise "neither". The rule is a convention of this note, labelled descriptive; a different cut-off changes the labels at the margin (VAT's wealth link at lag 1 has an interval excluding zero in both windows but an r-squared of 0.14 on the common window, just under the 0.15 cut).

| Tax | descriptive answer | GDP growth alone also excludes zero (common window) |
|---|---|---|
| Corporation tax (total) | neither (no qualifying link; first-to-last change +0.65) | yes |
| Capital gains tax | co-moves with wealth lag 1, equity lag 1 | no |
| Inheritance tax | co-moves with wealth lag 0, wealth lag 1 | no |
| Stamp duties (total) | co-moves with equity lag 0 | yes |
| Business rates | neither (no qualifying link; first-to-last change -0.49) | no |
| Council tax | neither (no qualifying link; first-to-last change +0.30) | yes |
| Income tax (gross of credits) | co-moves with wealth lag 1 | no |
| National Insurance | co-moves with wealth lag 0 | no |
| VAT | neither (no qualifying link; first-to-last change +2.20) | yes |

One line each:
- **Corporation tax:** neither; rose 0.65 with large swings (sd of change 0.27) and moves with nominal GDP growth itself (r +0.44), profit-cycle driven.
- **Capital gains tax:** co-moves with wealth and equity prices one year earlier (r +0.65, +0.64); not a fixed share (0.09 to 0.53, rose 0.28).
- **Inheritance tax:** co-moves with wealth at lag 0 and 1 (r +0.50, +0.51) and also stays within 0.06 of its start; both rules are defensible because its moves are tiny (sd 0.017).
- **Stamp duties:** co-moves with equity prices at lag 0 (r +0.64); the share rose 0.46; GDP growth alone also qualifies.
- **Business rates:** neither; fell 0.49 and shows no positive link (the wealth and house links at lag 0 are negative, r -0.61 and -0.44, and do not exclude zero).
- **Council tax:** neither; a smooth policy-indexed series (sd 0.10, +0.06 a decade), negative with GDP growth (r -0.64), consistent with a stream that does not follow GDP.
- **Income tax:** co-moves with wealth one year earlier (r +0.44) but is not a fixed share (range 2.5 points, first to last -0.34) and its largest step is the 1979 rate cut.
- **National Insurance:** co-moves with wealth at lag 0 (r +0.50) but rose 1.30 over the period and its steps are rate and contracting-out changes.
- **VAT:** neither under the rule; rose 2.20, with documented rate steps in 1979-80 (unified 15%) and in 2010 and 2011 (17.5% in January 2010, 20% in January 2011, OBR) and a falling VAT gap (OBR: 10.3% in 2010-11 to 7.9% in 2019-20); its changes correlate with GDP growth (+0.59) and, at lag 1, with wealth only weakly (r +0.37, r-squared 0.14 on the common window), so it is left as neither.

## 7. Limits and not held

1. **Policy breaks and one country.** Section 5.4. No policy-break indicator is held; the causes in section 4 are for the largest steps only.
2. **Shared denominator.** Section 5.1 control: nominal GDP growth alone qualifies for four taxes. A regression of a share change on a wealth-to-GDP change carries the GDP effect twice. A cleaner design (wealth growth in levels of pounds, or an instrument) is not run.
3. **Short wealth series.** 24 years of NBS household net worth against the tax years; the series starts in 1997 in the held file, and the wealth ratio's variation is dominated by the 2000s house price boom, 2008 and 2020. The WAS wealth of the household-flow work is not an annual series.
4. **Multiple testing.** 81 tests per window; 14 pass at 5% against about 4 expected.
5. **Cash basis.** Cash and national accounts are not mixed; accrued (time-shifted) corporation tax and CGT beyond the national accounts sheet's 1999-00 start are not held (174r).
6. **Sheet quality.** Pre-1999-00 income tax and NICs come from private correspondence (sheet notes); the IFS workbook is not an official series.
7. **Causes.** Four causes are from 174r (OBR statements not re-read); five tax steps have no cause stated in any source read (`none`). No cause is inferred.
8. **Not held:** series before 1978-79 or before 1997 for wealth; commercial property and land prices; policy indicators; the OBR Historical Public Finances Database.
No source was unreachable; nothing is a data request for the author.

## 8. Reproduction

```
python -I research/tables/174r-evidence/retired_tax_series.py     # 956 rows, 13 series; the earlier 719 rows and the overlap file are byte-identical to before 206r
python -I research/tables/174r-evidence/retired_tax_stats.py      # 26 series; the earlier 20 rows are byte-identical
python -I research/tables/174r-evidence/tax_wealth_links.py       # tax-wealth-links.csv, tax-steps.csv, tax-step-causes.csv, gdp-implied.csv
python -I project/tools/check_agent_docs.py
```
Files (all in `research/tables/174r-evidence/`): `retired-tax-gdp-annual-full.csv` (adds income_tax, national_insurance, vat after the earlier rows), `retired-tax-stats.csv`, `tax-wealth-links.csv`, `tax-steps.csv`, `tax-step-causes.csv`, `gdp-implied.csv`. Libraries: numpy, scipy, openpyxl. Both new outputs are deterministic (fixed order and rounding, no dates).

## Sources read for the causes (2026-11-29)
- OBR, Tax by tax, spend by spend: VAT; National insurance contributions; Income tax (obr.uk/forecasts-in-depth/tax-by-tax-spend-by-spend/).
- HC Deb 12 June 1979 vol 968: income tax; indirect taxation (api.parliament.uk/historic-hansard).
- Earlier: OBR WP15 (Mee 2020) and OBR Tax by tax pages as recorded in `174r-retired-tax-trends.md`; IFS workbook notes; JST release 6; ONS UK National Balance Sheet (via `data/uk-wealth-tables/097r/`).
