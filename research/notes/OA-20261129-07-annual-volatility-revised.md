---
id: OA-20261129-07
type: web-research
question: How volatile are receipts from wealth-related taxes compared with income, payroll and consumption taxes, including downturn behaviour?
in-reply-to: 205r
supersedes: OA-20261129-05
repo-commit: 5cca77f2
sources: https://www.oecd.org/en/publications/revenue-statistics-2023_9d0453d5-en/full-report/component-4.html (read 2026-11-29, Tables 2.1-2.2 and conclusion); https://www.strategie-plan.gouv.fr/files/files/Publications/Rapport/fs-2019-fiscalite-capital-01-10-2019.pdf (read 2026-11-29, pp.265-266, Table IGF/ISF); https://www.assemblee-nationale.fr/dyn/opendata/RINFANR5L16B1678.html (read 2026-11-29, ISF taxable base and receipts 2007-17 table); https://fred.stlouisfed.org/data/NGDPXDCFRA (read 2026-11-29, annual nominal GDP series); https://www.ssb.no/447563/general-government.taxes-and-social-security-contributions.nok-million (read 2026-11-29, SSB table 10722); https://www.norges-bank.no/contentassets/6cd1f3e27fe84a2c8e143156ec2051d4/nb_papers_1_24_notat_engelsk.pdf?v=07062024101735 (read 2026-11-29, Table 1, GDP and mainland GDP); https://www.hacienda.gob.es/SGT/Tributos/estadisticas/recaudacion/2021/analisis-estadistico-recaudacion-2021.pdf (read 2026-11-29, pp.274-275, Tables V.81-V.82); https://ec.europa.eu/eurostat/databrowser/view/nama_10_gdp/default/table?lang=en (read 2026-11-29, GDP at market prices, current prices, Spain 2014-20; supporting extraction https://www.datosgraficos.com/graficos.php?file=eurostat-tabla-tipsna10); https://dam-api.bfs.admin.ch/hub/api/dam/assets/345158/master (read 2026-11-29, pp.63-64 and 69, Tables FS.1312.06 and FS.1313.06); https://eml.berkeley.edu/~saez/course/seimAEJ17wealth.pdf (read 2026-11-29, Table 1); https://wid.world/document/a-wealth-tax-for-south-africa-world-inequality-lab-wp-2021-02/ (read 2026-11-29, Table A1, Colombia); https://contenidos.afip.gob.ar/institucional/estudios/archivos/informe-4-trimestre-2021.pdf (read 2026-11-29, §2.6, Table Bienes Personales); https://zoek.officielebekendmakingen.nl/kst-36915-3.html (read 2026-11-29, Question 45 and Box 3 revenue table); https://www.oecd.org/en/publications/the-role-and-design-of-net-wealth-taxes-in-the-oecd_9789264290303-en/full-report/component-4.html (read 2026-11-29, §"Revenues from wealth taxes"); https://www.oecd.org/en/publications/revenue-statistics-in-latin-america-and-the-caribbean-2026_2f21f131-en/full-report/country-tables-1990-2024-tax-revenues_75ba9129.html (read 2026-11-29, Argentina and Colombia country tables)
verified: unverified
confidence: medium
status: new
---

## Answer

The author's expectation is **partly supported, not established**. Some recurrent net-wealth tax series are relatively smooth in normal years, and the short-window Norway comparison is markedly less volatile than income, VAT or social contributions. But the evidence is not uniform: France's ISF fell 14.3% in 2009; local Swiss wealth-tax receipts declined in 2010; Spain's wealth-tax series is interrupted by a deliberate zero-tax period; and Argentina's nominal receipts are heavily affected by inflation, advance payments and policy changes. Recurrent property taxes are generally smoother still. Estate, capital-gains and transaction taxes are much more exposed to timing and market activity.

The strongest comparable calculation found is Norway, 2016-20: the standard deviation of the annual change in receipts as a share of **mainland GDP** was 0.026 percentage points for net wealth tax, versus 0.360 for combined corporate and national personal income tax, 0.105 for VAT, 0.107 for social contributions and 0.016 for recurrent real-estate tax. This is a five-year, one-country sample, not a general parameter. France and Spain provide further calculated wealth-tax/GDP series, but over different periods and with material policy breaks.

## 1. Annual volatility: comparable calculations

