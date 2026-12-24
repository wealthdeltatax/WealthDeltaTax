---
id: OA-20261208-05
type: web-research
question: Does a lower household tax burden reduce welfare, health and pension demand, and can the effect be calibrated to S1 or 321c's spending scalar?
in-reply-to: 326r
supersedes: none
repo-commit: b72f6b7
sources: Cribb et al., IFS, Do disability benefit claims rise when other benefits are cut? (12 Dec 2025), https://ifs.org.uk/publications/do-disability-benefit-claims-rise-when-other-benefits-are-cut, read 2026-12-08; Hoynes, Joyce and Waters, IFS Deaton Review, Benefits and tax credits (1 Feb 2023), https://ifs.org.uk/publications/benefits-and-tax-credits, read 2026-12-08; O'Brien, IFS, The effect of tax incentives on retirement saving (15 Oct 2024), https://ifs.org.uk/publications/effect-tax-incentives-retirement-saving, read 2026-12-08; Miller et al., Does Income Affect Health? Evidence from a Randomized Controlled Trial of a Guaranteed Income, NBER WP 32711 (July 2024, revised Jan 2026), https://www.nber.org/papers/w32711, read 2026-12-08; Hämäläinen, Simanainen and Verho, Health effects of cash transfers: Evidence from the Finnish basic income experiment (Oct 2025), https://doi.org/10.1016/j.jpubeco.2025.105480, read 2026-12-08; OBR, Fiscal risks and sustainability July 2026, https://obr.uk/frs/fiscal-risks-and-sustainability-july-2026/, read 2026-12-08; repo: project/briefs/open/326r-does-a-lower-tax-burden-reduce-welfare-health-and-pension-demand.md; project/briefs/open/321c-government-spending-that-does-not-grow-with-gdp.md; model-specs/effects.md; model-specs/coarse-effects-plan.md; model-specs/comparator.md; results/311c-effects-stage-one/report.md (main b72f6b7)
verified: unverified
confidence: medium
status: new
---

## Answer

**The hypothesis is plausible for some means-tested and health-related benefit claims, but there is no evidence that a general reduction in household tax burdens produces a large, broad reduction in public spending on welfare, health and pensions.** The UK evidence is mixed and asymmetric: reducing household income through benefit cuts has increased disability-benefit claiming in several quasi-experiments, but that does not establish an equal and opposite response to tax cuts. The health-service evidence is mixed, and private pension-saving responses to tax incentives are small. State pension expenditure is primarily driven by demographics, eligibility and uprating rules, not by short-run household tax burdens.

The strongest UK causal evidence is an IFS study of four reforms. It estimates that a 1% fall in income was associated with a 0.4–1.1% increase in disability-benefit claiming in two reforms that provide relatively clean income effects; the benefit-cap case gives a larger −1.8 elasticity but includes a stronger financial incentive to claim. The study's rough aggregate calculation attributes **£900 million, or 13%, of the £7 billion rise in disability-benefit spending from 2010 to 2019** to non-health benefit cuts and direct-tax changes. The authors stress that this is a back-of-the-envelope estimate. [Reported; IFS, 12 Dec 2025, executive summary; read 2026-12-08.]

This supports a possible income-to-disability-benefit channel, but it does not provide a public-spending elasticity for all welfare, health and pensions. No evidence supports a central S1 value above zero or a numerical aggregate spending elasticity below one. The evidence-led settings are therefore:
- **S1 / effect_spend_share: central 0.0.** The existing 0–0.5 range is a hypothesis sweep, not an empirically supported interval.
- **321c / effect_spend_elast: central 1.0.** Retain 0.5–1.5 as a sensitivity range, not a data-derived range. OBR's 0.8 income elasticity for health spending is category-specific and is not the same parameter.

## 1. Welfare: some income sensitivity, but programme substitution matters

### 1.1 UK quasi-experimental evidence

Cribb, Karjalainen, Latimer, Ray-Chaudhuri and Waters (IFS, 12 December 2025) study four reforms to non-health-related benefits:
- 2011 cuts to housing benefit for private renters;
- the increase in women's state pension age from 60 to 65 between 2010 and 2018;
- the 2016 lowering of the benefit cap;
- the lone-parent obligation, which expanded job-search requirements between 2008 and 2012.

