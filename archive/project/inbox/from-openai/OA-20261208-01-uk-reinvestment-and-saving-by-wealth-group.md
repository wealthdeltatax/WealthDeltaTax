---
id: OA-20261208-01
type: web-research
question: Which of situations (a) and (b) is closer to UK saving and reinvestment behaviour among WDT payer wealth groups?
in-reply-to: 322r
supersedes: none
repo-commit: b72f6b7
sources: Resolution Foundation, Before the fall (8 Oct 2025), https://www.resolutionfoundation.org/app/uploads/2025/10/Before-the-fall.pdf, read 2026-12-08, pp. 4-8, 19-24, 59; ONS Wealth and Assets Survey guide, revised 24 Jun 2026 and notice 13 Oct 2026, https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/debt/methodologies/wealthandassetssurveyqmi, read 2026-12-08; ONS Total Wealth dataset notice 3 Dec 2026, https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/totalwealthwealthingreatbritain, read 2026-12-08; Bank of England Monetary Policy Report, Nov 2023, https://www.bankofengland.co.uk/monetary-policy-report/2023/november-2023, read 2026-12-08; repo: project/briefs/open/322r-uk-reinvestment-and-saving-by-wealth-group-situations-a-and-b.md; model-specs/lever-register.md; results/268c-council-scenario/run.py; research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md; research/notes/174r-wealth-saving-evidence.md; project/briefs/done/254c-does-reinvesting-the-yield-double-count-saving.md; project/briefs/done/255c-headline-and-council-at-the-corrected-reinvestment-shares.md (main b72f6b7)
verified: unverified
confidence: medium
status: new
---

## Answer

**The public UK evidence does not establish that either situation (a) or (b) is the closer quantitative representation of payer reinvestment.** It does support a qualitative gradient: higher-income and asset-owning households tend to accumulate more, while households at the bottom have much less capacity to save and much less exposure to asset-price gains. But the evidence does not provide saving rates or capital-income reinvestment shares by wealth decile, let alone for the top 1% or 0.1%, on a consistent long-run basis.

If a directional judgement is unavoidable, (a) is the less aggressive and less unsupported specification: it confines the extra reinvestment treatment to net financial and pension wealth. Situation (b)'s uniform extra 3.509 percentage points on all four wealth classes is not evidenced. This is not a finding that (a) is empirically calibrated. Property is an important source of passive gains, but passive revaluation is not the same thing as households choosing to reinvest capital income.

For the model's aggregate wealth/GDP axis, retain the evidence framing already in 236r: 0% as a flat-ratio case, +1.1% a year as an OBR-style illustrative central, and +2.1% as historical-persistence high. These are scenario anchors, not a confidence interval. **No payer-specific central value or defensible numerical range for the reinvestment share can be estimated from the public evidence reviewed here.** The 1.1% and 2.1% cases should therefore remain modelled situations, not be described as measured UK payer growth rates.

## Evidence

### 1. Active saving versus passive revaluation

Broome and Kanabar's Resolution Foundation report *Before the fall* (8 October 2025), based on the ONS Wealth and Assets Survey (WAS), provides the strongest recent UK decomposition located.

- Across 2010–12 to 2020–22, passive accumulation (asset-price changes) accounted for **53%** of average family wealth growth; active accumulation accounted for **47%**. [Reported; RF, p. 21, Figure 7 and accompanying text; read 2026-12-08.]
- In the latest two-year period, 2018–20 to 2020–22, active accumulation accounted for only **40%** of the increase, implying passive accumulation accounted for **60%**. [Reported; RF, pp. 4 and 21; read 2026-12-08.]
- The latest-period result was affected by exceptional house-price growth, including the stamp-duty holiday. The decomposition excludes defined-benefit pensions and pensions in payment, so it likely understates the contribution of passive changes to total wealth. [Reported; RF, p. 21, footnote 19; read 2026-12-08.]

This is not a direct observation of saving alone. RF defines active accumulation as the residual after estimated passive returns and says it includes net saving, debt changes and wealth transfers. Passive accumulation is estimated by applying external returns to initial asset holdings. It is a useful decomposition, but it does not identify the proportion of each class's capital income that households consume rather than reinvest.

