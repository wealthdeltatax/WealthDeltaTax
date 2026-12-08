---
id: OA-20261208-07
type: web-research
question: What evidence quantifies wealth migration and inbound wealth under favourable tax regimes, and can it calibrate M1?
in-reply-to: 328r
supersedes: none
repo-commit: b72f6b7
sources: Advani, Burgherr & Summers (2023), Taxation and Migration by the Super-Rich, https://www.iza.org/en/publications/dp/16432/taxation-and-migration-by-the-super-rich, read 2026-12-08; HMRC, Evaluation of the change to UK Deemed domicile policy 2017 (30 Oct 2024), https://www.gov.uk/government/publications/evaluation-of-the-2017-change-to-uk-deemed-domicile-policy/evaluation-of-the-2017-change-to-uk-deemed-domicile-policy-2017, read 2026-12-08; HMRC, Statistical commentary on non-domiciled taxpayers in the UK, https://www.gov.uk/government/statistics/statistics-on-non-domiciled-taxpayers-in-the-uk/statistical-commentary-on-non-domiciled-taxpayers-in-the-uk, read 2026-12-08; Norway Ministry of Finance, NOU 2022:20, chapter 11, https://www.regjeringen.no/no/dokumenter/nou-2022-20/id2951826/?ch=11, read 2026-12-08; Ring (2026), Taxing Entrepreneurial Wealth: Evidence from Norway, 2021–2025, https://cowles.yale.edu/research/cfdp-2563-taxing-entrepreneurial-wealth-evidence-norway-2021-2025, read 2026-12-08; French Cour des comptes, Panorama général des prélèvements obligatoires sur le patrimoine des ménages (1 Dec 2025), https://www.ccomptes.fr/sites/default/files/2025-11/20251201-rapport-particulier-1-Corriger-les-principales-distorsions-de-l-imposition-du-patrimoine.pdf, read 2026-12-08, pp.94-96; France Comité d'évaluation des réformes de la fiscalité du capital, 2023 report, https://www.strategie.gouv.fr/sites/strategie.gouv.fr/files/atoms/files/fs-2023-isf-final_report-committees_opinion-novembre.pdf, read 2026-12-08; OECD, Economic Surveys: Italy 2026, https://www.oecd.org/en/publications/oecd-economic-surveys-italy-2026_539538b2-en/full-report/maintaining-the-reform-momentum-and-strengthening-the-public-finances_3b70b4c6.html, read 2026-12-08; Italy Parliamentary Budget Office/Senate dossier, https://www.senato.it/show-doc?id=1477488&leg=19&part=dossier_dossier1-sezione_sezione8-h1_h12&tipodoc=DOSSIER, read 2026-12-08; Portugal Tax Authority, NHR regime, https://info.portaldasfinancas.gov.pt/en/tax-information/getting-started-in-portugal/non-habitual-resident/register-as-a-non-habitual-resident/Pages/default.aspx, read 2026-12-08; Portugal Tribunal de Contas, 2025 Tax Expenditure Report (2024 data), https://info.portaldasfinancas.gov.pt/pt/dgci/divulgacao/Area_Beneficios_Fiscais/Assessment_Report_Tax_Expenditure_Portugal/Documents/U-TAX_Relatorio_Despesa_Fiscal_2025.pdf, read 2026-12-08; Swiss Federal Tax Administration, Lump-sum taxation, https://www.efd.admin.ch/en/lump-sum-taxation, read 2026-12-08; Henley & Partners, Private Wealth Migration Report 2025 country flows, https://www.henleyglobal.com/publications/henley-private-wealth-migration-report-2025/country-wealth-flows, read 2026-12-08; Henley & Partners, Private Wealth Migration 2026, https://www.henleyglobal.com/newsroom/press-releases/henley-private-wealth-migration-report-2026, read 2026-12-08; repo: project/briefs/open/328r-wealth-tax-migration-and-the-attraction-of-favourable-regimes.md; model-specs/inputs.md (I-D5a–d); model-specs/effects.md (M1); model/model_v3/levers.json; research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md (main b72f6b7)
verified: unverified
confidence: medium
status: new
---

## Answer

The best UK evidence is that internationally mobile high-wealth taxpayers respond to tax changes, but **the response is much smaller than a simple “wealth tax causes capital flight” story suggests**. The strongest UK quasi-experiment (the 2017 deemed-domicile reform) finds a modest emigration response among a particularly mobile non-dom group. France's official data show gross outflows of wealth-tax payers before 2018, but after its wealth-tax reform returns exceeded departures. Norway's pre-2022 data show a net inflow of wealth among the high-wealth group; a new 2026 study of the 2021–24 tax changes estimates at most 100 reform-induced departures and no detectable fall in business investment.