Each reform increased disability-benefit receipt. Two also increased incapacity-benefit receipt. [Reported; IFS 2025, executive summary; read 2026-12-08.]

| Reform | Income effect on affected group | Change in disability-benefit receipt | Implied income elasticity | Timing / caveat |
|---|---:|---:|---:|---|
| 2011 housing-benefit cuts | −£667/year, −3.3% of income after 2 years | +3.5% (221,000 to 229,000 claimants among affected) | **−1.1** | Closest to a pure income effect; low-income private renters |
| Female state pension age rise | −£8,100/year, −20% until new SPA | +0.9 pp (11.4% to 12.3%), +7% proportionally | **−0.4** | Cohort-specific women in early 60s; 2010–18 |
| 2016 benefit-cap reduction | −11% income | +20% relative claimant rate after 1 year | **−1.8** | Upper bound: disability-benefit claims also exempt recipients from the cap, raising the financial return to claiming |
| Lone-parent obligation | No direct income change | +3.3 pp incapacity receipt; +0.7 pp disability receipt | Not an income elasticity | Employment rose 4.4 pp, but the policy generated virtually no fiscal saving |

[Reported; IFS 2025, executive summary and Box 1; read 2026-12-08.]

The first two estimates suggest that lower income can raise disability-benefit claiming among affected groups. If one mechanically reversed the sign, a 1% income increase would imply 0.4–1.1% fewer disability claims in those groups. **That symmetry is not tested by the study**, and the results do not apply to all benefit claimants or to all public spending.

The IFS authors distinguish two mechanisms:
1. an actual health effect, where lower income increases stress, worsens housing or reduces access to nutritious food;
2. a take-up effect, where lower income increases the value of claiming a disability benefit even if health itself has not changed.

Their design cannot distinguish these channels. [Reported; IFS 2025, section 1 and Box 1; read 2026-12-08.]

### 1.2 Aggregate fiscal magnitude

The same report finds that non-health working-age benefit spending fell **23%**, from £107bn in 2010–11 to £83bn in 2019–20 (2025–26 prices). Over the same period, health-related working-age benefit spending rose from £30bn to £40bn. [Reported; IFS 2025, section 2, Figure 2; read 2026-12-08.]

The authors' rough calculation attributes **£900m** of the £7bn rise in disability-benefit spending during 2010–19 to the combined effect of non-health benefit cuts and direct-tax changes. This is **13%** of the increase. The calculation applies the housing-benefit elasticity to all changes, so it is explicitly approximate; the true figure may be higher or lower. The authors conclude that the mechanism explains only a relatively small share of the rise in disability spending. [Reported; IFS 2025, executive summary; read 2026-12-08.]

This is important counter-evidence to a broad spending-reduction claim. Lowering non-health benefit support did not simply eliminate demand for state support; some demand shifted towards health-related benefits. The lone-parent reform also increased employment but produced virtually no fiscal saving once the rise in health-related claims was included.

The IFS Deaton Review's broader review of UK benefits reaches a similar caution: reforms have pushed more people into work, but often part-time, low-paid work with limited progression; tax-credit expansion increased employment among lone parents by around 5 percentage points, but the fiscal savings were small and not statistically significant. [Reported; Hoynes, Joyce and Waters, 2023, executive summary and section on tax-credit reforms; read 2026-12-08.]

### 1.3 What this means for a tax reduction

A tax reduction raises disposable income only for the households receiving it. Its effect on benefit claims depends on:
- who receives the tax reduction;
- the size of the increase relative to household income;
- whether the claimant is in a means-tested programme;
- whether the benefit is health-related and non-means-tested;
- whether the change alters work incentives or eligibility;
- whether the tax reduction changes income permanently or temporarily.

A tax cut for higher-income households cannot be assumed to reduce welfare claims among the low-income groups that account for much of the observed income sensitivity. The WDT's distributional effects would need to be mapped to household income and benefit eligibility before this channel could be estimated.

## 2. Health: income can improve health, but service demand need not fall

### 2.1 UK evidence and the OBR health elasticity