All standard deviations below are the sample standard deviation of the **year-to-year change in receipts/GDP**, measured in percentage points of GDP. This is not the standard deviation of the level and not a coefficient of variation. A short series gives a noisy estimate; policy breaks are not removed. Values are **derived** from the reported annual tax receipts and GDP series.

### Norway, 2016-20: best within-country comparison

| Tax | Receipts/GDP basis | Annual share (% GDP), 2016 → 2020 | SD of annual change (pp GDP) | Source and figure status |
|---|---|---:|---:|---|
| Net wealth tax | Mainland GDP | 0.534, 0.563, 0.546, 0.554, 0.527 | **0.026** | **Derived** from SSB table 10722 (net wealth tax, NOK million) and Norges Bank Paper 1/2024, Table 1 (mainland GDP, NOK billion), read 2026-11-29 |
| Corporate and national personal income tax | Mainland GDP | 13.926, 13.116, 12.651, 12.660, 12.497 | **0.360** | **Derived** from same SSB and Norges Bank tables; this SSB category is the sum of corporate tax and national tax on individuals' income, not a pure PIT series |
| VAT | Mainland GDP | 10.001, 10.133, 10.130, 10.010, 9.977 | **0.105** | **Derived** from same SSB and Norges Bank tables |
| Social security contributions | Mainland GDP | 12.436, 12.322, 12.377, 12.481, 12.602 | **0.107** | **Derived** from same SSB and Norges Bank tables |
| Real-estate tax | Mainland GDP | 0.456, 0.486, 0.485, 0.481, 0.482 | **0.016** | **Derived** from same SSB and Norges Bank tables; local real-estate tax, not a broad net-wealth tax |

The inputs are **reported** in Statistics Norway, *General government. Taxes and social security contributions*, table 10722 (2016-20), and Norges Bank, *Memo 2/2022*, Table 1 (GDP and mainland GDP). The derived calculation uses mainland GDP to avoid the large petroleum component distorting the denominator. The short sample contains only four annual changes. Norway's wealth-tax share moves within a narrow band, while the corporate/personal income category is much more cyclical; recurrent property tax is marginally smoother than wealth tax.

**Downturn check, 2019-20:** reported net-wealth-tax receipts fell from NOK 17.004bn to NOK 16.150bn (**-5.0%, derived**); mainland GDP was NOK 3,067bn in both years in the Norges Bank table, so the wealth-tax share fell by about 0.027pp. Corporate and national personal income tax fell from NOK 388.278bn to NOK 383.283bn (**-1.3%, derived**); VAT from NOK 307bn to NOK 306bn (**-0.3%**); social contributions rose from NOK 382.782bn to NOK 386.489bn (**+1.0%**); real-estate tax rose from NOK 14.748bn to NOK 14.769bn (**+0.1%**). The 2020 comparison is nominal cash receipts; no inflation adjustment is applied. Sources: SSB table 10722 and Norges Bank Paper 1/2024 Table 1, read 2026-11-29.

### France, ISF, 2006-17

| Year | ISF receipts (€bn, reported) | GDP (€bn, reported) | Receipts/GDP (%; derived) |
|---:|---:|---:|---:|
| 2006 | 3.318 | 1,846.0 | 0.180 |
| 2007 | 4.031 | 1,937.9 | 0.208 |
| 2008 | 3.810 | 1,990.0 | 0.191 |
| 2009 | 3.266 | 1,935.8 | 0.169 |
| 2010 | 3.617 | 1,996.1 | 0.181 |
| 2011 | 3.873 | 2,062.1 | 0.188 |
| 2012 | 4.554 | 2,088.3 | 0.218 |
| 2013 | 3.634 | 2,120.4 | 0.171 |
| 2014 | 3.802 | 2,153.7 | 0.177 |
| 2015 | 3.893 | 2,201.4 | 0.177 |
| 2016 | 4.046 | 2,231.8 | 0.181 |
| 2017 | 4.226 | 2,291.7 | 0.184 |

- **Derived:** SD of annual change in ISF receipts/GDP, 2006-17 = **0.022pp** (11 annual changes). The lowest annual change is -0.047pp in 2012-13; this is dominated by the 2012 exceptional contribution and the subsequent tax-rule change, not a clean cyclical movement.
- **Reported:** 2008-09 ISF cash receipts fell from €3.810bn to €3.266bn (**-14.3%**); the receipts/GDP ratio fell from 0.191% to 0.169% (**-0.022pp, derived**).
- **Reported:** the 2012 receipts figure includes the exceptional contribution on wealth. The 2018 reform replaced ISF with IFI, limited to real estate; the series is not comparable across 2017-18.

