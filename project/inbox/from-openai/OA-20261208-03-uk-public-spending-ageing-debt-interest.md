---
id: OA-20261208-03
type: web-research
question: What UK spending-to-GDP elasticity, ageing drift and debt-interest exposure are defensible for the spending comparator?
in-reply-to: 324r
supersedes: none
repo-commit: b72f6b7
sources: OBR, Fiscal risks and sustainability July 2026, https://obr.uk/frs/fiscal-risks-and-sustainability-july-2026/, read 2026-12-08, chapters 3 and 5, Table 3.1, Table 5.1, Box 5.1; OBR, Economic and fiscal outlook October 2026, https://www.gov.uk/government/publications/october-2026-economic-and-fiscal-outlook/economic-and-fiscal-outlook-october-2026, read 2026-12-08, chapters 1, 5 and 7; HM Treasury, Debt Management Report 2026-27, https://www.gov.uk/government/publications/debt-management-report-2026-27/debt-management-report-2026-27, read 2026-12-08, sections 2 and 4; OBR, Data, https://obr.uk/data/, read 2026-12-08; European Commission, 2024 Ageing Report, https://economy-finance.ec.europa.eu/publications/2024-ageing-report-economic-and-budgetary-projections-eu-member-states-2022-2070_en, read 2026-12-08; OECD, Economic Surveys: United Kingdom 2026, https://www.oecd.org/en/publications/oecd-economic-surveys-united-kingdom-2026_aa997c6e-en/full-report/strengthening-growth-while-ensuring-fiscal-sustainability_81c7c25f.html, read 2026-12-08; repo: project/briefs/open/324r-uk-public-spending-against-gdp-and-the-ageing-and-debt-interest-pressure.md; project/briefs/open/321c-government-spending-that-does-not-grow-with-gdp.md; results/311c-effects-stage-one/report.md; model-specs/comparator.md; model-specs/lever-register.md (main b72f6b7)
verified: unverified
confidence: medium
status: new
---

## Answer

The best current UK source is the **OBR's July 2026 Fiscal risks and sustainability report (FRS)**, cross-checked against the October 2026 Economic and fiscal outlook (EFO) and the March 2026 Debt Management Report.

Recommended values for the model:

| Quantity | Central | Evidence-informed range | Meaning |
|---|---:|---:|---|
| Spending elasticity to GDP, for the neutral comparator | **1.0** | **0.8–1.0** for ordinary categories; not a single whole-budget estimate | Most non-health spending is projected to remain broadly constant as a share of GDP; health's income elasticity is 0.8 before demographic and cost pressures |
| Additional primary-spending drift | **1.8 pp GDP per decade** | **0.9–2.7 pp per decade** | OBR 45-year baseline and alternative scenarios, annualised |
| Debt interest, latest outturn | **3.5% GDP** | Not a forecast interval | 2025-26, October 2026 EFO |
| Debt interest, medium-term endpoint | **4.2% GDP** | Not a forecast interval | 2031-32, October 2026 EFO |
| 1 pp increase in gilt yields and Bank Rate expectations | **+£16bn** | OBR sensitivity | Increase in current budget deficit in 2031-32 |
| 1 pp increase in RPI/CPIH | **+£11bn** | OBR sensitivity | Accrued interest on index-linked gilts alone in 2031-32 |

The current comparator range of 0–3 percentage points of GDP per decade covers the OBR's scenarios. Its **1.5 pp central is somewhat below the OBR baseline of about 1.8 pp per decade**. If the lever is intended to represent total primary-spending drift rather than only pure demographic ageing, an evidence-led central would be 1.8–2.0 pp per decade. Zero is a useful no-drift/strong-offset sensitivity, not the OBR central.

There is **no stable historical whole-budget spending elasticity** that can be carried across the post-war period. The composition of public spending changed radically: defence fell while health and social security expanded; wars, the creation of the NHS and welfare state, financial crises and the pandemic are structural breaks. For the neutral growth scalar in 321c, e = 1 is nevertheless a defensible policy-neutral starting point: the OBR assumes most spending categories broadly maintain their share of GDP absent specific demographic or cost pressures. Health is the important exception, with an estimated income elasticity of 0.8 plus separate demographic and other cost pressures.

## 1. Historical spending against GDP

### 1.1 Long-run pattern and breaks

The OBR's July 2026 FRS, Chart 3.1, presents primary spending by function from 1900-01 to 2022-23. It reports:

- Total public spending was around **10% of GDP** at the start of the twentieth century.
- Spending rose to around **60% of GDP** in each world war, then fell back in the interwar and immediate post-war periods.
- In the post-war era, primary spending rose as the role of the state expanded. The OBR describes peacetime spending as around **40% of GDP** today, close to its highest level outside major shocks.
- Defence remained around **8% of GDP** in the immediate post-war period, then fell steadily to around **2.4% by the end of the twentieth century**.
- Health and social security together rose from around **6% of GDP in the 1950s to around 19% today**. [Reported; OBR FRS July 2026, paras 3.4–3.6 and Chart 3.1; read 2026-12-08.]

This is a structural change in the composition of government, not a smooth response to GDP. Total spending elasticity estimated across a period containing the two world wars, the creation and expansion of the welfare state, and the post-2008 and Covid shocks would not be a stable behavioural parameter.

The OBR's Historical Public Finances Database contains 300 years of receipts, spending, borrowing and debt data, but its latest edition remains dated 20 July 2023. The current OBR data page also provides a November 2026 Public Finances Databank and the October 2026 Historical Official Forecasts Database. The latter is not a replacement for a complete long-run functional-spending history. [Reported; OBR Data page; read 2026-12-08.] I did not download and run a time-series regression on the historical workbook; no numerical historical elasticity is claimed here.

### 1.2 What the historical series can and cannot tell us

The OBR's functional chart gives a long series for primary spending, but its historical function definitions and sources are not perfectly uniform over 120 years. It is useful for identifying major shifts and their direction, not for estimating a causal spending elasticity. The historical chart also excludes debt interest from primary spending; interest needs separate treatment.

A proper historical elasticity calculation would require annual real expenditure and real GDP for each function, a consistent functional classification, and explicit treatment of structural breaks. A simple regression of spending growth on GDP growth would be dominated by war periods, institutional reforms and the shift from defence to welfare. The brief asks for a historical elasticity; the evidence supports saying **none is stable enough to use as a forward parameter**.

## 2. Forward spending elasticity

### 2.1 OBR's policy-neutral assumptions

The OBR FRS explains that, for most areas of spending, unchanged policy means spending by age is held constant as a share of GDP beyond the medium-term forecast. It describes this as public provision broadly rising in line with the wider economy. It also assumes average-earnings uprating for most relevant benefits and spending items. [Reported; OBR FRS July 2026, paras 3.7–3.9; read 2026-12-08.]

That is the rationale for **e = 1.0** in 321c: absent a specific mechanism, the spending base grows in proportion to GDP. It is not a measured historical elasticity for every category.

Health is different. The OBR's baseline annual real health-spending growth is decomposed into:
- demographic factors: **0.4 percentage points**;
- income effects: **1.2 percentage points**, based on an income elasticity of **0.8**;
- other cost pressures: **1.0 percentage point**, reflecting slower health-sector productivity growth, chronic conditions and other residual pressures. [Reported; OBR FRS July 2026, paras 3.15–3.16; read 2026-12-08.]

Thus the health income elasticity is below one, but the total health budget can still rise faster than GDP because of ageing and non-demographic cost growth. The OBR's no-extra-cost-pressures health scenario is materially lower: health reaches around 9% of GDP by 2075-76 rather than 13–14% in the baseline. [Reported; OBR FRS July 2026, para 3.17 and Chart 3.2; read 2026-12-08.]

For pensions and welfare, the OBR's baseline earnings-uprating assumption generally preserves the share of GDP absent demographic or policy effects. The state pension is the major exception because the population ages and the triple lock raises the cost relative to average earnings. Education spending falls as a share of GDP because the projected young-age dependency ratio declines.

### 2.2 OBR's 45-year spending projection

The July 2026 FRS baseline uses 2030-31 as its starting point and projects 45 years to 2075-76. Its Table 3.1 gives:

| Spending category | 2030-31 (% GDP) | 2075-76 (% GDP) | Change (pp GDP) |
|---|---:|---:|---:|
| Health | 8.4 | 13.5 | +5.1 |
| Adult social care | 1.2 | 1.8 | +0.6 |
| Education | 4.3 | 3.4 | -0.9 |
| State pension | 5.0 | 8.6 | +3.6 |
| Other welfare benefits | 6.2 | 6.4 | +0.2 |
| Public service pensions | 1.2 | 0.9 | -0.3 |
| **Total age-related spending** | **26.2** | **34.5** | **+8.3** |
| Defence | 2.7 | 3.5 | +0.8 |
| Net-zero transition spending | 0.3 | 0.0 | -0.3 |
| Other current | 8.0 | 8.0 | 0.0 |
| Other capital | 2.6 | 2.6 | 0.0 |
| **Total primary spending** | **39.8** | **48.6** | **+8.8** |