The OBR's July 2026 FRS uses an income elasticity of **0.8** for health spending: a 1% increase in national income is associated with around 0.8% higher real health spending, before demographic and other cost pressures. Its baseline also includes 0.4 percentage points of annual real growth from demographic factors and 1.0 percentage point from other cost pressures. [Reported; OBR FRS July 2026, paras 3.15–3.16; read 2026-12-08.]

This is an aggregate income elasticity for the health budget, not an estimate of the effect of a household tax cut. It does, however, contradict a simple assumption that higher household incomes automatically reduce healthcare spending. Higher incomes can increase the use of healthcare and the demand for higher-quality or more intensive treatment, even while improving some health outcomes.

In the UK, NHS care is largely free at the point of use. A reduction in income tax does not directly change the price of an NHS consultation or treatment. The income effect on underlying health, private care substitution and NHS utilisation are separate mechanisms. There is no UK causal estimate located that converts a £1 increase in average household disposable income into a reduction in NHS spending.

### 2.2 Randomised cash-transfer evidence from comparable countries

The evidence from cash-transfer experiments is mixed:

- **United States:** Miller et al. (2024, revised January 2026) study a randomised guaranteed-income experiment in which 1,000 low-income adults aged 21–40 received $1,000 per month for three years, while 2,000 controls received $50 per month. The treatment increased emergency-department and outpatient-care use and medical spending, but produced no measurable improvement across several physical-health outcomes over the three-year period. [Reported; NBER WP 32711, abstract; read 2026-12-08.]
- **Finland:** Hämäläinen, Simanainen and Verho (2025) find that the basic-income experiment increased average income by 9–11%; psychotropic-drug use fell by 8–11%, with suggestive evidence of fewer outpatient visits for mental-health issues, but no significant effect on other measured health outcomes. [Reported; Journal of Public Economics 250, 2025, abstract; read 2026-12-08.]

The Finnish results are consistent with an income-related improvement in mental health. The US experiment shows that additional income can also increase measured healthcare utilisation and expenditure, at least in the short run. Neither study provides a UK NHS spending elasticity, and neither justifies a broad percentage reduction in public health spending.

The two studies also operate over three-year horizons. Long-term effects on chronic illness, hospital admissions, disability and public spending remain uncertain.

## 3. Pensions: tax incentives have a weak effect on private saving, not on state pension liabilities

O'Brien's IFS working paper (15 October 2024) uses employer-reported pension contribution data for employees in Great Britain from 2005 to 2019. It exploits a kink in the income-tax schedule to estimate the responsiveness of private retirement saving to the tax incentive.

Before automatic enrolment, the estimated intensive-margin elasticity was **−0.21** and extensive-margin elasticity **−0.12**. After automatic enrolment began in 2013, average responsiveness was even lower because many automatically enrolled savers were unresponsive to the tax incentive. [Reported; IFS WP 24/45, abstract; read 2026-12-08.]

This is a response to the tax price of pension saving, not to the overall household tax burden. It indicates that even targeted tax incentives produce relatively small changes in private pension saving. It does not show that lower income tax reduces the future state-pension bill.

State pension expenditure is driven primarily by:
- the number and age structure of pensioners;
- the state pension age and eligibility rules;
- the new State Pension entitlement and contribution record;
- uprating policy, including the triple lock;
- the extent of private pension provision and means-tested pensioner support.

A household tax reduction could increase private saving for some groups, but the IFS evidence suggests that the response to tax incentives is weak and depends on automatic enrolment. Any reduction in Pension Credit or other means-tested pensioner support would take time and depend on the distribution of additional wealth at retirement. There is no public UK estimate of state pension spending saved per £1 of tax reduction.

The 2025 IFS study also shows that increasing the female state pension age reduced income among affected women and increased disability-benefit claims. That is a programme-substitution effect, not a reduction in pension expenditure that can be counted as a general welfare saving.

## 4. What number can be defended for the model?

### 4.1 S1 / effect_spend_share

S1 is a level reduction in the replaced revenue that the fund must pay, applied from the first step. It is not an estimate of how much actual public-service demand falls after households pay less tax.

