---
id: OA-20261211-04
type: brief-deliverable
question: What evidence supports the selected economic effects for 342c, what values and signed scenario ranges are defensible, and where must overlaps be controlled?
in-reply-to: 371r
supersedes: none
repo-commit: 8bcb40f
sources: repo: model-specs/effects.md; model-specs/capital-allocation-note.md; model-specs/hand-picked-point-draft.md; model-specs/lever-register.md; model-specs/assumptions-ledger.md; project/briefs/open/342c-the-selected-effects-point-and-the-combined-run.md; project/inbox/from-openai/OA-20261208-01 to OA-20261208-12 (main 8bcb40f, read 2026-12-11); OBR Fiscal risks and sustainability report July 2026 https://obr.uk/frs/fiscal-risks-and-sustainability-july-2026/ read 2026-12-11; OBR Economic and fiscal outlook October 2024 https://obr.uk/efo/economic-and-fiscal-outlook-october-2024/ read 2026-12-11; IFS Green Budget 2024 https://ifs.org.uk/sites/default/files/2024-10/IFS%20Green%20Budget%202024.pdf read 2026-12-11; IFS Capital gains tax reform https://ifs.org.uk/publications/capital-gains-tax-reform read 2026-12-11; HMRC Evaluation of the change to UK deemed domicile policy 2017 https://www.gov.uk/government/publications/evaluation-of-the-2017-change-to-uk-deemed-domicile-policy-2017 read 2026-12-11; IZA DP 16432 https://www.iza.org/en/publications/dp/16432/taxation-and-migration-by-the-super-rich read 2026-12-11; Bank of England A UK-HANK model https://www.bankofengland.co.uk/macro-technical-paper/2026/a-uk-hank-model read 2026-12-11; OBR Economic and fiscal outlook October 2026 https://obr.uk/economic-and-fiscal-outlooks/ read 2026-12-11
verified: read-only
confidence: medium
status: new
---

## Answer

**The evidence-led combined reference for 342c should be mostly zero: E1–E4 = 0, B1 = 0, M1 = 0, T1 = 0 as a model-size choice, S1 = 0, S1d = 0, and spending elasticity e = 1.0.** The 0.40 capital-share constant is supported as a broad national-accounts proxy, but it is a transmission coefficient, not evidence that productivity will rise. The 4–6p wealth-consumption response supports a separate macro mechanism, not a non-zero T1 or a GDP effect in the current model. No evidence-led non-zero combined effects package can be assembled without turning scenario assumptions into estimates.

This is not a claim that the true effects are zero. It means the reviewed evidence does not identify a defensible non-zero central value for the modelled effects. The signed ranges below are scenario grids, not confidence intervals or probability distributions. The two illustrative scenario combinations are transparent stress packages, not forecasts; the author should choose whether either is worth running.

## 1. What 342c is selecting

The effects module is a fiscal-mechanics response layer, not a structural macroeconomic model. In model-specs/effects.md, the channels are GDP, market returns, household-only returns and the fund line. GDP gains affect replaced-tax receipts and the corporate levy; wealth-tax receipts move only through payer wealth, with the assumed asset pass-through. A GDP gain therefore does not become revenue one for one.

The hand-picked-point draft says the effects point is zero and the sweeps are signed. The 342c brief says the combined point must be shown beside, never instead of, the grounded zero-effects point, and labelled “the author's judgement, not a forecast”. This note supplies the evidence side; it does not select the author's package.

## 2. Effect-by-effect evidence

### E1 — one-off output level (effect_level_pct)

- **Model / units:** one-off percentage increase or decrease in the GDP level in year 1, with the same level thereafter. GDP receipts rise immediately; asset values receive effect_asset_pass of the level gain.
- **Evidence:** No UK estimate isolates a permanent output-level gain from replacing this particular six-tax bundle. The tax-efficiency evidence in OA-20261208-06 finds distortions in individual taxes, but marginal excess burden is a welfare cost per additional pound of revenue, not an equivalent GDP uplift. OBR tax-costing estimates are specific policy counterfactuals, not an estimate of the whole WDT package.
- **Evidence-led value:** **0%** as the neutral reference because no aggregate WDT-specific level gain is identified. This is a conservative modelling convention, not a measured zero effect.
- **Signed scenario range:** **−10% to +10%**, the existing sweep; scenario range only. No statistical interval is available.
- **Overlap:** E1 is the generic level-effect container. Any selected E3, E4, or capital-allocation A gain that produces the same output-level change must be excluded from E1 or explicitly split. Do not add a generic E1 uplift on top of named mechanisms.
- **What would change it:** a credible UK causal or calibrated estimate for the net output-level effect of the exact replaced-tax bundle after WDT and the corporate levy are included.
- **Entry / outputs:** GDP level and, through the assumed pass-through, market asset values. It can move replacement receipts, levy receipts, payer wealth and therefore the six/nine replacement times, fund failure and political outcomes.