[Reported; OBR FRS July 2026, Table 3.1; read 2026-12-08. Figures may not sum due to rounding.]

The age-related subtotal increases by **8.3 pp over 45 years**, or **1.84 pp per decade**. Total primary spending increases by **8.8 pp**, or **1.96 pp per decade**. These are averages over a long projection, not constant annual increments. The pressure is front-loaded in some areas: the OBR says demographic pressure on health is strongest in the early 2030s as the baby-boom cohort reaches its 80s, and adult social care is particularly sensitive to growth in the population aged 85 and over. [Reported; OBR FRS July 2026, paras 3.15 and 3.25; read 2026-12-08.]

The largest contributors are health (+5.1 pp) and state pensions (+3.6 pp). Education and public service pensions partly offset them. The 3.6-point state pension increase includes the continuation of the triple lock; the OBR estimates the triple lock accounts for around one-third of the increase by the end of the projection. [Reported; OBR FRS July 2026, Table 3.1 and section 3; read 2026-12-08.]

### 2.3 Range from OBR alternatives

The OBR's alternative scenarios give a useful range around its baseline:

- **Baseline:** total primary spending reaches around **49% of GDP** by 2075-76.
- **Higher population:** total spending reaches around **52% of GDP**, because a larger young- and old-dependency ratio increases age-related spending.
- **No extra health cost pressures:** total spending reaches around **44% of GDP**, if the additional non-demographic health cost pressures are absent.
- **CPI uprating of non-state pension welfare:** total spending reaches around **45% of GDP**, around 3 percentage points below baseline. [Reported; OBR FRS July 2026, Executive Summary and paras 3.17, 3.37–3.38; read 2026-12-08.]

Using the 2030-31 starting point of about 40% GDP, these alternatives imply roughly:
- no extra health-cost pressure: +4 pp over 45 years, or **0.9 pp per decade**;
- baseline: +9 pp over 45 years, or **2.0 pp per decade**;
- higher population: +12 pp over 45 years, or **2.7 pp per decade**.

This gives an evidence-informed **0.9–2.7 pp per decade** range for total primary-spending drift under these OBR scenarios, with **about 1.8–2.0 pp per decade central**. It is a scenario range, not a statistical confidence interval. The 0.9 case removes extra health cost pressures; the 2.7 case changes the population path. Neither is a pure demographic-only confidence bound.

The 2024 European Commission Ageing Report is for EU Member States and Norway. It does not include the UK, so it cannot supply a UK spending projection. [Reported; European Commission, 2024 Ageing Report description and country coverage; read 2026-12-08.] The OBR's 2026 FRS is the relevant current UK equivalent. The OECD's 2026 UK Economic Survey independently estimates ageing could add about **2% of potential GDP to health and long-term-care expenditure by 2060**, while noting the uncertainty around the triple lock and other non-demographic pressures. [Reported; OECD Economic Survey: United Kingdom 2026, section 1.4.4; read 2026-12-08.]

### 2.4 Recommendation for I-C2a

The current 0–3 pp per decade sweep is broadly appropriate: it includes the OBR's low and high scenarios. The **1.5 pp central is slightly below the OBR baseline average**, which is closer to 1.8–2.0 pp per decade.

Recommended evidence entry:
- low: **0.9 pp per decade** (OBR no-extra-health-cost scenario);
- central: **1.8 pp per decade** (OBR age-related spending increase);
- high: **2.7 pp per decade** (OBR higher-population scenario);
- optional extreme: **3.0 pp per decade** (retain current upper grid point as rounded stress).

If the author intends the lever to capture only age-related pressures, use 1.84 pp per decade from the age-related subtotal. If it captures all primary spending drift, use 1.96 pp per decade. The model's 1.5 central is a conservative judgement, not the OBR central.

## 3. Debt interest: current burden and sensitivities

### 3.1 Current and medium-term burden

The October 2026 EFO reports:
- debt interest of **£109 billion, 3.5% of GDP, in 2025-26**;
- a forecast of **£124 billion, 3.9% of GDP, in 2026-27**;
- **£160 billion, 4.2% of GDP, by 2031-32**. [Reported; OBR EFO October 2026, paras 1.28 and 5.28–5.29; read 2026-12-08.]

The OBR says this is above previous highs in the 1960s and 1980s as a share of GDP and more than twice the average of the ten years before the pandemic. The rise reflects both the larger debt stock and higher rates. Around £184 billion of maturing gilts are refinanced each year on average during the forecast, typically at higher rates than the debt they replace. [Reported; OBR EFO October 2026, paras 5.28–5.29; read 2026-12-08.]

