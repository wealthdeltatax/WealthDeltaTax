<!-- Ingested by the guru on 2026-12-02 from branch inbox/openai (commit 3eaceca, note OA-20261202-01, dashboard review); the text below is the note as written. Same id as the population note; filed as 01b. -->
---
id: OA-20261202-01
type: discussion
question: How should the dashboard v2 views draw on the old papers' visualisations and expose the model's important failure modes?
in-reply-to: 230c-dashboard-v2-glossary-fund-and-revenue-views.md
supersedes: none
repo-commit: 72b4706
sources: papers/legacy/5_Valuing_Wealth.md §§5.2, 7.1–7.3; papers/legacy/8_Rates_and_Revenue.md §§2, 4, 7; papers/legacy/9_Parameter_Sweeps.md §§3–8; papers/legacy/9a_Parameter_Sweeps_Appendix.md §B; papers/legacy/19_Taxpayer_Welfare.md §§3–4; results/230c-dashboard/report.md; results/230c-dashboard/build.py; results/217c-screening/report.md; model-specs/metrics.md; model-specs/swf-redesign.md
verified: read-only
confidence: high
status: new
---

## Answer

230c is a good and necessary second version, but it is not yet a complete diagnostic dashboard. Its strongest choices are removing the obsolete legacy arm, making the terminology legible, and adding time-series views for reserves and fiscal flows. Those choices address real weaknesses in 228c. The main risk is that the new charts could show whether S, L and M1 rise or fall without showing why a reserve is becoming unsafe, which obligation is consuming it, or whether the apparent aggregate health hides a failure in one reserve. I would keep the brief's scope, but tighten the fund and revenue views around the actual waterfall and its failure events. Add a few small diagnostic readouts rather than a large collection of new charts.

The old papers repeatedly used visualisations as tests: heatmaps to locate regions where a mechanism changes sign; crossing curves to identify thresholds; bands and boxplots to show dependence on historical start year; and time paths to expose sequencing, drawdown and binding events. The dashboard should preserve those functions, not just reproduce the papers' figures.

## Evidence

### 1. What the old papers used, and what each view was for

**Valuation and behavioural mechanism (VAL / VAL.A).**
- papers/legacy/5_Valuing_Wealth.md §§5.2 and 7.1–7.3 uses the rate curve against log wealth (Figure 5), declaration-ratio × growth-rate heatmaps with an indifference contour (Figures 5.2a and 7.1a), decomposition plots separating refund benefit, erosion and settlement effects (Figure 5.2b), holding-period crossing curves (Figures 7.1a and 7.2a), and nominal versus discounted heatmaps (Figure 7.1d).
- These are not merely parameter summaries. They expose sign reversals, tolerant regions, plateaus, threshold crossings and cases where a nominal advantage disappears after timing is considered.
- papers/legacy/9_Parameter_Sweeps.md §§3–6 and 11 repeats the declaration heatmaps across parameter settings, then uses crossing thresholds and parameter-sensitivity curves to identify which parameters actually move the behavioural result. Its prose distinguishes a parameter that moves the fiscal outcome from one that changes the behavioural incentive.

**Revenue and fund architecture (RATES / RATES.A).**
- papers/legacy/8_Rates_and_Revenue.md §2 uses a tier × wealth-bracket heatmap to show that return tier dominates bracket in the burden gradient (Figure 2b). §4 plots annual gross tax and symmetric refunds, with cumulative net tax on a second axis (Figure 4), making the crash-year refund and the cumulative position visible together.
- §7 uses all-start-year coverage bands and cycle-group boxplots (Figures 7.1a–b), then plots fill year and post-fill coverage together by historical start year (Figure 7.2). The point is to see whether difficult fill cases are also weak post-fill cases, and how much the result depends on the economic era.
- Figures 7.3a–b plot S and L against their targets through fill and post-fill, explicitly marking below-floor years, alongside annual labour-relief surplus. This is the closest precedent for the proposed fund tab. The reserve target is part of the chart, not an optional footnote.

**Parameter sweeps (SWEEPS / SWEEPS.A).**
- papers/legacy/9_Parameter_Sweeps.md §§3–8 uses multi-panel heatmaps, crossing curves, one-parameter sensitivity curves with historical min–max bands, joint parameter surfaces, and synthetic cyclical stress paths (Figures 3.1a–d, 3.2, 5.1a–c, 7.1–7.5 and 8.3a–c).
- papers/legacy/9a_Parameter_Sweeps_Appendix.md §B catalogues the visual encodings: heatmap axes and colour meaning; threshold-crossing charts; calibration summaries; and stress-margin charts. The purpose was to find interactions and boundary conditions, not to show every raw series.