### E2 — ongoing GDP growth (effect_growth_pts)

- **Model / units:** additional real GDP growth in percentage points per year, compounded; the same pass-through assumption adds to asset returns.
- **Evidence:** None of the reviewed UK evidence identifies a permanent growth-rate premium from replacing the six taxes. Specific tax reforms can affect investment, labour supply or output levels, but those are not evidence of a perpetual annual growth increment. OA-20261208-06 expressly rejects a general 1–10% GDP gain and does not establish an annual growth boost.
- **Evidence-led value:** **0 percentage points/year**.
- **Signed scenario range:** **−1 to +1 percentage point/year**, existing sweep. This is a large long-run stress, not an evidence range.
- **Overlap:** E2 compounds over time and is not interchangeable with a one-off E1 level shift. Do not translate a temporary level effect into a permanent growth effect. E3/E4/A are ramped level changes, not ongoing growth.
- **What would change it:** long-run evidence that the net tax-wedge change permanently changes UK productivity growth, rather than only the level or timing of output.
- **Entry / outputs:** GDP growth and market returns; it changes both the growth of replaced-tax obligations and the wealth-tax base, and can materially move replacement completion and fund/political failure.

### E3 — productivity level (effect_productivity_pct)

- **Model / units:** percentage change in output per hour, ramped linearly over 20 years. Asset-value pass-through is effect_asset_pass × effect_capital_share.
- **Evidence:** The UK capital-share proxy is **0.40**, with an evidence-informed measurement range **0.34–0.45** (OA-20261208-02; ONS mixed-income treatment, PWT and ONS series). This supports the capital-share transmission constant, not the size of a WDT productivity effect. The UK's aggregate labour share rose rather than fell over the ONS series cited in that note. OA-20261208-06 finds specific potential-output effects from individual reforms: OBR estimated employer NIC changes lowered potential output by **0.1%** at the forecast horizon, and the corporation-tax rise from 19% to 25% lowered potential output by **0.2% over the forecast and 0.3% longer term**. Those are reported policy-costing estimates, not the reverse effect of abolishing the tax, and cannot be summed or applied to the full bundle.
- **Evidence-led value:** **0% productivity level gain**. Retain the 0.40 capital-share constant, with 0.34–0.45 as its measurement range.
- **Signed scenario range:** **−10% to +10%** productivity level, existing sweep; not an evidence interval.
- **Overlap:** Productivity is a component of E1's generic output-level effect. Its asset pass-through is already limited to the capital share. Capital-allocation A also raises output per input and overlaps with E3 unless E3 is restricted to non-allocation productivity. E2 is distinct only if it represents a lasting growth-rate change.
- **What would change it:** a UK estimate of productivity/output response to the exact net marginal-wedge changes, separating labour supply, investment, reallocation and transition costs.
- **Entry / outputs:** GDP level ramp and a partial market-asset pass-through. It moves replacement receipts, levy receipts, wealth-tax receipts and downstream completion/failure metrics.

### E4 — tax-system efficiency level (effect_efficiency_pct)

- **Model / units:** percentage output-level gain phased in over 20 years, with the full asset pass-through.
- **Evidence:** OA-20261208-06 finds real administrative and compliance costs, but HMRC's combined collection and business-compliance estimates amount to about **0.6% of GDP** before WDT's own valuation and administration costs; that is a gross resource-cost ceiling, not a recoverable GDP gain. OBR's specific potential-output costings for employer NIC and corporation tax (0.1% and 0.2–0.3%) show that individual reforms can matter, but do not identify a net gain for the six-tax replacement. The IFS describes CGT lock-in as a barrier to reallocation, but that mechanism belongs in the capital-allocation channel as well.
- **Evidence-led value:** **0%**. The directly observed administration-cost pool is not an evidence-backed positive central; WDT's own costs and the non-recoverable portion are unknown.
- **Signed scenario range:** **−10% to +10%**, existing sweep. The broad range is a stress grid; even the positive 1–10% story is unsupported by the reviewed evidence.
- **Overlap:** E4's wording already includes reduced friction in tax decisions and the end of NI on both sides. CGT lock-in and transaction friction therefore overlap with capital-allocation A; productivity improvements overlap with E3. E4 should contain only residual efficiency not counted in A or E3.
- **What would change it:** a full administrative-cost comparison for the six retired taxes versus WDT/levy valuation, compliance, dispute and enforcement costs, plus a credible causal output estimate.
- **Entry / outputs:** GDP level ramp and asset pass-through; same fiscal outputs as E1/E3.