There are also examples of favourable regimes attracting high-net-worth residents, especially Italy, Switzerland and Portugal. But arrival counts and estimated wealth flows do not identify how much is caused by tax policy, and tax authorities often cannot observe the foreign income or wealth needed to calculate the counterfactual tax base.

**No credible annual net inflow of taxable wealth as a percentage of the UK WDT payer base can be estimated.** For M1, use **0% central**. Keep the existing −2% to +2% per year for 10 years only as an intentionally wide stress test, not as an evidence-based range. The existing I-D5a total-base-loss estimate already includes migration among all behavioural responses; M1 must not double-count that migration or avoidance.

## 1. UK evidence: non-dom migration is the best available quasi-experiment

### 1.1 The 2017 deemed-domicile reform

Advani, Burgherr and Summers (2023) use HMRC administrative data to study the 2017 reform that brought long-staying non-doms into the standard tax system. The affected group had lived in the UK for at least 15 of the previous 20 years. The reform reduced their effective net-of-average-tax rate by **18%**.

Their central estimate is that the emigration rate rose by **0.26 percentage points for each 1% fall in the net-of-tax rate**, with an upper bound of 0.4 percentage points. For an 18% reduction, that implies an increase of about **4.7 percentage points** in the emigration rate in the central estimate and 7.2 points at the upper bound. [Reported/derived; IZA DP 16432, 2023, abstract and migration results; read 2026-12-08.]

The study finds that:
- the affected group was highly internationally connected, concentrated at the top of the income distribution (86% in the top 1% and 29% in the top 0.1% once offshore investment income is included);
- the emigration response was modest relative to the prior fears;
- those who stayed reported substantially more income and paid more tax; average income tax paid rose by over 150%, around £100,000 per person per year after accounting for the fixed charge;
- the reform did not cause a mass exodus. [Reported; IZA DP 16432; read 2026-12-08.]

HMRC's 30 October 2024 evaluation provides a separate administrative assessment:
- more than **9,800**, and perhaps up to 15,600, non-domiciled taxpayers remained in the UK after becoming deemed domiciled;
- around **17,000 new non-domiciled taxpayers** continued to arrive each year;
- the affected remittance-basis group was **4–5% more likely to leave** after the change;
- deemed-domiciled taxpayers under the 15-year rule were **10–12% more likely to leave** in the tax year ending 2018 than before the reform. [Reported; HMRC, 2024, executive summary and section 6; read 2026-12-08.]

These are measures of the likelihood of leaving among a specific group, not the share of all UK wealth or all WDT payers that emigrated. The affected group is unusually mobile and has international family, work and asset connections. It is not representative of the whole UK resident wealth-tax base.

HMRC's latest non-dom statistics cover tax year ending 2025, before the 6 April 2025 switch to the new residence-based foreign-income regime. They record around **8,600 newly arrived non-domiciled taxpayers and 9,000 outflows** in that year. [Reported; HMRC, statistical commentary, Figure 3; read 2026-12-08.] These are population flows, not millionaire migration or wealth-weighted flows.

### 1.2 What this implies for I-D5c

The current I-D5c central of 6% is broadly consistent with the order of magnitude of the 2017 non-dom response, but its interpretation needs tightening:
- it is an incremental response among a particularly mobile affected group, not a 6% annual migration rate for all WDT payers;
- the 4–5% and 10–12% HMRC results are relative likelihood changes, while the 0.26 percentage-point estimate is a change in emigration probability per 1% net-of-tax-rate change;
- the reform reduced the net-of-tax rate by 18%, so the central implied response is about 4.7 percentage points, not a 6% annual wealth-base loss;
- none of these figures measures the value of wealth leaving relative to the whole WDT payer base.

I-D5c should remain a foreign-/group-transfer judgement, not be treated as a measured UK-wide wealth-base elasticity. The 2024 HMRC evaluation is stronger evidence than the secondary summary cited in the current register and should be added to the source trail.

## 2. France: migration responded to wealth-tax reform, but flows are small and the base changed

The French tax administration's data, reproduced in the Cour des comptes report of 1 December 2025, track departures and returns of households liable for ISF and then IFI:

| Period | Departures | Returns | Net count |
|---|---:|---:|---:|
| 2011–16 | Average about 950 per year | Average about 370 per year | Net outflow |
| 2018–21 | Average about 260 per year | Average about 380 per year | Net inflow |

[Reported; Cour des comptes, 2025, pp.94–96; read 2026-12-08. The 2017/18 transition is not directly comparable because the tax base changed.]

The 2018 reform replaced the broad ISF wealth tax with the narrower real-estate wealth tax (IFI), alongside the introduction of the flat tax on capital income. The number of taxpayers fell mechanically from around **360,000 to 130,000**, because most financial wealth was removed from the base. This is not a migration response.

The French capital-tax reform evaluation reports that:
- from 2003 to 2016, around **750 ISF households per year** left on average, about **2 per thousand** of those liable;
- the net taxable assets of households leaving averaged **€3bn per year**, around **0.4% of the total net assets declared by ISF taxpayers**;
- departures fell after the reform announcement and the number of returns exceeded departures from 2018 onward, but the authorities stress that small numbers, the changed tax base and non-tax reasons for migration prevent a causal wealth-flow estimate. [Reported; France Comité d'évaluation, 2019/2020 and Cour des comptes 2025; read 2026-12-08.]

The 2023 evaluation says that between 2018 and 2021 there were on average around 380 returns and 260 departures each year. In 2021, returnees paid about **€5.5m of IFI** in 2022, compared with about **€3.8m** of IFI paid in 2019 by those who left. These amounts were small relative to national IFI receipts. [Reported; France Comité d'évaluation, 2023, p.5; read 2026-12-08.]

France therefore supports a real migration response at the margin, but the gross wealth flow was around 0.4% of the declared wealth-tax base per year before reform, and the post-reform count balance turned positive. It does not support a large, permanent net outflow assumption.

## 3. Norway: new evidence narrows the “wealth-tax exodus” claim

### 3.1 Before the 2022 reforms

Norway's 2022 tax commission reports data on 2,864 individuals with high net wealth:
- 130 moved out over 2011–2021;
- 115 moved back;
- the average number leaving was around 11 per year;
- the aggregate net wealth of those leaving was **NOK 18bn** over the period (about NOK 1.6bn per year);
- the aggregate net wealth of those arriving was **NOK 33.3bn** (about NOK 3bn per year).

The wealth brought in was therefore substantially greater than the wealth taken out during this period. [Reported; Norway Ministry of Finance, NOU 2022:20, chapter 11; read 2026-12-08.] This does not include the later 2022–24 tax changes.

### 3.2 The 2021–25 tax changes

Ring's September/October 2026 Yale/NBER working paper studies the Norwegian reforms of 2021–24, which raised dividend taxes, removed migration-related capital-gains loopholes and nearly doubled the effective marginal tax rate on business wealth.

The paper finds:
- clear migration effects, but concentrated among the **top 0.1%** and mostly in 2022–23;
- at most **100 individuals** left because of the reforms;
- no significant reduction in the inflow of startup founders or inventors;
- no evidence that Norwegian-owned firms reduced investment, paid more dividends or became more likely to fail;
- wealth-tax revenue would have increased by **75% from 2021 to 2024** absent migration, compared with an actual increase of **71.5%**. [Reported; Ring, Taxing Entrepreneurial Wealth, 2026, abstract and results; read 2026-12-08.]

This is a working paper, not yet a settled peer-reviewed estimate. It is nevertheless the most recent direct quasi-experimental evidence located. It suggests that even a large tax change can produce a concentrated migration response without a material aggregate investment response.

## 4. Inbound wealth under favourable regimes

### 4.1 Italy

Italy's flat tax for new residents charges a fixed annual amount on foreign-source income, with an additional amount for family members. The main charge rose from €100,000 to €200,000 in August 2024 and to **€300,000 for new residents from 1 January 2026**. It applies for up to 15 years and does not impose the ordinary foreign-wealth tax on qualifying foreign assets. [Reported; Italian Parliamentary Budget Office/Senate dossier, 2026; Henley & Partners 2026; read 2026-12-08.]

The available numbers:
- **1,495** taxpayers used the regime in 2023, up from 803 in 2021 and 263 in 2018; receipts were about **€118m** in 2023. [Reported; Italian Revenue Agency figures reproduced by The Local, 1 Dec 2025; read 2026-12-08.]
- A 2026 press report citing Assonime says **2,468 foreign millionaires** used the regime in 2025, 553 more than in 2024, and that the tax raised €238m. This is an industry estimate/report, not a complete official wealth-migration account. [Reported; Assonime figures reproduced by Corriere della Sera, 1 Jul 2026; read 2026-12-08.]

The OECD's 2026 Italy survey is unusually candid about the data limitation: in 2023 the regime applied to over 1,500 individual taxpayers, many of whom were family members; there are no investment or other obligations; tax authorities do not collect the relevant foreign-income data and cannot calculate the tax that would have been paid under the ordinary regime or the economic activity generated by the arrivals. The OECD says evidence on broader economic benefits is unclear. [Reported; OECD Economic Survey: Italy 2026, section on the new-resident regime; read 2026-12-08.]

Italy demonstrates that a predictable preferential regime can attract wealthy new residents, but not that it produces a known net wealth-base inflow or a positive fiscal return after foregone tax.

### 4.2 Portugal

Portugal's Non-Habitual Resident (NHR) regime was repealed for new entrants from **1 January 2024** and replaced by a narrower tax incentive for scientific research and innovation. Existing NHR beneficiaries retain the original 10-year period. [Reported; Portuguese Tax Authority, NHR registration page; read 2026-12-08.]

The 2025 Portuguese tax-expenditure report gives:
- 14,313 new NHR registrations in 2024, up 12.5% on 2023;
- €1.741bn of tax expenditure for NHR in 2024;
- 48,723 tax returns using the regime;
- 50 returns (0.1% of declarations) accounted for 24.2% of the tax expenditure. [Reported; Tribunal de Contas, 2025 report, NHR section; read 2026-12-08.]

The tax expenditure is not the amount of wealth imported, nor a measure of net fiscal gain. It includes existing 10-year beneficiaries, and the tax authority does not identify how much foreign wealth or investment is attributable to the regime. The new IFICI regime had 946 registrations by May 2026, with 92 beneficiaries for 2024; its tax expenditure was about €1.5m in 2025. [Reported; Tribunal de Contas figures reproduced by BCA, 2026; read 2026-12-08.]

### 4.3 Switzerland

Switzerland's expenditure-based lump-sum taxation is available to qualifying foreign nationals resident in Switzerland who are not gainfully employed there. At the end of 2018, **4,557 people** used the regime and paid **CHF 821m** in tax. They represented fewer than 0.1% of Swiss taxpayers. The Federal Tax Administration says current statistics must be obtained from the cantons. [Reported; Swiss Federal Tax Administration, 10 Apr 2024; read 2026-12-08.]

This is evidence that a tailored regime can attract a small, high-value population, but there is no current official count of the net wealth brought in, no counterfactual tax bill, and no causal estimate of additional economic activity.

### 4.4 Millionaire migration estimates

Henley & Partners' 2025 provisional report estimates the following net millionaire flows and the estimated investable wealth held by those moving:

| Destination | Net millionaire inflow | Estimated wealth of movers |
|---|---:|---:|
| Italy | +3,600 | US$20.7bn |
| Switzerland | +3,000 | US$16.8bn |
| Portugal | +1,400 | US$8.1bn |
| Singapore | +1,600 | US$8.9bn |
| UAE | +9,800 | US$63.0bn |
| USA | +7,500 | US$43.7bn |

[Reported; Henley & Partners, Private Wealth Migration Report 2025, country flows; read 2026-12-08.]

These are proprietary estimates of millionaires with at least US$1m in investable wealth, not official migration statistics or all-asset net worth. They do not identify the tax regime responsible for the move. The report's 2026 press release describes Italy, Switzerland and Greece as attractive destinations and the UK as under pressure, but it does not provide a causal tax elasticity. [Reported; Henley & Partners, 16 Jun 2026; read 2026-12-08.]

Use these data as evidence that internationally mobile wealth can relocate, not as an estimate of the amount a UK tax reform would attract.

## 5. What can be said about net flows?

The available evidence points in different directions:
- UK non-dom reform: a modest increase in emigration among a highly mobile group, but most stayed and tax paid by those staying increased substantially.
- France before 2018: gross departures around 0.4% of the declared wealth-tax base per year; after reform, returns exceeded departures, with small counts.
- Norway 2011–21: wealth arriving exceeded wealth leaving in the observed high-wealth group.
- Norway 2022–25: at most 100 reform-induced departures, concentrated in the top 0.1%; little measured effect on firms or startup founders.
- Italy, Portugal and Switzerland: favourable regimes attract some new residents, but tax authorities cannot reliably quantify the counterfactual taxable wealth or net fiscal return.
- Henley: global net millionaire flows are sizeable, but are not tax-causal and use a narrower investable-wealth definition.

No source provides a wealth-weighted, annual net migration flow as a percentage of the whole UK WDT payer base. Nor is there a consistent measure of inbound wealth that is newly taxable under UK residence rules.

## 6. Implications for I-D5a–d and M1

### 6.1 I-D5a–d

The current input register distinguishes:
- I-D5a: total taxable-base loss from all behavioural responses to a 1% annual wealth tax, 7–17% over 4–8 years;
- I-D5b: avoidance/under-reporting component, 3.5–8.5%;
- I-D5c: share of affected people leaving UK tax residence, 0–11%, central 6%;
- I-D5d: valuation understatement for discretionary assets, 0–22%.

These should not be added together as if independent. I-D5a is a total response estimate and already includes migration and avoidance. I-D5b and I-D5d are decompositions or specific mechanisms within that total. M1 is a separate scenario, so it must be made clear whether it represents migration/investment not already captured by I-D5a, or it will double-count the same behavioural losses.

The 2023 UK non-dom study and 2024 HMRC evaluation are a stronger source for I-D5c than a generic foreign migration assumption. They support a small but non-zero response among long-staying non-doms; they do not justify applying the same rate to the full WDT payer population.

### 6.2 M1 units and scale

M1 is an annual **percentage of payer wealth**, positive or negative, applied for ten years. It is a stock-flow assumption, not a headcount migration rate.

If interpreted as a compounded annual change:
- +2% per year for 10 years increases the payer wealth base by about **21.9%**;
- −2% per year for 10 years reduces it by about **18.3%**.

[Calculated using compounding; exact model effect depends on whether the driver adds a rate to annual class growth or a fixed base flow.]

The observed migration figures do not support a 2% annual change in the entire payer wealth base. France's gross annual outflow was about 0.4% of its declared wealth-tax base before the 2018 reform, and that was a gross outflow before returns and inbound migration. The Norwegian 2026 study finds a small number of reform-induced departures and no significant investment reduction. The UK 2017 non-dom reform provides an emigration probability change, not a 2% wealth-stock flow.

M1 also combines "investment and migration" in the positive case and "flight and avoidance" in the negative case. These should be separate if the model is to be interpreted:
- migration changes tax residence and the personal wealth base;
- inbound investment may change the ownership of UK assets, but a foreign-owned UK asset is not necessarily in the UK resident's WDT base;
- avoidance and under-reporting are already represented in I-D5a/b/d;
- investment return and domestic asset accumulation are already part of the wealth-growth and reinvestment model.

### 6.3 Recommended evidence treatment

- M1 central: **0% annual net inflow/outflow**.
- Evidence-based numerical range for the whole payer base: **none available**.
- Existing −2% to +2% per year for 10 years: retain only as a stress test, not a sourced range.
- If the model requires a narrower illustrative migration stress, use the UK non-dom 2017 result as a group-specific departure probability (about +4.7 percentage points for an 18% net-of-tax-rate decline), not as a wealth-base flow. Do not convert it to an annual payer-wealth percentage without wealth-weighted data.

## What I could not check

1. No UK administrative dataset was found that measures annual inbound and outbound net wealth of all WDT-relevant taxpayers by wealth percentile.
2. The UK non-dom evidence concerns a highly mobile, internationally connected group and cannot be applied directly to UK-born or domestically rooted wealth holders.
3. France's 2018 ISF-to-IFI reform changed the tax base so much that post-reform taxpayer counts cannot be compared directly with pre-reform counts.
4. The Norwegian 2026 study is a working paper; it is new and not yet a settled peer-reviewed estimate.
5. The Italy and Portugal preferential-regime data do not provide a full counterfactual tax liability or the amount of new taxable wealth generated.
6. Henley & Partners' wealth migration estimates are proprietary, not official, and not causal estimates of tax policy.
7. No defensible conversion from the number of migrants to a share of UK payer wealth was possible without wealth-weighted migration data.

## Suggested next step

The guru should update I-D5c's source trail with the 2023 Advani–Burgherr–Summers study and HMRC's 2024 evaluation, while keeping the transferability caveat. Keep M1 at zero central and retain ±2% only as a stress. If M1 is retained, separate migration, inbound investment and avoidance so that the same response is not counted again in I-D5a/b/d.