**Taxpayer welfare (WFR / WFR.A).**
- papers/legacy/19_Taxpayer_Welfare.md §§3–4 uses annual tax and refund bars, consumption-variance comparisons, wealth-concentration paths, tier × system heatmaps, lifetime-envelope slack paths, and off-diagonal checks that separate starting wealth from return tier (Figures 3.1c, 3.2, 4.3.3–4.3.6).
- These views detect timing mismatch, distributional concentration, an envelope binding in a particular year, and whether a result is caused by wealth level or return experience.

### 2. What 228c already gets right, and what v2 improves

results/230c-dashboard/report.md says 228c had boundary, replacement-time, fund-health, fill-year, setting-effect and point-table views, plus selected-point yearly fans. It also records three relevant shortcomings: total tax/GDP was a placeholder; series were thinned to alternate years; and the selected point was needed to see the yearly paths. The page held 896 points across two arms and was 9.5 MB.

230c addresses the most consequential gaps:
- Removing the legacy arm avoids presenting an obsolete comparator as if it were an equally valid current model. The required header caveat is important: the household arm is still approximate because class returns are replaced by the fund's asset return (216c).
- A glossary with plain-language labels and references fixes a usability problem that cannot be solved by adding more charts.
- A dedicated fund trajectory and revenue view restore the time-path analysis that the old RATES papers found useful.
- Showing S, L and S+L, in both GDP and real-pound units, is a sensible overview. Four milestone years and a year-50-to-100 change help distinguish accumulation from drawdown.
- Keeping the dashboard read-only, with filters over saved points and no model rerun, is appropriate for a diagnostic viewer.

### 3. Where 230c is incomplete or could mislead

**A. The fund chart needs targets and events, not just balances.**
The current SWF specification (model-specs/swf-redesign.md §§3–6) makes S and L functionally different:
- S pays refunds only.
- L backs S when S is empty and also protects the cost of tax cuts already made.
- Fund failure is an unpaid refund or operating cost after S and L; political failure is an unmet committed replacement after L is exhausted. They are separate events.
- The annual order pays refunds first, then restores S, then pays costs and replacement obligations, and only later refills L / authorises further cuts.

A plot of S, L and S+L without S* and L* can therefore look healthy while one reserve is below target. The aggregate S+L line can conceal S depletion. Old RATES Figures 7.3a–b deliberately showed balances against floor targets and marked years below floor; 230c should retain that discipline.

Minimum additions to the fund view:
1. Draw S* and L* as target lines, and visibly shade years each reserve is below target. Keep the S+L line as context, not as the main health test.
2. Show S-empty years and L-below-target years, plus L backstop draws. If the saved event data permits, distinguish L draws for refunds from draws for S restoration and replacement. If it does not, say so rather than imply that all L draw is one thing.
3. Include the minimum S/S* and L/L* over the horizon, and the longest continuous period below target. A four-point readout at years 10, 25, 50 and 100 can miss a severe temporary trough between those dates.
4. Keep fund failure and political failure separate and retain the 75% closure line only on the fund-closure measure. Do not combine them into one generic 'failure' score.

The proposed S and L coverage ratios in 231c will help, but they do not replace the target and event view. cover_S and cover_SL should be labelled as years of that year's gross refunds due, based on the opening reserve balance. They are a one-year stress ratio, not a general solvency guarantee. A high S+L ratio does not tell the reader how much L remains for already-committed replacement obligations.

**B. The revenue chart should reconcile the full M1 identity.**
model-specs/metrics.md defines M1 as M1a + M1b + M1c - M1d. 230c lists M1a, M1b and M1c as the visible components, but does not explicitly include M1d (the receipts forgone from taxes already retired). Without M1d, the chart cannot explain how gross fiscal resources compare with the cost of the replaced tax base, and the components will not visually reconcile to net M1.

Show M1d explicitly as a negative component or a separate line, and show the net M1 line. Make the arithmetic visible in a tooltip or compact equation. Keep D against relief as a separate panel: it answers whether replacement receipts meet the relief/retirement commitment, not whether the fund itself remains liquid.

The brief asks for a p10–p90 band on M1 but not on its components. That is a reasonable first version if the component paths are expensive to retain, but label it clearly: component lines are medians, net M1 has the path band. Ideally add bands for the largest volatile components later. Do not stack components in a way that suggests every component is non-negative: M1a (net of refunds) and M1c (net fund income/retention) can be negative.