The July 2026 FRS long-term baseline (which starts from the March 2026 EFO, not the October update) projects net interest from **2.9% of GDP in 2025-26 to 12.2% by 2075-76**, as debt rises to around 300% of GDP. [Reported; OBR FRS July 2026, Table 5.1; read 2026-12-08.] This is not a debt-interest forecast that should be added mechanically to the 0–3 pp ageing lever: it is the compounded consequence of the OBR's baseline primary deficits, debt stock, and interest-rate assumptions.

### 3.2 Rate and inflation sensitivity

The October 2026 EFO's own sensitivity analysis estimates:
- a **1 percentage-point increase in gilt yields on new debt issued and Bank Rate expectations** across the forecast increases the current budget deficit by **£13 billion in 2029-30 and £16 billion in 2031-32**;
- a **1 percentage-point increase in RPI/CPIH inflation** increases the deficit by **£9 billion in 2029-30 and £11 billion in 2031-32**, through accrued interest on index-linked gilts alone. [Reported; OBR EFO October 2026, paras 7.32 and Table/Chart 7.9; read 2026-12-08.]

These are direct fiscal sensitivities, not general-equilibrium forecasts. The interest-rate sensitivity combines gilt yields on newly issued debt and Bank Rate expectations. It does not assume that every existing fixed-rate gilt reprices immediately. Inflation affects index-linked gilt payments more rapidly.

The October 2026 forecast revision table gives another view of the channels. Since March, higher Bank Rate assumptions increased central government debt interest by £3.5 billion in 2026-27 and £8.9 billion in 2027-28, with the APF channel contributing £2.6 billion and £5.7 billion respectively. Gilt-rate revisions have a slower, increasing effect as new issuance and refinancing occur. [Reported; OBR EFO October 2026, Table 5.8; read 2026-12-08.]

### 3.3 Sensitivity to the debt stock itself

The July 2026 FRS Box 5.1 uses the OBR/Treasury UK overlapping-generations model to estimate how a much larger debt stock could affect real interest rates through domestic saving and investment.

- The baseline debt path rises from around **95% of GDP in 2030-31 to 300% in 2075-76**. Relative to a scenario where debt remains at 95% of GDP, the model's equilibrium real interest rate is **2.2 percentage points higher** by the end of the projection.
- Under a higher medium-term deficit plus repeated-shocks scenario, debt reaches around **540% of GDP**, and the modelled real interest rate is **5.5 percentage points higher** than under stable debt. [Reported; OBR FRS July 2026, Box 5.1, paras 5.12–5.13; read 2026-12-08.]

This is a general-equilibrium model result, not a ready reckoner or a simple debt-to-interest elasticity. The OBR notes that the analysis includes the direct interest response but not the further effect of higher rates on economic activity and private investment. It therefore does not capture all potential feedback.

For the WDT comparator, this matters because lower borrowing and lower debt could reduce the debt-interest burden, but the effect should not be represented as an immediate fixed percentage reduction in spending. The debt-stock channel is gradual and potentially nonlinear; the APF/Bank Rate channel is faster.

## 4. What share of debt is floating-rate or short-rate exposed?

There is no single official statistic that labels the entire public-debt stock as fixed, floating or short-rate. The DMO's Debt Management Report provides the relevant building blocks:

- At end-September 2025, the Bank of England's Asset Purchase Facility held **18.5% of total market-value gilt holdings**. [Reported; HM Treasury Debt Management Report 2026-27, para 4.3 and Chart A.9; read 2026-12-08.]
- QE purchases of fixed-rate gilts were financed by floating overnight-rate central-bank reserve liabilities. The DMO explicitly notes that this shortens the effective maturity of government debt. The APF share is therefore a useful proxy for the portion of gilt financing whose cost is immediately exposed to Bank Rate, but it is not itself a floating-rate gilt share. [Reported; HM Treasury DMR 2026-27, footnote 21 and section 4.3; read 2026-12-08.]
- The average maturity of the total gilt stock was **13.9 years** at end-December 2025 (12.9 years for conventional gilts and 16.8 years for index-linked gilts). This is long by G7 standards and limits the speed at which changes in market gilt yields reprice the stock. [Reported; HM Treasury DMR 2026-27, paras 4.1 and Chart A.4; read 2026-12-08.]
- Index-linked gilts were **25.2% of wholesale debt** at end-December 2025. They expose the public finances to RPI inflation through both coupons and principal uplift. [Reported; HM Treasury DMR 2026-27, para 2.9 and Table A.1; read 2026-12-08.]
- Treasury bills for debt management were £89.5 billion out of £2,731.5 billion wholesale debt, about **3.3%** at end-December 2025. [Calculated from reported values; HM Treasury DMR 2026-27, Table A.1; read 2026-12-08.]
- In the 2026-27 financing remit, 38.6% of planned gilt issuance is short-dated conventional gilts (0–7 years). This is an issuance flow, **not** the share of the existing debt stock. [Reported; HM Treasury DMR 2026-27, Table 3.B and footnote 16; read 2026-12-08.]

