---
id: OA-20261208-02
type: web-research
question: What UK capital-share level and labour-share drift are defensible for effect_capital_share and the comparator automation-drift lever?
in-reply-to: 323r
supersedes: none
repo-commit: b72f6b7
sources: ONS, Trends in the UK labour share: 1997 to 2023 (25 Nov 2024), https://www.ons.gov.uk/economy/economicoutputandproductivity/output/articles/trendsintheuklabourshare1997to2023/2024-11-25, read 2026-12-08; ONS, Labour share series FZLN (17 Nov 2026), https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/labourproductivity/timeseries/fzln/ucst, read 2026-12-08; ONS, Estimating the impact of the self-employed in the labour share (14 Sep 2018), https://www.ons.gov.uk/economy/economicoutputandproductivity/productivitymeasures/methodologies/estimatingtheimpactoftheselfemployedinthelabourshare, read 2026-12-08; Bank of England, A millennium of macroeconomic data, https://www.bankofengland.co.uk/statistics/research-datasets, read 2026-12-08; Penn World Table 11.0, UK labour compensation share via FRED, https://fred.stlouisfed.org/series/LABSHPGBA156NRUG, read 2026-12-08; OECD, Employment Outlook 2018, chapter 2, https://www.oecd.org/en/publications/oecd-employment-outlook-2018_empl_outlook-2018-en/full-report/component-6.html, read 2026-12-08; Karabarbounis & Neiman (2014), https://doi.org/10.1093/qje/qjt032, read 2026-12-08; Autor & Salomons (2018), NBER WP 24871, https://www.nber.org/papers/w24871, read 2026-12-08; Restrepo (2024), https://doi.org/10.1146/annurev-economics-090523-113355, read 2026-12-08; OECD, Compendium of Productivity Indicators 2024, https://www.oecd.org/content/dam/oecd/en/publications/reports/2024/02/oecd-compendium-of-productivity-indicators-2024_d224133f/b96cd88a-en.pdf, read 2026-12-08; repo: project/briefs/open/323r-uk-capital-share-and-the-labour-share-under-automation.md; model-specs/effects.md; model-specs/comparator.md; model-specs/inputs.md (I-C2b); model/model_v3/levers.json (main b72f6b7)
verified: unverified
confidence: medium
status: new
---

## Answer

Two different questions need separating.

1. **Capital share level:** a broad UK national-accounts capital-income share of about **40%** is defensible. Use **0.40 central**, with **0.34–0.45** as a measurement range reflecting treatment of self-employed mixed income, housing and the gross/net boundary. The existing effect_capital_share = 0.4 is therefore reasonable as a broad capital-share proxy.
2. **Future UK labour-share drift:** the evidence does not justify a continuing UK fall as the central forecast. Use **0 percentage points per decade central**. For a one-sided adverse comparator sensitivity, **0 to 1.5 percentage points of labour share per decade** is a defensible evidence-informed range; a rise in labour share remains historically possible. The current I-C2b central of 2.5% per decade is better treated as an adverse case, not the central estimate; 5% is a severe stress.

These are not a forecast of automation. There is credible evidence that automation and capital-embodied technological change can reduce labour's share within adopting industries and across some economies. There is no defensible UK-specific estimate of the number of percentage points per decade attributable to automation. The UK's aggregate labour share has risen since the mid-1990s, despite automation and offshoring.

## 1. UK capital share: level and definitions

### 1.1 Latest UK evidence

The ONS's preferred method allocates mixed income between labour and capital in the same proportion as compensation of employees (CoE) relative to CoE plus gross operating surplus (GOS). This is Method 5 in its 2024 review. It is close to the common two-thirds-labour allocation of mixed income (Method 2). The ONS's 2024 analysis reports that the labour share rose by about 5.5 percentage points from 1996 to 2023; it was broadly stable after the sharp recovery around 1997–2001. [Reported; ONS, 25 Nov 2024, sections 1–2 and Figure 1; read 2026-12-08.]

The ONS's industry decomposition records an all-industries labour share of **57.9% in 1997 and 62.1% in 2022** (a 4.3 percentage-point rise in that industrial dataset). Its whole-economy headline article describes a somewhat larger rise because the industry series starts in 1997 and excludes the 1996–97 movement. [Reported; ONS, 25 Nov 2024, section 3; read 2026-12-08.] A broad capital-share complement is therefore about **38%** in 2022 under this measure.