### B1 — taxable-base growth (effect_base_pts)

- **Model / units:** additional annual real growth in payer household asset returns, percentage points/year; GDP and fund returns do not move.
- **Evidence:** OA-20261208-01 found no public UK estimate of saving/reinvestment rates by wealth decile or a payer-specific wealth-growth premium. The aggregate wealth/GDP anchors 0%, 1.1% and 2.1% are scenarios, not payer-specific evidence. Passive property revaluation is not the same as deliberate reinvestment.
- **Evidence-led value:** **0 percentage points/year**.
- **Signed scenario range:** **−2 to +2 percentage points/year**, existing sweep; intentionally wide stress, not a confidence interval.
- **Overlap:** B1 is a household wealth-base return premium. M1 is a temporary inflow into the same taxable base; capital deepening K also overlaps if it is represented as additional payer asset accumulation. Do not count the same new capital as B1, M1 and K. The aggregate wealth/GDP situation (a)/(b) already sets the background path and must not be reinterpreted as a B1 estimate.
- **What would change it:** matched longitudinal UK household wealth data showing returns, saving, withdrawals and reinvestment by wealth decile, with a top-tail correction.
- **Entry / outputs:** household return only; changes taxable payer wealth and wealth-tax receipts, not GDP or fund returns. Can move replacement time, fund coverage and failure.

### M1 — inbound wealth / migration (effect_inflow_pct)

- **Model / units:** temporary percentage inflow or outflow of payer wealth each year for 10 years; the negative side represents flight/avoidance. No GDP or wage response is modelled.
- **Evidence:** HMRC's evaluation of the 2017 deemed-domicile reform found modest additional departure responses in a narrow, unusually mobile non-dom group: 4–5% more likely to leave for one subgroup and 10–12% for long-stayers in the reform year. These are changes in likelihood, not annual wealth-base losses. The IZA study estimates a central 0.26 percentage-point rise in emigration probability for each 1% reduction in the net-of-average-tax rate, with an upper bound of 0.4 percentage points; again, this is a specific group and reform. Neither study identifies annual net inflow as a percentage of all WDT payer wealth. OA-20261208-07 also warns that the existing I-D5a total-base-loss estimate already includes migration among behavioural responses.
- **Evidence-led value:** **0% per year**.
- **Signed scenario range:** **−2% to +2% per year for 10 years**, existing sweep, stress only.
- **Overlap:** Avoidance/migration already included in I-D5a must not be counted again. Keep M1 separate from B1 (growth of existing wealth) and from any inbound-investment effect included in capital deepening K.
- **What would change it:** UK wealth-weighted migration and investment-flow data, with a credible tax-policy counterfactual and an estimate of the value of assets leaving/arriving rather than only headcounts.
- **Entry / outputs:** household asset base for the first 10 years only; no GDP, wages or fund return. Can move payer wealth and tax receipts.

### T1 — shock absorption (effect_shock_absorb)