No aggregate causal estimate supports a central S1 value above zero. The IFS's £900m estimate is a small, uncertain part of disability-benefit spending growth, not a reduction in all health, welfare and pension spending. The other studies do not provide a UK aggregate fiscal response.

**Recommended evidence entry:**
- central: **0.0**;
- evidence-supported range: **none beyond zero**;
- model sensitivity: retain **0–0.5**, but label it as a deliberately broad hypothesis sweep, not an empirical range.

The scale is large. The nine-tax replacement basket is 31.46% of GDP in the comparator. S1 = 0.2 reduces that replacement requirement by 6.29% of GDP; S1 = 0.5 reduces it by 15.73% of GDP. [Calculated from the comparator's 31.46% GDP baseline; model-specs/comparator.md, section 1; main b72f6b7.] Those values cannot be justified by the measured disability-benefit effects.

There is also a scope mismatch: the hypothesis names welfare, health and pension demand, but S1 scales the entire replaced-tax requirement, including corporation tax, business rates, council tax, VAT, CGT, IHT and stamp duties. The lever is therefore broader than the causal story it is intended to represent.

### 4.2 321c / effect_spend_elast

The 321c scalar e changes how the replaced revenue base grows with GDP: e = 1 means one-for-one growth; e below 1 means the replacement requirement grows more slowly than GDP. It is not a direct household-income elasticity of welfare or health spending.

The OBR's health income elasticity of 0.8 is category-specific and refers to national income, not household tax burdens. It cannot be used as an aggregate e for the full replacement basket. Pension spending has demographic and uprating drivers; working-age welfare has eligibility and programme-substitution effects; health has separate demographic and cost pressures.

**Recommended evidence entry:**
- central: **e = 1.0**, the neutral OBR-style assumption for most categories;
- evidence-based aggregate range: **none can be defended**;
- model sensitivity: retain **0.5–1.5** as a hypothesis sweep, explicitly not as an empirical range.

The evidence does not justify moving the aggregate central below 1.0. If the model later separates health, welfare and pensions, health can have an income-elasticity reference of 0.8, but the age and non-demographic cost pressures must be added separately.

## 5. Conclusion

The evidence supports a narrow proposition: **when low-income households lose income, disability-benefit claiming can rise, and some of the fiscal savings from cutting non-health benefits may be offset by higher health-related benefit spending.** This makes it plausible that a sustained increase in disposable income could reduce some benefit claims over time.

But the evidence does not establish the author's broader causal chain:
- lower tax burden does not automatically mean less welfare demand;
- higher income can improve mental health but can also increase health-service use;
- pension tax incentives have relatively weak effects on private saving;
- state pension costs remain primarily demographic and policy-driven;
- there is no UK estimate of total public spending saved per £1 of household tax relief.

**No positive central S1 or aggregate e below 1 is supported.** The model should retain these as hypotheses and measure the fiscal break-even, not present them as empirical forecasts.

## What I could not check

1. No UK study was found that directly estimates the effect of a broad household tax reduction on total public spending on welfare, health and pensions.
2. The IFS £900m estimate is a rough back-of-the-envelope extrapolation from one benefit reform's elasticity to all benefit and direct-tax changes; it is not a measured fiscal saving from tax cuts.
3. No UK causal estimate was found for NHS spending per £1 or per 1% increase in household disposable income.
4. The US and Finnish cash-transfer studies are not UK NHS estimates and have different healthcare systems, transfer sizes and recipient groups.
5. The IFS pension elasticity estimates the response to the tax price of private pension saving, not a general income-tax reduction and not state pension expenditure.
6. No estimate was found for the long-run effect of higher private pension wealth on Pension Credit or other means-tested pensioner support.
7. No household-level simulation was run to map the WDT's distribution of tax reductions onto the income groups and benefit programmes studied in the IFS papers.

## Suggested next step

The guru should set S1 to zero as the evidence central and keep 0–0.5 as an explicitly speculative sensitivity. Keep e = 1 as the neutral central and the 0.5–1.5 grid as a model experiment. If the author wants the causal hypothesis tested more faithfully, split S1 into health-related benefits, other working-age welfare, pensioner means-tested support and NHS spending, and apply any evidence only to the affected households and programme.