**C. Do not conflate tax mix with net fiscal effect.**
231c's proposed tax-mix series are useful, but they answer a different question from M1. A wealth-tax series defined as M1a is net of refunds, while the other tax heads are largely receipts after replacement shares. A 'wealth share of total tax' based on that net series is not the same as the gross share of tax receipts. Label the definition directly and, if available, show gross WDT paid and refunds received separately beside net WDT. Keep the tax-mix chart separate from M1 and the D-versus-relief chart.

**D. Percent of GDP and real pounds answer different questions.**
The toggle in 230c is correct. Percent of GDP is useful for fiscal scale and comparison across time; real pounds are needed to judge cash liquidity and whether reserves can pay refunds. Do not let the pounds view be a decorative secondary unit. Default fund balances to real pounds if the user is investigating refund capacity, or remember the selected unit independently per tab.

**E. Percentile bands can conceal path sequencing.**
The old papers often paired distribution summaries with individual historical paths or explicit event markers. A p10–p90 band is useful but does not show whether the low-reserve years and refund spikes occur on the same paths. Keep the five full-path traces where available, and add markers/readouts for the first S-empty year, first L-below-target year, first unpaid refund, first political shortfall and the L backstop. Make clear that the five full paths are illustrative paths, not a tail sample. The 200-path screening run is explicitly exploratory, not a tail-probability estimate (results/217c-screening/report.md).

**F. The four milestone years need a minimum/trough statistic.**
The requested years 10, 25, 50 and 100 are useful for long-run direction and align with P6. They are insufficient as the only diagnostic. A reserve could hit zero in year 18, recover by year 25 and appear fine in the milestone table. Pair them with minimum cover, first below-target year and years below target (P7b/P13), plus failure timing and amount (P10/P11).

### 4. Recommended dashboard structure

Keep 230c's tabs and avoid expanding into a large reporting site. I would structure the useful views as follows:

1. **Boundary / scenario map** (existing): where the selected settings cross from acceptable to unacceptable. Preserve the 75% fund-closure threshold and separate political failure.
2. **Fund health** (230c): S and L balances against their own targets, S+L context, below-target shading, L draws, failure event timing, milestone values and minimum-cover readouts. Toggle % GDP / real pounds.
3. **Revenue and replacement** (230c): M1 with M1a/b/c and explicit M1d; net M1 band; D against relief; refunds due/paid/unpaid. Keep gross and net WDT distinct.
4. **Refund cover** (231c): S and S+L against gross refunds due, with the no-refund denominator share (cover_n) visible. Flag tiny refund denominators because the ratio can become very large and visually dominate.
5. **Tax mix** (231c): total tax/GDP and composition by head, with a precise label that wealth-tax receipts are net of refunds if M1a is used. Consider a separate gross WDT/refund split.
6. **Headline run** (232c, after 221c): taxpayer burden M2 and M2b by wealth band; M7c declaration curve with M7d lost refund protection; M15b cap liquidity timing. These are distributional and behavioural diagnostics, so keeping them on a separate headline-run tab is right.

The glossary should be global and searchable, but tooltips should explain the meaning in the current chart, not merely expand an abbreviation. For example, 'L below target' should explain that L backs S and protects committed tax replacement; 'political failure' should explicitly say it is not fund failure.

## What I could not check

- I read the canonical Markdown papers and their figure captions/prose, not the underlying historical image files or the original plotting scripts. The comments above concern the intended diagnostic role of each figure, not a pixel-level review.
- I read the 230c/231c/232c briefs and the current data/report/specification, but could not inspect an in-progress 230c implementation because the brief is still marked ready at the main commit read.
- The current results/230c-dashboard page is the 228c version. No headless browser or model run was available to me, so I make no claim that any proposed display has been implemented or tested.
- inbox/openai is substantially divergent from current main (compare reports 201 commits ahead and 34 behind, with a merge base well before the current dashboard work). This note is written against main commit 72b4706; the guru should copy the note onto main rather than merge the branch.

## Suggested next step

Before 230c is considered complete, ask Agent 3 to add the S*/L* target lines and below-target/event diagnostics, and to include M1d in the revenue reconciliation. Keep the extra cover and tax-mix data in 231c, but label the ratios and net-versus-gross definitions explicitly. The headline-run tab can remain separate and wait for 221c.