- **Model / units:** share of a household's negative real return dampened by the refund commitment; −1 to +1, where negative values amplify losses.
- **Evidence:** OA-20261208-08 reports a UK housing-wealth MPC around **4p per £1** for mortgagors in recent Bank of England work, with a broader long-run UK wealth-effect estimate of **4–6p per £1**. A broader evidence description is **2–6p** across asset and population differences. This supports a consumption response to wealth changes. It does not estimate what fraction of a negative asset return a public fund will credibly reimburse. The current effects module does not turn avoided consumption loss into consumption, GDP, wages or tax receipts.
- **Evidence-led value:** **0 for the T1 lever as a macro effect size**. The refund share is a design choice, not an empirically estimated behavioural parameter. The evidence-backed external mechanism is MPC about 0.04 (broadly 0.02–0.06), which must not be mislabelled as T1.
- **Signed scenario range:** **−1 to +1**, existing sweep. The negative side is a moral-hazard stress; neither sign is an estimated response.
- **Overlap:** T1 changes household losses only; it is not the same as the fund's own investment shock. If a future consumption-stabilisation channel is added, do not count the same avoided wealth-consumption fall again as E1/E3/E4 or a separate fiscal multiplier. The MPC mechanism is currently outside the model.
- **What would change it:** evidence on actual refund take-up/credibility and the fraction of negative household wealth returns restored, plus a separately modelled consumption response by asset type and household.
- **Entry / outputs:** household negative returns only, not fund returns. It changes refunds and payer wealth after adverse returns, so can affect fund failure and political outcomes; it currently does not move GDP through consumption.

### S1 — spending share (effect_spend_share)

- **Model / units:** fixed proportional reduction/increase in the replaced-revenue bill, applied from the first step; negative values raise the bill.
- **Evidence:** OA-20261208-05 finds some UK quasi-experimental evidence that income losses can increase disability-benefit claiming among affected groups, but it does not establish an aggregate spending reduction from WDT tax cuts. Its strongest estimates are group-specific and do not establish symmetric effects from income gains. The evidence note recommends S1 central 0; the existing 0–0.5 positive range is a hypothesis sweep.
- **Evidence-led value:** **0**.
- **Signed scenario range:** **−0.5 to +0.5**, existing sweep; a design/hypothesis range, not a data-derived interval.
- **Overlap:** S1 is a level reduction in replaced revenue. Spending elasticity e is a growth-path adjustment to that same base. Applying both as separate benefits can double-count lower spending: S1 scales the level, e changes its growth. S1 should also not absorb the interest channel, which is S1d.
- **What would change it:** a UK causal estimate of how the WDT's household net-income changes affect aggregate health, welfare and pension expenditure, separated from eligibility, ageing, uprating and take-up effects.
- **Entry / outputs:** scales the replaced-revenue bill and associated fund obligation from the first step; can affect the fund waterfall and completion/failure.

### e — spending-growth elasticity (effect_spend_elast)

- **Model / units:** exponent on GDP growth in the replaced-tax base; e=1 means the replaced base follows GDP one-for-one. It is not a direct percentage reduction in public spending.
- **Evidence:** OA-20261208-03 reports that OBR policy-neutral assumptions hold most spending areas broadly constant as a share of GDP; health has a category-specific income elasticity of 0.8, with demographic and cost pressures separately modelled. OBR July 2026 projects total primary spending rising by roughly 8.8 percentage points of GDP over 45 years in its baseline, with alternatives spanning approximately 0.9–2.7 pp GDP per decade. Those ageing and cost pressures are not a uniform spending elasticity and should not be folded into e.
- **Evidence-led value:** **1.0** as a neutral comparator, not an estimated whole-budget elasticity. Category-specific evidence can be below one; the model does not split e by category.
- **Signed scenario range:** **0.5–1.5** around the neutral value 1.0. Values below one represent a replaced base growing more slowly than GDP; values above one represent faster growth. This is an assumption sweep, not a confidence interval.
- **Overlap:** e changes the growth path of the replaced-revenue bill; S1 changes its level. Their combination compounds and must be described as a two-part assumption, not two independent observed savings. S1d is a separate debt-service flow.
- **What would change it:** a category-by-category fiscal projection for the precise replaced-tax expenditure obligations, rather than total government spending alone.
- **Entry / outputs:** replacement base and fund obligation through time; can materially move the nine-tax tail, while 321c found the six constrained by the pace floor were less responsive.

### S1d — borrowing-cost / debt-service line (effect_debt_pct)