Do not add 18.5% APF, 25.2% index-linked, 3.3% Treasury bills and the 38.6% short-issuance share. They have different denominators, overlap, and measure different risks. The most useful concise description is: **the UK has a long average gilt maturity, but a material APF/reserve channel is immediately Bank Rate-sensitive and an unusually large 25.2% of wholesale debt is inflation-linked.**

## 5. Implications for the WDT comparator

### 5.1 Spending elasticity in 321c

The 321c scalar is defined as the growth rate of the replaced revenue base relative to GDP, with e = 1 preserving today's path. This is a reasonable neutral assumption for most spending because the OBR holds many spending areas broadly constant as a share of GDP under unchanged policy.

It should not be confused with the growth of total government expenditure, which includes:
- population and age-composition changes;
- health-sector relative-cost pressures;
- state-pension uprating policy;
- debt interest;
- defence and net-zero policy commitments;
- shocks and discretionary government decisions.

Health's income elasticity of 0.8 is a useful category-specific anchor, but the OBR's separate demographic and non-demographic cost pressures mean it does not imply health spending falls as a share of GDP in the baseline.

### 5.2 Ageing drift in the comparator

The 0–3 pp per decade sweep is adequate as a broad sensitivity. The OBR's baseline supports a central around 1.8–2.0 pp per decade, not 1.5 if the model means all primary spending drift. A clean register entry would identify whether the number is:
- pure age-related spending drift: 1.84 pp per decade;
- total primary-spending drift: 1.96 pp per decade;
- OBR alternative scenario range: approximately 0.9–2.7 pp per decade.

The current low 0 and high 3 can be retained as outer sensitivities, with 0 labelled as a strong-offset/no-drift case and 3 as a stress case.

### 5.3 Debt interest should remain a separate channel

The 321c brief already treats the debt-service inflow as a separate level effect. That is appropriate. Debt interest is not the same thing as an age-related spending drift or a general spending-to-GDP elasticity. It depends on:
- the outstanding debt stock;
- effective interest rates and Bank Rate;
- the average maturity and redemption profile;
- inflation-linked debt;
- the APF and reserves structure;
- the macroeconomic feedback from debt to yields and private investment.

The OBR's 2026 evidence shows that interest costs can be material: 3.5% of GDP in 2025-26, a 1pp rate shock adds £16bn by 2031-32, and its long-run debt-feedback model generates a 2.2pp real-rate increase in the baseline debt scenario. These channels should not be hidden inside a generic e or ageing parameter.

## What I could not check

1. I did not download the OBR Historical Public Finances Database and calculate annual real-spending elasticities by function. The historical series was reviewed through the OBR's published chart and text; no regression result is claimed.
2. The OBR's July 2026 FRS uses the March 2026 EFO starting point. The October 2026 EFO updates near-term debt-interest figures, but the long-term FRS projection has not been rerun on that newer starting point.
3. I did not calculate a precise outstanding-stock share of conventional gilts maturing in 0–7 years. The DMO report gives average maturity, the redemption profile and planned issuance shares, but the latter is not a stock share.
4. The APF's 18.5% is a share of market-value gilt holdings, not a complete measure of all public-sector floating-rate liabilities. It is a proxy for the QE reserve-funding channel.
5. The 2024 European Commission Ageing Report does not cover the UK. Its EU and Norway projections are not substituted for UK data.
6. No single historical spending elasticity is defensible across the full post-war period because of the structural breaks in public-service composition and financing.

## Suggested next step

The guru should record e = 1 as the neutral growth assumption for the 321c replaced-revenue base, with health's 0.8 income elasticity noted as a category-specific exception. For the comparator, retain 0–3 pp per decade but consider changing the central from 1.5 to 1.8 pp; cite OBR FRS 2026's 8.3 pp increase in age-related spending and 8.8 pp increase in total primary spending over 45 years. Keep debt interest separate, using the October 2026 EFO sensitivities and the DMO's maturity/APF/index-linkage data.