Sources and flags: **reported** receipts, France Stratégie, *Comité d’évaluation des réformes de la fiscalité du capital*, October 2019, pp.265-266, table “Impôt IGF/ISF”; **reported** GDP, FRED series NGDPXDCFRA (annual nominal GDP, national currency, read 2026-11-29); **derived** ratios and SD calculated from those two series. The French National Assembly report on ISF, read 2026-11-29, independently gives 2007-17 receipts and the taxable-wealth base, including the 2008-09 fall.

### Spain, wealth tax, 2014-20

The Spanish Ministry of Finance publishes annual taxable base and **quota payable** (tax liability) for the wealth tax. Quota payable is a useful liability proxy, but it is not identical to cash receipts.

| Year | Quota payable (€m, reported) | GDP (€m, reported) | Quota/GDP (%; derived) |
|---:|---:|---:|---:|
| 2014 | 937.0 | 1,038,949 | 0.0902 |
| 2015 | 1,003.0 | 1,087,112 | 0.0923 |
| 2016 | 1,039.7 | 1,122,967 | 0.0926 |
| 2017 | 1,112.0 | 1,170,024 | 0.0950 |
| 2018 | 1,123.4 | 1,212,276 | 0.0927 |
| 2019 | 1,219.1 | 1,253,710 | 0.0972 |
| 2020 | 1,203.7 | 1,129,214 | 0.1066 |

- **Derived:** SD of annual change in quota payable/GDP, 2014-20 = **0.0040pp** (six annual changes).
- **Reported:** 2019-20 quota payable fell 1.3%, while nominal GDP fell about 9.9%; therefore quota/GDP rose 0.0094pp. The apparent rise in the ratio is substantially a denominator effect, not a surge in tax collection.
- **Reported:** the 2011-20 tax base was not static. The taxable base rose from €250.3bn in 2011 to €419.1bn in 2020; quota payable rose from €739.5m to €1,203.7m. Both are nominal and affected by threshold, exemption and rate rules.

Sources and flags: **reported**, Spanish Ministry of Finance, *Recaudación y estadísticas del sistema tributario español 2011-2021*, pp.274-275, Tables V.81-V.82; **reported** GDP, Eurostat nama_10_gdp, current prices, national currency, Spain 2014-20 (Eurostat table read 2026-11-29; extraction also visible in the cited data table); **derived** ratios and SD. The series is not a pure cash-receipts series.

## 2. Additional country evidence and tax bases