- **Model / units:** additional inflow to the fund, as a percentage of GDP per year, ramped over 20 years. A negative value is an additional borrowing cost/outflow. It is not a yield elasticity.
- **Evidence:** OA-20261208-04 found that a sovereign fund's existence alone does not establish lower borrowing costs. The note's empirical/modelled sensitivity is approximately **1.9 basis points (up to 3.7 bp) lower yields for a 1 percentage-point-of-GDP improvement in government net worth**, but that is a conditional sovereign-net-worth relationship, not a direct estimate of the WDT fund's effect. OA-20261208-03 reports current UK debt interest of 3.5% GDP in 2025–26 and 4.2% by 2031–32 (OBR October 2026); this is the scale of the burden, not a saving attributable to WDT.
- **Evidence-led value:** **0% GDP/year** additional fund inflow. No WDT-specific debt-service saving is identified.
- **Signed scenario range:** **−1% to +1% GDP/year**, existing sweep; stress only.
- **Overlap:** Do not count the same debt retirement twice as both a direct interest saving and a fall in borrowing costs through improved net worth. The fund's own investment return is separate. Any future borrowing-cost channel should be calculated from the debt path and the yield response, not added as an arbitrary receipt on top of an already counted debt-interest saving.
- **What would change it:** an explicit debt-stock and financing model showing how much debt is retired, how much is replaced by fund assets, the maturity/interest-rate exposure, and the resulting yield and interest-cost response.
- **Entry / outputs:** fund inflow/outflow line only; changes waterfall resources and fund failure, not household wealth or GDP.

### Capital allocation A — allocative level (future stage-two lever)

- **Model / units:** proposed percentage output-level gain as capital/business assets move to more productive uses; planned 20-year ramp. Not yet built.
- **Evidence:** IFS Green Budget 2024 explains the CGT lock-in mechanism: tax on realised gains can deter sale and reallocation to a potentially more productive use. The capital-allocation note maps CGT and stamp-duty transaction frictions to A, while stressing that the net effect depends on wedges reintroduced by annual WDT valuation/liquidity and the corporate levy. The evidence is strongest for the mechanism, not for a UK aggregate output gain from this six-tax bundle. Stamp-duty transaction responses can include timing rather than permanent productivity.
- **Evidence-led value:** **0%** until the net post-reform wedge is estimated. A positive gross CGT-lock-in mechanism does not prove a positive net WDT effect.
- **Signed scenario range:** **−10% to +10%** first-pass author-approved sweep in the capital-allocation note; no evidence range. Negative values are necessary because annual accrual/liquidity and valuation uncertainty could worsen allocation.
- **Overlap:** A is a special, named subset of E1 and overlaps with E4's reduced tax-decision friction and E3's productivity level. If A is non-zero, E3/E4 must be restricted to disjoint residual channels or left at zero for the same mechanism. It also must not duplicate K's capital-stock deepening.
- **What would change it:** UK evidence on net effective marginal wedges after all six taxes are removed and WDT/levy introduced, plus firm-level capital reallocation and productivity outcomes.
- **Entry / outputs:** future GDP level ramp and partial asset pass-through; would move the same replacement and fund outcomes as E1/E3/E4.

### Capital deepening K — capital-stock level (future stage-two lever)

- **Model / units:** proposed percentage output-level gain through a higher productive capital stock, ramped over 20 years with diminishing returns; not yet built.
- **Evidence:** OA-20261209-02 / model-specs/capital-allocation-note.md distinguishes K from A, but the reviewed evidence does not estimate the aggregate UK capital-stock response to the net WDT/levy wedge change. The 3% TFP result in the heterogeneity literature noted in that design note is not a UK estimate and should not be carried over as a central.
- **Evidence-led value:** **0%**.
- **Signed scenario range:** **−10% to +10%** first-pass author-approved sweep, judgement only.
- **Overlap:** K overlaps with B1 if both add the same payer wealth accumulation, with M1 if the same inbound investment is counted, and with E3 if the same capital deepening is described as productivity. Define K as output from a larger productive capital stock, not an extra return on all existing payer wealth. Avoid counting A's better allocation as K's larger stock.
- **What would change it:** a UK estimate of the investment elasticity and capital-stock response to the net effective marginal tax wedge after the corporate levy and WDT.
- **Entry / outputs:** future capital-stock/output path; depending on implementation, asset pass-through and wealth-tax base need a separately specified mapping. Do not assume one before the lever is built.

## 3. The overlap rules for 342c

The selection sheet should treat these as constraints, not just explanatory footnotes:

1. **E1 is the residual generic level effect.** If E3, E4, A or K are selected, E1 must exclude their contribution.
2. **E3 and A:** A's better allocation is productivity. Do not select both on the same output gain. If the author wants both, define disjoint mechanisms and record the split.
3. **E4 and A:** the capital-allocation note explicitly places CGT lock-in and transaction friction inside E4's current wording. E4 must exclude the A mechanism if A is selected.
4. **E3 and K:** do not count capital deepening as both a productivity-level gain and a capital-stock gain.
5. **B1, M1 and K:** B1 is growth of existing payer assets, M1 is temporary inbound/outbound wealth, K is productive capital accumulation. Only count distinct stocks/flows; do not treat one new investment as all three.
6. **S1 and e:** S1 is a level adjustment; e changes the growth path of the same replaced-revenue base. Report their combined effect, not two independent pieces of evidence.
7. **S1d:** calculate from debt retirement and the debt-interest response; do not add the same interest saving again through a net-worth/yield channel.
8. **T1 and consumption MPC:** T1's current model operation is household-return damping. The MPC evidence is a separate consumption mechanism not represented in the effects module. Do not claim that T1's current result already includes consumption stabilisation.
9. **E2:** a permanent growth premium must not be used to re-express a one-off level effect.

## 4. Evidence-led reference and signed scenarios

The table uses **zero** where the evidence does not identify a non-zero effect size. The scenario ranges are the existing model grids or author-approved first ranges, not confidence intervals. For e, 1.0 is the neutral comparator.

| Effect | Evidence-led value | Signed scenario range | Confidence in non-zero size | Overlap flag |
|---|---:|---:|---|---|
| E1 output level | 0% | −10% to +10% | Low | E3/E4/A/K |
| E2 annual growth | 0 pp/year | −1 to +1 pp/year | Low | Distinguish level effects |
| E3 productivity level | 0%; capital share 0.40 (0.34–0.45) | −10% to +10% | Low on effect; medium on share | A/K/E1 |
| E4 efficiency level | 0% | −10% to +10% | Low | A/E3 |
| B1 payer asset growth | 0 pp/year | −2 to +2 pp/year | Low | M1/K |
| M1 inbound wealth | 0%/year | −2% to +2%/year for 10 years | Low | I-D5a/B1/K |
| T1 shock absorption | 0 as effect-size reference; MPC evidence 0.02–0.06 | −1 to +1 | Medium for MPC mechanism; low for T1 size | consumption channel |
| S1 spending share | 0 | −0.5 to +0.5 | Low | e |
| e spending elasticity | 1.0 neutral | 0.5 to 1.5 | Medium for neutral comparator; low for exact whole-budget response | S1 |
| S1d debt-service flow | 0% GDP/year | −1% to +1% GDP/year | Low | debt stock / yield response |
| A allocative level (future) | 0% | −10% to +10% | Low | E1/E3/E4/K |
| K capital deepening (future) | 0% | −10% to +10% | Low | B1/M1/E3/A |

**Interpretation of confidence:** “medium” for e means the neutral policy comparator is supported by OBR assumptions for most spending categories, not that 1.0 is a measured elasticity for the whole replaced-tax base. “Medium” for the MPC means a wealth-consumption mechanism is supported, not that it is already implemented in the model.

## 5. Evidence-led and illustrative combined packages

### Package 0 — evidence-led reference

- E1 = 0%; E2 = 0 pp/year; E3 = 0%; E4 = 0%.
- B1 = 0 pp/year; M1 = 0%/year; T1 = 0.
- S1 = 0; e = 1.0; S1d = 0% GDP/year.
- A = 0%; K = 0% (when built).

This is the evidence-led reference, not a prediction that every real-world effect is exactly zero.

### Package 1 — bounded upside scenario (illustrative, not evidence-led)

- E1 = +0.5%; E2 = 0; E3 = +0.5%; E4 = +0.2%.
- B1 = +0.25 pp/year; M1 = +0.25%/year for 10 years; T1 = +0.25.
- S1 = +0.05; e = 0.95; S1d = +0.05% GDP/year.
- A = 0; K = 0 until built.

This package is intentionally modest relative to the available grids, but it is **not** evidence-calibrated. E1/E3/E4 must be made disjoint before running; the listed positive values cannot simply be added as written. The author should choose one level channel or document the non-overlapping components. S1 and e are both assumed spending reductions and must be presented jointly. M1 must not duplicate I-D5a.

### Package 2 — adverse / friction scenario (illustrative, not evidence-led)

- E1 = −0.5%; E2 = −0.1 pp/year; E3 = −0.5%; E4 = −0.2%.
- B1 = −0.25 pp/year; M1 = −0.25%/year for 10 years; T1 = −0.25.
- S1 = −0.05; e = 1.05; S1d = −0.05% GDP/year.
- A = 0; K = 0 until built.