The two-year passive returns also differ by wealth group. RF Figure 9 reports median passive asset-price returns of about **8%** for the middle wealth quintile and **0%** for the bottom quintile between 2018–20 and 2020–22. [Reported; RF, p. 24, Figure 9 and text; read 2026-12-08.] Returns are concentrated in the middle and upper parts of the distribution, but are not monotonically increasing with wealth: the report notes that the very wealthiest sometimes have slightly lower returns than upper-middle groups because of differences in asset composition. In 2020–22, the sixth wealth decile held 40% of wealth in housing, against 29% in the top wealth quintile. [Reported; RF, p. 24, footnote 23; read 2026-12-08.]

The report's mean wealth levels show the scale of the distributional gap: in 2020–22, mean family wealth per adult was about **£129,000** in the fifth wealth decile and **£1.5 million** in the top decile. [Reported; RF, p. 19, Figure 5; read 2026-12-08.] The top-to-middle average wealth gap was **£1.0 million** in 2006–08 and **£1.3 million** in 2020–22, in 2020–22 prices. [Reported; RF, pp. 4 and 19; read 2026-12-08.] These are level comparisons, not a group-specific wealth-growth rate against GDP.

### 2. Saving behaviour by income group is suggestive, not a wealth-group estimate

The same RF report finds that during the pandemic the typical family in the lowest income quintile increased liquid savings by **£80**, compared with **£4,200** in the highest income quintile, between 2019–20 and 2021–22. [Reported; RF, p. 7; read 2026-12-08.] Higher-income families were also more likely to reduce unsecured debt by £2,000 or more. [Reported; RF, p. 7; read 2026-12-08.]

The Bank of England's November 2023 Monetary Policy Report records NMG survey evidence that, within the highest income decile, the share reporting increased savings over the previous year exceeded the share reporting reduced savings by **25 percentage points**. The bottom half of the income distribution, by contrast, on average reported having fewer savings than a year earlier. [Reported; Bank of England, Monetary Policy Report, November 2023, section 3, paras around Chart 3.5; read 2026-12-08.]

These sources support a positive relationship between income and recent saving capacity. They do **not** give saving as a percentage of income, a share of capital income reinvested, or a wealth-decile estimate. Income rank and wealth rank are not interchangeable. The pandemic was also an exceptional period, not a suitable permanent calibration window.

### 3. Long-run distributional growth and the data boundary

The WAS longitudinal data can track family balance sheets across waves, but the public analysis located here does not provide a consistent 1995-to-latest series of top-decile, top-1% or top-0.1% wealth growth against GDP decomposed into saving and revaluation. RF's 2006–08 to 2020–22 comparisons establish widening absolute gaps, but do not supply the required annual group-specific decomposition.

The ONS Wealth and Assets Survey guide confirms that WAS is a biennial longitudinal survey measuring assets, savings, debt and retirement planning. Its coverage is Great Britain, not the whole UK. The survey's accredited official statistics status has been suspended from Round 8 (2020–22) while quality improvements are undertaken. [Reported; ONS guide, overview; read 2026-12-08.] The ONS reports overall response rates of **43%** in Round 8 and **29%** in Round 9 (2022–24); lower response rates make granular subgroup estimates less precise. [Reported; ONS guide, Table 2; read 2026-12-08.]

There is also a current data-quality caveat: on 3 December 2026 the ONS announced corrections to a small number of hybrid/other pension classifications and active defined-benefit pension retirement-age caps affecting Rounds 7 and 8, with corrected tables to be updated alongside a full back-series release. [Reported; ONS Total Wealth dataset notice, 3 December 2026; read 2026-12-08.] The RF 2025 analysis predates this correction. Its results remain useful evidence, but should not be treated as a final corrected Round 8 calibration.

The top 1% and top 0.1% are particularly difficult: survey non-response and under-capture of complex, offshore and trust wealth are known limitations, and the published RF decomposition is not a top-tail saving-rate study. I found no public UK estimate that directly measures the fraction of capital income reinvested by the top 0.1%.

### 4. What this means for situations (a) and (b)