| Tax / country | Period and observed movement | Downturn / interpretation | Source and flag |
|---|---|---|---|
| Swiss cantonal wealth tax | **Reported:** CHF 2.844bn (2006), 3.109bn (2007), 3.200bn (2008), 3.245bn (2009), 3.263bn (2010). **Derived:** +1.4% in 2008-09 and +0.6% in 2009-10. | A comparatively smooth nominal series through the financial crisis. However, Swiss communes' wealth-tax receipts fell 2.6% in 2010; the cities and cantonal capitals fell 8.3%. Government level matters. | Swiss Federal Finance Administration, *Financial statistics annual report 2010*, p.64 Table FS.1312.06; p.69 Table FS.1313.06 and discussion, read 2026-11-29. Receipts reported; growth derived. |
| Swiss recurrent property tax | **Reported:** cantonal property tax CHF 209m (2006), 265m (2007), 262m (2008), 265m (2009), 286m (2010). **Derived:** -1.2% in 2008, +1.2% in 2009, +7.8% in 2010. | Less volatile than transaction-based receipts over this window, but the series is small and canton-specific. | Same Swiss FFA report, p.64 Table FS.1312.06; reported values, derived changes. |
| Swiss capital-gains tax on property | **Reported:** cantonal capital-gains receipts CHF 694m (2006), 837m (2007), 813m (2008), 885m (2009), 925m (2010). **Derived:** -2.9% in 2008, +8.8% in 2009, +4.5% in 2010. | Transaction volume and market conditions can move receipts; a transaction tax is not equivalent to a broad annual stock tax. | Same Swiss FFA report, p.64 Table FS.1312.06; reported values, derived changes. |
| Swiss inheritance and gift tax | **Reported:** cantonal receipts CHF 742m (2006), 773m (2007), 771m (2008), 910m (2009), 886m (2010). **Derived:** +18.0% in 2008-09, then -2.6% in 2009-10. | A one-year jump despite the crisis; estate and gift receipts depend on timing of deaths/transfers, exemptions and large individual cases. Not a reliable proxy for annual asset-price changes. | Same Swiss FFA report, p.64 Table FS.1312.06; reported values, derived changes. |
| Sweden wealth tax | **Reported:** wealth tax was 1.0% of total government revenue in 2000, 0.8% in 2001, 0.5% in 2002, 0.7% in 2003-04, 0.6% in 2005 and 0.7% in 2006. | This series is affected by repeated threshold changes and tax design, and Sweden abolished the tax from 2007. It is not a clean test of cyclical stability. No comparable 2008-09 or 2020 observations exist. | Seim, “Behavioral Responses to Wealth Taxes: Evidence from Sweden”, *American Economic Journal: Economic Policy* (2017), Table 1; source data Statistics Sweden and Swedish National Financial Management Authority; read 2026-11-29. Values reported as % of total government revenue, not GDP. |
| Colombia wealth tax | **Reported:** average receipts were 0.5% GDP in 2002-03, 0.1% in 2004-06, 0.4% in 2007-10, 0.6% in 2011-14 and 0.4% in 2015-18. | The large shifts correspond to different statutory regimes, rates, thresholds and coverage. The source reports period averages, not annual values; it cannot establish annual volatility or a specific 2008-09 / 2020 response. | World Inequality Lab working paper, Table A1 “Colombia's wealth tax, 2002 to present”, read 2026-11-29. Values reported; period changes not interpreted as pure cyclical movements. |
| Argentina personal assets tax (Bienes Personales) | **Reported:** AFIP's fourth-quarter 2021 collection report records receipts of ARS 116.688bn in 2020 and ARS 191.593bn in 2021, a **64.2% nominal rise**. | Not a clean real-revenue comparison: high inflation, advance payments, payment-on-account items and changes to the tax regime affect the series. It shows why nominal receipts must be deflated and reconciled to GDP before calling them stable. | AFIP, *Impuestos - Informe de recaudación, Año 2021*, §2.6, table “Impuesto sobre los Bienes Personales. Comparativo de la recaudación”; read 2026-11-29. Values reported; growth derived. |
| Netherlands Box 3 | **Reported:** revenue €4.4bn (2015), €4.5bn (2016), €4.7bn (2017), €4.4bn (2018), €4.3bn (2019), €4.4bn (2020), €5.0bn (2021), €5.0bn (2022); 2023 is shown as €7.9bn in the government response but is an estimate. | 2019-20 was +2.3%; 2020-21 +13.6%. The 2023 estimate is not comparable to outturn. The published series excludes legal-redress payments arising from Supreme Court judgments, so it is not the whole fiscal cash cost. Box 3 is a tax on deemed/actual returns from savings and investments, not a recurrent net-wealth-stock tax. | Dutch government, Voorjaarsnota 2026, Parliamentary Questions, Question 45, table of Box 3 receipts, read 2026-11-29. 2015-22 reported; 2023 flagged as estimate in the response. |
| France inheritance / estate taxes | OECD category 4400 is available in the Revenue Statistics database, but a sufficiently clean annual series for a comparable crisis-window volatility calculation was not reconstructed in this pass. | Estate receipts are event/timing based and may lag asset-price changes; do not substitute the UK IHT series because 174r already covered it. | OECD Revenue Statistics; no new numerical series claimed. |
| France / Spain capital-gains tax | No complete annual personal capital-gains-receipts series with a consistent base and GDP denominator was reconstructed here. | Realised gains are transaction- and timing-sensitive. The Swiss property capital-gains series above is a concrete example; it is not a general financial-capital-gains series. | No additional numerical claim. |

## Worst observed year and downturn coverage

The following table makes the brief's worst-year and comparison-year coverage explicit. “Worst” means the lowest annual change or lowest level **within the cited sample**, not the worst event in the full history. Where the cited source has no annual series, the gap is stated rather than filled with an estimate.