This represents the possibility that annual valuation/liquidity frictions, avoidance, weak reinvestment, adverse spending pressure and borrowing costs outweigh the intended benefits. Again, overlapping level channels must be separated before use.

**Important:** Packages 1 and 2 are examples of how to populate a signed scenario sheet, not recommended selections. The evidence does not justify choosing them as central values or probabilities. The current model may not have capital allocation A/K built; they remain future-stage placeholders and should not be passed to 342c as live levers until implemented.

## 6. What this evidence argument supports

- The evidence-led combined reference should remain mostly zero.
- The 0.40 capital-share parameter can be retained as a sourced transmission coefficient.
- e = 1.0 is the neutral comparator; its range is a scenario sweep.
- The UK tax literature supports mechanisms (CGT lock-in, transaction responses, some tax-induced labour/output effects), but not a single aggregate GDP gain from replacing the six taxes.
- The migration and reinvestment evidence does not support a positive M1 or B1 central.
- The wealth MPC supports an external consumption-stabilisation mechanism, not a current-model T1 macro effect.
- The debt/net-worth literature does not justify a direct positive S1d receipt.
- A and K are separate future mechanisms, both currently without a UK bundle estimate and both requiring explicit overlap control.

## What I could not check

1. I did not download or independently re-estimate the underlying microdata, tax-costing models, or academic replication files. The figures from OA-20261208-01 to -12 are cited as previously researched evidence, not recalculated here.
2. I did not estimate a single net output effect for the six-tax bundle after WDT and the tranche corporate levy. No source identified that exact counterfactual.
3. I did not quantify WDT's own valuation, compliance, enforcement, dispute and administration costs against the retired taxes' costs.
4. I did not inspect the full underlying OBR model files or calculate the net-worth/yield relationship. The 1.9–3.7bp figure is carried from OA-20261208-04 and should be checked against its cited source before use as a parameter.
5. I did not build or run the capital-allocation A/K levers. The capital-allocation note explicitly says these are future stage-two levers, not yet code or values.
6. I did not inspect the 288c results or select a combined point. 342c remains on hold until 288c is merged and read, according to its brief.
7. The inbox branch is heavily diverged from current main. At the time of writing, comparison reports **775 commits ahead and 90 behind**, with merge base 1e260a231079160b4e5e252197b68c430e032a00. I read main at 8bcb40f; I have not reconciled branches or attempted a merge.

## Suggested next step

The guru should use Package 0 as the evidence-led reference, convert the overlap rules into explicit selection-sheet checks for 342c, and ask the author to choose any non-zero coordinates only after reading 288c. Keep A/K as future-stage placeholders until their levers are built. Before a combined run, the selected sheet should show which level mechanisms are disjoint, whether M1 is outside I-D5a, whether S1 and e are being treated as one spending assumption, and whether S1d is derived from a debt path rather than a free-standing windfall.

## Proposed references

- Office for Budget Responsibility (2026), Fiscal risks and sustainability report, July 2026. https://obr.uk/frs/fiscal-risks-and-sustainability-july-2026/
- Office for Budget Responsibility (2024), Economic and fiscal outlook, October 2024. https://obr.uk/efo/economic-and-fiscal-outlook-october-2024/
- Institute for Fiscal Studies (2024), IFS Green Budget 2024, chapter on capital gains tax. https://ifs.org.uk/sites/default/files/2024-10/IFS%20Green%20Budget%202024.pdf
- Institute for Fiscal Studies, Capital gains tax reform. https://ifs.org.uk/publications/capital-gains-tax-reform
- HM Revenue & Customs (2024), Evaluation of the change to UK deemed domicile policy 2017. https://www.gov.uk/government/publications/evaluation-of-the-2017-change-to-uk-deemed-domicile-policy-2017
- Advani, A., Burgherr, D. and Summers, A. (2023), Taxation and Migration by the Super-Rich, IZA Discussion Paper 16432. https://www.iza.org/en/publications/dp/16432/taxation-and-migration-by-the-super-rich
- Bank of England (2026), A UK-HANK model, Macro Technical Paper No. 7. https://www.bankofengland.co.uk/macro-technical-paper/2026/a-uk-hank-model
- Office for Budget Responsibility (2026), Economic and fiscal outlook, October 2026. https://obr.uk/economic-and-fiscal-outlooks/