Independent checks:
- Penn World Table 11.0 reports UK labour compensation at **59.512% of GDP in 2023**; its simple complement is **40.488%**. [Reported; PWT 11.0, labsh series via FRED; read 2026-12-08.]
- ONS's current FZLN labour-share time series reports **59.0% in 2025**, implying a 41.0% complement on that series' basis. It reports 58.0% in 2024 and 57.1% in 2023. [Reported; ONS UCST series FZLN, release 17 Nov 2026; read 2026-12-08.]

The ONS 2024 preferred-method series and FZLN/PWT are not perfectly interchangeable. The ONS article explicitly sets out alternative treatments of mixed income, and the PWT measure is labour compensation as a share of GDP at current national prices. The values nevertheless put the broad capital share in the vicinity of 38–41%, not far from the model's 40%.

### 1.2 Why the range is wider than one minus a single labour-share series

The ONS identifies five approaches to mixed income:
- all mixed income to capital (labour share lowest);
- two-thirds to labour;
- all mixed income to labour (labour share highest);
- scale employee compensation by total employment relative to employees;
- ONS preferred method, allocating mixed income in the same proportion as CoE relative to CoE plus GOS.

The difference between methods is material because self-employed income is partly payment for work and partly entrepreneurial return. The ONS finds that Method 5 is similar to Method 2, while Method 4 gives a higher labour share. [Reported; ONS, 25 Nov 2024, section 2; read 2026-12-08.]

There are two further boundaries:

- **Owner-occupied housing:** GOS includes imputed rental income on owner-occupied dwellings. This raises measured capital income in the whole-economy measure. ONS's corporate measure excludes household imputed rent and consequently has a higher labour share (a lower capital-share complement) than the whole-economy measure. [Reported; ONS, 25 Nov 2024, sections 2 and 3; read 2026-12-08.]
- **Depreciation:** a gross capital share includes consumption of fixed capital. Net value added subtracts depreciation, raising the labour share and lowering the capital-share complement. ONS notes that this difference may become more important as the capital stock contains more short-lived ICT and intangible assets. [Reported; ONS, 25 Nov 2024, section 2; read 2026-12-08.]

For a whole-economy productivity gain, a gross national-accounts share is the closest available aggregate. A corporate-only or net measure would answer a different question.

### 1.3 Recommended value for the model

| Setting | Capital share | Evidence status |
|---|---:|---|
| Central | **0.40** | ONS preferred-method and PWT 2023 checks converge around 0.38–0.41 |
| Low | **0.34** | Corporate gross measure / higher labour-share treatment |
| High | **0.45** | Lower labour-share treatment of mixed income, with broader capital-income boundary |

The **0.40 current value is supported as a broad capital-income share**. It should not be described as a pure economic-profit share. GOS includes depreciation and imputed rent, and mixed income includes entrepreneurial labour. If effect_capital_share is intended literally to mean corporate profit after depreciation and excluding owner-occupied housing, the current 0.40 is too broad and a separate corporate net-profit measure is needed. The current model specification uses the word "profit"; it should clarify that this is a proxy for the broad capital-income share.

## 2. UK labour-share history

The ONS's 2024 review gives the most useful consistent account of the modern UK series:

- The labour share fell over the long period from 1948 to 1996, with a relatively rapid decline in the 1980s.
- It recovered by about 5.5 percentage points from 1996 to 2023.
- Most of the recovery occurred between 1997 and 2001; after that, the share was broadly stable.
- ONS attributes the recovery to several factors: the National Minimum Wage and subsequent uprating, tight labour markets and employment growth, graduate wage premia, higher employer pension contributions, and a shift in the industrial composition towards services with higher labour shares. [Reported; ONS, 25 Nov 2024, sections 1–3; read 2026-12-08.]

The latest ONS FZLN annual series provides an additional long view: **71.6% in 1955, 53.9% in 1996, 60.2% in 2001, 57.1% in 2023 and 59.0% in 2025**. [Reported; ONS UCST FZLN, released 17 Nov 2026; read 2026-12-08.] This series shows the same broad pattern of a long fall followed by partial recovery, but should not be spliced mechanically to the ONS 2024 preferred mixed-income series or to historical series with different housing and self-employment treatment.