| Series | Worst observed year in available sample | 2008-09 | 2020 |
|---|---|---|---|
| France ISF | **2009:** receipts fell 14.3% from 2008; lowest annual change in 2006-17. **Reported receipts; derived change.** | -14.3% nominal receipts; receipts/GDP fell 0.022pp. | No like-for-like ISF series: it was replaced by the real-estate-only IFI in 2018. |
| Norway net wealth tax | **2020:** receipts fell 5.0% from 2019; lowest annual change in the 2016-20 SSB sample. **Reported receipts; derived change.** | Not covered by the selected 2016-20 series. | -5.0% nominal receipts; -0.027pp as a share of mainland GDP. |
| Spain wealth tax | **2020:** quota payable fell 1.3% from 2019; lowest annual change in the 2011-20 series. **Reported liability; derived change.** | No normal liability series: a 100% tax credit reduced liabilities to zero from 2008 until reinstatement in 2011. | Quota payable -1.3%; quota/GDP rose because GDP contracted sharply. |
| Swiss cantonal wealth tax | **2010:** slowest growth in 2006-10, +0.6%; no negative year in this short sample. **Reported receipts; derived change.** | +1.4% in 2008-09. | Not covered by the cited 2006-10 FFA table. |
| Swiss commune wealth tax | **2010:** receipts -2.6%; cities and cantonal capitals -8.3%. **Reported in FFA discussion.** | +2.8% in 2008-09. | Not covered by the cited 2006-10 FFA table. |
| Swiss recurrent property tax | **2008:** receipts -1.2%; lowest annual change in 2006-10. **Reported receipts; derived change.** | 2008 -1.2%, then 2009 +1.2%. | Not covered by the cited 2006-10 FFA table. |
| Swiss property capital-gains tax | **2008:** receipts -2.9%; lowest annual change in 2006-10. **Reported receipts; derived change.** | -2.9% in 2008, followed by +8.8% in 2009. | Not covered by the cited 2006-10 FFA table. |
| Swiss inheritance and gift tax | **2010:** receipts -2.6%; lowest annual change in 2006-10. **Reported receipts; derived change.** | +18.0% in 2008-09. | Not covered by the cited 2006-10 FFA table. |
| Sweden wealth tax | **2002:** lowest observed revenue share, 0.5% of total tax revenue; it fell 0.3pp from 2001. **Reported share; derived change.** | No series: tax abolished in 2007. | No series: tax abolished in 2007. |
| Colombia wealth tax | No annual observations in the cited source. Lowest reported period average was 0.1% GDP in 2004-06. | The 2008-09 years sit inside the 2007-10 average of 0.4% GDP; no annual change can be extracted. | No annual observation in the cited source. |
| Argentina Bienes Personales | Only 2020 and 2021 are quantified in the cited AFIP source; a worst year cannot be identified from two years. | Not covered by the cited series. | 2020 is the baseline; 2021 receipts rose 64.2% nominally. This is not a 2020 year-on-year result and is not inflation-adjusted. |
| Netherlands Box 3 | **2019:** lowest reported outturn in 2015-22 (€4.3bn), down 2.3% from 2018. **Reported receipts; derived change.** | Not covered by the cited 2015-22 series. | €4.4bn, +2.3% from 2019. This is a deemed/actual-return tax, not a stock wealth tax. |

Sources and figure status are those already attached to each corresponding country row above: France Stratégie pp.265-266; SSB table 10722 and Norges Bank Paper 1/2024 Table 1; Spanish Ministry of Finance Tables V.81-V.82 and OECD Chapter 1; Swiss FFA 2010 pp.63-69; Seim (2017) Table 1; World Inequality Lab Table A1; AFIP §2.6; Dutch Parliamentary Question 45. All figures above are reported or derived from those cited sources; read 2026-11-29.

The table shows why a single cross-country “worst year” statistic would mislead. Several countries have policy discontinuities exactly across the requested recession window; the best clean series is Norway 2016-20, which covers 2020 but not 2008-09. Where the source gives only period averages or a two-year comparison, no annual volatility statistic is claimed.

## 3. Cross-tax evidence from the OECD

The OECD's 2023 *Revenue Statistics* special feature estimates tax-revenue buoyancy for all 38 OECD countries over 1980-2021. Buoyancy is the percentage response of nominal tax receipts to a percentage change in GDP; it is **not** a standard deviation or a volatility coefficient.

| Tax category | Mean short-run buoyancy (MG estimator) | Median | Mean short-run buoyancy (PMG estimator) | Interpretation |
|---|---:|---:|---:|---|
| Personal income tax (PIT) | 1.024 | 0.935 | 0.957 | Close to GDP in the short run |
| Corporate income tax (CIT) | 2.096 | 1.788 | 2.482 | Much more cyclical |
| Social security contributions (SSC) | 0.892 | 0.796 | 0.881 | Less responsive than GDP |
| Property taxes (all property categories) | 0.986 | 0.907 | 0.756 | Close to / below GDP in short run |
| VAT | 1.119 | 1.064 | 1.140 | More responsive than GDP |
| Excises | 0.963 | 0.967 | 0.619 | Less responsive than GDP |