The repository defines (a) as 1.1% payer-wealth growth with net financial and pension wealth reinvested, at s = 68.64%; (b) as 2.1% growth with all four classes receiving an extra 3.509 percentage points, in results/268c-council-scenario/run.py (main b72f6b7). The corrected 255c work says the 1.1% net-financial-and-pension case uses s = 68.64%, while 2.1% under that reading needs s = 98.17%; the all-class reading is a separate route and not the same reinvestment parameter. [Repo report; project/briefs/done/255c-headline-and-council-at-the-corrected-reinvestment-shares.md, Implementation notes; main b72f6b7.]

The evidence does not map directly onto either setting:

- RF's active/passive decomposition says that much recent wealth growth came from revaluation rather than active saving. That cautions against interpreting a higher wealth-growth case as evidence of a higher household reinvestment rate.
- Higher-income households save more in absolute liquid pounds and report stronger recent saving than the bottom half. This supports a gradient, but cannot calibrate the payer population's saving rate.
- Property revaluation is important, but it is a passive gain, not evidence that property capital income is reinvested. Physical wealth is even less directly tied to a measurable stream of reinvestible capital income.
- The model's payer population is not simply the top decile: the lever register's I-D4b central says 52.4% of adults are at or above the threshold, holding 91.5% of total wealth (I-D4b/I-D4c; both are modelled from Round 8 and partly judgement-based). [Repo source; model-specs/inputs.md, rows I-D4b and I-D4c; main b72f6b7.] Evidence for the top decile alone cannot be applied to all payers.

So (b) is directionally consistent with the proposition that wealthier households have greater capacity to accumulate, but its uniform extra gain across all four classes is not evidenced. (a) is a narrower and less aggressive assumption, but its exact 68.64% is also not a measured UK reinvestment share. **The data cannot choose between them.**

### 5. Model-unit central and range

For the aggregate wealth/GDP ratio, 236r's evidence review already distinguishes the relevant concepts and gives scenario anchors of 0%, +1.1% and +2.1% annual log drift. The +1.1% value is derived from the OBR's July 2026 assumption to carry forward about half the historical wealth-growth/GDP-growth differential; +2.1% is approximately the full historical-persistence case. [Repo source; research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md, section 6; main b72f6b7.] The note explicitly cautions against subtracting GDP growth from JST asset returns and calling the result household wealth/GDP drift.

For the **payer-specific** rate requested here, no central estimate can be defended. Nor can a statistical range be estimated. A defensible presentation is therefore:
- aggregate wealth/GDP scenario axis: 0%, +1.1%, +2.1% (scenario anchors, not a confidence interval);
- payer reinvestment: retain (a) and (b) as explicit alternative model situations, label both as assumptions, and do not assign empirical probabilities or claim that (b) is the UK-measured case.

## What I could not check

1. No WAS microdata were downloaded or analysed. The safeguarded 2006–2022 dataset is available through UK Data Service study 7215, but access is restricted; no individual-level saving-rate calculation was attempted.
2. I did not construct a top-decile/top-1%/top-0.1% wealth/GDP series for 1995 to the latest year, or a matched annual active/passive decomposition. Public sources reviewed do not supply that complete result.
3. I did not calculate capital income received and consumed/reinvested by wealth group. The public sources provide balance-sheet changes and survey responses, not a complete capital-income use account.
4. RF's 2025 decomposition and Figure 9 are GB estimates and exclude DB pensions and pensions in payment from the passive-gain decomposition.
5. The 3 December 2026 ONS Round 7/8 corrections have been announced, but I did not obtain the corrected workbooks or quantify their effect on the published RF decomposition.
6. No source was found for a UK top-0.1% reinvestment share.

## Suggested next step

The guru should fill the lever register with the evidence boundary rather than a fabricated calibration: retain (a)/(b) as unweighted situations; cite the RF active/passive split and the income-group saving gradient; state that no UK wealth-decile reinvestment rate is available. If a numerical wealth-group gradient is required, commission a separate safeguarded WAS microdata analysis with wealth-ranked net saving, income, capital income, transfers and revaluation separated, and test the result against the ONS's corrected Round 7/8 tables.