The Bank of England's Millennium dataset includes a much longer labour-share series, with historical data reaching back to the nineteenth century. Its published series and the Bank's 2015 historical chart use differing rent and national-income treatments; they are valuable for showing that factor shares have varied over very long periods, not for extending the modern ONS measure without adjustment. [Reported; Bank of England research-dataset page and Haldane, Labour's Share, 12 Nov 2015, Chart 15; read 2026-12-08.]

### International comparison

The ONS's 2024 OECD comparison finds that the UK labour share was about **8% higher in 2023 than in 1995** (index comparison, not percentage points). Japan and the United States were about 5% and 10% lower, respectively; Germany, France and Italy were broadly within plus or minus 5% of their 1995 levels. [Reported; ONS, 25 Nov 2024, Figure 4; read 2026-12-08.]

The OECD Compendium of Productivity Indicators 2024 reports a **+4.0 percentage-point** change in the UK total-economy labour income share from 1995 to 2022, against **−2.2 points** for the OECD and **−0.5 points** for the G7. In the business economy excluding primary and real-estate activities, the UK change was much closer to flat (+0.2 points). [Reported; OECD, 2024, Figure 8.3; read 2026-12-08.] This difference is important: the UK's whole-economy rise is partly explained by its service-sector composition and housing/public-sector boundaries; the narrower market-sector measure is less positive.

## 3. What automation and offshoring have done

### 3.1 Evidence for downward pressure

There is a strong theoretical mechanism. Automation substitutes capital for labour in tasks that machines can perform. This can lower the labour share within adopting industries. Cheaper investment goods, especially ICT, can make capital more attractive relative to labour.

Karabarbounis and Neiman (2014) document an approximately **5 percentage-point global fall** in the corporate labour share since the early 1980s. Their estimate attributes roughly **half** of that decline to the fall in the relative price of investment goods, often associated with advances in information technology. [Reported; Quarterly Journal of Economics 129(1), 2014; read 2026-12-08.] This is a global result, not a UK automation coefficient.

Autor and Salomons (2018) use four decades of cross-country industry data. Automation reduces labour's share in the industries where it originates. Employment losses are partly offset by demand and reallocation elsewhere, but the labour-share losses are not similarly recouped. Their framework explains a substantial fraction of the aggregate fall over the previous three decades, but does not explain why the fall accelerated during the 2000s. [Reported; NBER Working Paper 24871, July 2018, abstract; read 2026-12-08.]

The OECD Employment Outlook 2018 estimates that technological change and global value-chain expansion together explain about **two-thirds of the aggregate OECD labour-share contraction** in its sample. Its industry-level estimates suggest that a 10% fall in relative investment-goods prices reduces the labour share by around **1.8 percentage points**, while a 10-percentage-point increase in global value-chain participation reduces it by around **1 point**. These are sample-average, medium-term estimates across 20 OECD countries and 19 industries, not a UK forecast. [Reported; OECD Employment Outlook 2018, chapter 2, especially Box 2.2; read 2026-12-08.]

The same OECD analysis finds that global value-chain expansion mainly reduces the aggregate labour share by reallocating activity towards firms with lower labour shares, rather than by lowering labour shares within each firm. It also finds that technology and offshoring effects differ by worker skill and industry. [Reported; OECD Employment Outlook 2018, chapter 2; read 2026-12-08.]

Restrepo's 2024 review concludes that there is broad qualitative support for task-based automation and displacement effects, but emphasises shortcomings in the empirical literature and the need to distinguish direct displacement from new tasks, productivity, output and general-equilibrium effects. [Reported; Annual Review of Economics 16, 2024; read 2026-12-08.]

### 3.2 Why this does not establish a UK aggregate automation drift

The UK aggregate evidence runs against a simple extrapolation of the global trend. The ONS records a rise, not a fall, in the whole-economy labour share since 1996. It attributes this to a combination of labour-market institutions, employer social contributions, graduate wages and industrial composition. More than half of the 1997–2022 all-industry rise in the ONS shift-share analysis comes from the move towards industries with higher labour shares. [Reported; ONS, 25 Nov 2024, sections 1 and 3; read 2026-12-08.]

There is some evidence of declining labour shares within the UK's narrower market-sector firms: the OECD's 2001–13 sample, excluding primary, housing, financial and non-market industries, lists the UK among countries with declines. This is not inconsistent with a rising whole-economy share because the samples and weights differ. [Reported; OECD Employment Outlook 2018, chapter 2, firm-level analysis; read 2026-12-08.]

Therefore:
- Automation has plausibly exerted downward pressure on labour shares in some UK industries and firms.
- Offshoring/global value chains have also exerted downward pressure in some settings, although the aggregate effect is less direct and partly compositional.
- Neither mechanism supplies a defensible UK-wide percentage-point fall per decade.
- The UK's aggregate labour share rose over the period in which these mechanisms operated. Other forces outweighed them at the whole-economy level.

The evidence is mixed for the aggregate UK trend and strong only for the existence of sectoral displacement mechanisms. There is no sound basis for labelling the model's current 2.5% per decade as an estimated automation effect.

## 4. Central and range for labour-share drift

The ONS preferred-method series is broadly stable after the early-2000s recovery. The PWT 11.0 labour compensation share also falls modestly from 60.8% in 2019 to 59.5% in 2023, a 1.3-point decline over four years, but this short interval includes pandemic and post-pandemic movements. The OECD's long sample shows a global fall but a positive UK whole-economy change from 1995 to 2022. These data do not identify a persistent UK automation-only trend.

Recommended evidence framing for the UK comparator:

| Case | Labour-share change | Interpretation |
|---|---:|---|
| Central | **0.0 percentage points per decade** | UK whole-economy share broadly stable since the early-2000s recovery |
| Adverse low | **−0.5 pp per decade** | Modest erosion |
| Adverse high | **−1.5 pp per decade** | Global-scale stress informed by the OECD/KN results, not a UK estimate |
| Positive alternative | **+0.5 pp per decade** | Small increase, consistent with the direction of the UK's longer post-1996 recovery, but not an extrapolation of its early-2000s jump |

For the comparator, which only models erosion, use a one-sided range of **0 to 1.5 percentage points of labour share per decade**, with zero central. Keep a positive-share path as a separate optional sensitivity if the driver supports it.

### Mapping to I-C2b

The register's I-C2b is in **percent per decade**, and the comparator applies it as a multiplicative erosion, (1 − d/100)^(t/10), to income-tax and NI receipts. It is not measured directly in percentage points of the labour share.

At a labour share of approximately 60%, a 1.5 percentage-point fall is roughly a 2.5% relative fall per decade. A 3-point fall is roughly 5% relative. This is only an approximate conversion; the comparator applies the erosion directly to tax receipts, so the exact tax-base mapping is itself a model simplification.

| I-C2b | Approximate equivalent fall from a 60% labour share | Interpretation |
|---|---:|---|
| 0% per decade | 0 pp | Evidence-based central |
| 1.25% per decade | 0.75 pp | Mild erosion |
| 2.5% per decade | 1.5 pp | Adverse high within proposed evidence-informed range |
| 5% per decade | 3.0 pp | Severe stress, beyond the proposed central range |

**Recommendation to the guru:** do not call the current 2.5% central an estimate. If the register is to carry an evidence-led central, set I-C2b to 0 and use 0–2.5% as the ordinary one-sided adverse range. Retain 5% only as a severe stress if the author wants the comparator to test a faster global-style decline. No model or register change is made by this note.

## 5. What could not be checked

1. The underlying Blue Book 2026 national-accounts tables and the downloadable UCST workbook were not independently extracted and recalculated. The current ONS series and published article were read directly.
2. The ONS 2024 Figure 1's five method series were not downloaded as a CSV. The published text and chart were reviewed; exact method-specific 2023 levels are therefore not transcribed here.
3. No UK-specific econometric decomposition of the labour-share trend into automation, offshoring, institutions, housing, sector mix and market power was located. The global/OECD estimates are not UK-specific.
4. The Bank of England Millennium dataset is only updated to 2016 and uses a distinct long-run definition. It was not spliced to modern ONS data.
5. The capital share range is a measurement range, not a statistical confidence interval. The 0.40 central is a broad national-accounts capital-income share, not a pure corporate profit rate.
6. No forecast of future AI/automation effects is attempted.

## Suggested next step

The guru should source effect_capital_share at 0.40 (range 0.34–0.45), with a note that this is a broad gross capital-income share including housing imputed rent and depreciation. For I-C2b, retain the current sweep only as a sensitivity but change the interpretation: zero is the UK-evidence central, 2.5% per decade is the adverse high, and 5% is severe. The author should decide whether the comparator needs a positive labour-share case as well as erosion.