**Reported:** OECD Tables 2.1 and 2.2, “Tax revenue buoyancy in OECD countries”, Revenue Statistics 2023, read 2026-11-29. The paper finds that CIT and VAT were more buoyant than other taxes; SSCs and excises were more stable during short-term fluctuations. The short-run buoyancy of most taxes rose sharply in 2000-10, plausibly reflecting the asymmetric effects of the Global Financial Crisis in 2008-09, then fell in 2011-21. The estimates do not include recurrent net-wealth taxes as a separate panel category, so they cannot be treated as a direct wealth-tax estimate.

## 4. What happened in downturns?

- **2008-09:** France ISF receipts fell 14.3% nominal and 0.022pp GDP. Swiss cantonal wealth-tax receipts still rose 1.4%, while the Swiss profit-tax receipts of legal entities fell 8.2% in 2008-09. Switzerland's commune-level wealth tax rose 2.8% in 2008-09, but fell 2.6% in 2010. Sweden had already abolished its wealth tax; Spain had switched on a 100% tax credit in 2008, so there is no normal taxable series for 2008-10. The country cases therefore do not support a single universal wealth-tax downturn response.
- **2020:** Norway's wealth-tax receipts fell 5.0% nominal, but the share of mainland GDP fell only about 0.027pp. Spain's quota payable fell 1.3%, while its GDP denominator contracted much more, increasing quota/GDP. Argentina's nominal personal-assets receipts rose strongly into 2021, but inflation and tax-collection timing prevent a real-cycle interpretation. The Netherlands Box 3 series rose 2.3% in 2020, but it is a deemed-return tax, not a stock tax.
- **Refunds and relief:** the most important distinction is between gross receipts, net receipts after refunds, and cash refunds paid in a downturn. Some sources provide only net tax liabilities or receipts excluding legal redress; they cannot be treated as full gross-to-net cash flows.

## 5. Weaknesses and comparability limits

1. **Different tax concepts:** net-wealth stock taxes, taxes on returns (Dutch Box 3), property taxes, capital-gains taxes and inheritance taxes are not one tax base. They should not be pooled without labels.
2. **Short windows:** the Norway comparison has four annual changes; Spain six; France eleven. Standard deviations from these samples are descriptive, not stable long-run estimates.
3. **Policy breaks:** France's 2012 exceptional contribution and 2018 IFI conversion; Spain's 2008-10 zero-liability period and 2011 reinstatement; Sweden's threshold changes and 2007 repeal; Colombia's repeated changes in coverage; Argentina's inflation and advance-payment rules.
4. **GDP denominator:** nominal receipts/GDP is the relevant public-finance ratio, but GDP itself can fall sharply in a downturn. Norway total GDP is distorted by petroleum; mainland GDP was therefore used for the main within-country comparison. Spain's 2020 ratio rises partly because GDP falls.
5. **Cash versus accrued liability:** Spain's wealth-tax “quota payable” is not cash receipts. Dutch Box 3 published receipts exclude legal-redress payments. France and Norway series are government receipts/tax collections. These should not be combined as if they were the same accounting basis.
6. **Coverage gaps:** no comparable annual series was reconstructed for Argentina's full wealth-tax history, Colombia's annual wealth-tax receipts, Sweden after 2006, Dutch Box 3 refunds by year, or a consistent personal capital-gains and estate-tax series across all cases. UK retired-tax volatility is deliberately not repeated; see 174r.

## Relevance to A

The evidence gives **some support** to a receipts-linked reserve unit in ordinary periods: the Norwegian net-wealth tax share was stable in 2016-20 and the Swiss cantonal series rose steadily through 2008-10. It does **not** support using one current year's receipts as a reliable reserve/cap unit without a stress treatment. France's 2009 fall and the different Swiss commune result show that even recurrent wealth-tax receipts can move materially; several other cases are dominated by policy and collection rules.

For the specification, the evidence supports testing a trailing-mean A against a current-year A, not choosing between them here. A labelled window set such as 3, 5 and 10 years would expose the trade-off: short windows follow a changed tax base faster; longer windows resist one-year price and collection shocks but can lag a genuine structural decline. The reserve stress should separately impose a simultaneous fall in receipts and rise in refunds. The data do not establish a universally correct window or a safe multiple.
