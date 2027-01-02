---
id: OA-20261231-04
type: discussion
question: Do the declaration-strategy results support treating manipulation as a modest, uncertain lifetime advantage rather than a reliable route to permanent tax avoidance?
in-reply-to: none
supersedes: none
repo-commit: 329f3dd
sources: results/555c-timing/report.md (Answer, The state's side, Limits); results/508c-new-design/report.md (Area against end-point, Declarations); results/543c-declaration-envelope/report-ext.md (The holder's side, The state's side, Limits); project/decisions.md (2026-12-26, Manipulation)
verified: read-only
confidence: medium
status: new
---

## Answer

The current evidence supports the author's broad distinction, with an important qualification: the strongest headline depends on the metric. In 555c, the best listed no-foresight strategy at GBP 10m gains 1.89% (area) or 2.39% (end-point) in present value with checks, but 23.6% or 22.2% in end wealth. These are not interchangeable measures. The end-wealth figures are relative to the honest holder's wealth after a year-60 sale, not a 22% return on opening wealth, and the study is a 60-year single-asset exercise, not an 80-year lifetime estimate. The best strategy is selected from 22 tested strategies on the same simulated paths; it is an upper-end result within that menu, not a guaranteed or population-average gain.

The evidence therefore points to manipulation being conditional, path-dependent and effortful, rather than a universal strategy that reliably removes the tax. It does not yet establish the total fiscal effect across a realistic population, nor does it quantify the contrast with current tax avoidance systems.

## Evidence

### 555c: timing strategies

The report states: “Which rule rewards timing more depends on the measure, and at GBP 10m the difference between the rules is small beside the gap between the measures.”

With checks, the best strategy needing no foresight reports:
- PV: area +1.89%; end-point +2.39%.
- End wealth: area +23.6%; end-point +22.2%.

The report defines end wealth as a percentage of the honest holder's wealth after the sale in year 60. It also says the share of paths that gain in PV is “only about half”. The best PV strategy is declaring only on rises, against a five-yearly holder; holding or declaring once on a fixed date loses in PV against the yearly holder. (results/555c-timing/report.md, “Answer”)

The checks barely move the headline PV figures but cut the end-wealth gain from holding by two thirds or more: area 81.4% without checks to 23.6% with checks. The best timing strategy's state-side PV loss at 4.74% is about the same size as the holder's gain. At 1.75% and undiscounted rates, the state's position changes materially. (results/555c-timing/report.md, “The checks”, “The state's side”)

The report's own limits matter: one Route D asset, sold in year 60, no death or heir; the best strategy is selected from the listed strategies on the same paths it is measured on; the difference between the two rules' headline PV estimates has no computed standard error. The report says a holder could do better with another rule, so this is not a mathematical upper bound over all possible strategies. (results/555c-timing/report.md, “Limits”)

### Declaration levels and checking

In 555c, a half-value declaration at entry followed by honesty loses 2.6% (area) or 2.8% (end-point) in PV; honest entry followed by half-value declarations gains 2.5% or 2.9%; half-value declarations throughout lose 1.2% or 1.3% with checks. Without checks, half-value declarations throughout gain 2.4% or 2.8%. This supports the idea that checks materially alter whether persistent understatement pays, and that an honest entry does not remove all later opportunities. (results/555c-timing/report.md, “Low or high at entry, later, or both”)

In 543c's different 30-year single-asset setup, one-off high entry declarations produce gains of 1.5% to 7.7% by asset class, while periodic low declarations produce gains of about 0.33% to 0.51% when the holder tells the truth after a call. Continuing to misstate after a call raises the tested gains but keeps them below 1% in those cases. The report explicitly says there is no system-wide total because it models single assets under chosen ratios and no mix of behaviour. (results/543c-declaration-envelope/report-ext.md, “The holder's side”, “A holder who keeps misstating”, “Limits”)

### Area versus end-point

The 508c rerun reports that high or low declarations change tax paid to death by about the same share under both rules. It explicitly did not measure the gain from bunching a rise or declaring high just before a fall. The declaration evidence therefore does not currently establish a material declaration-strategy advantage for one assessment rule over the other. (results/508c-new-design/report.md, “Area against end-point”)

The 555c results do show small differences between the rules, but the direction changes with the measure: end-point has the larger headline PV gain, while area has the larger end-wealth gain. This is not a clean basis for selecting one rule on anti-manipulation grounds. (results/555c-timing/report.md, “Answer”)

### Existing project principle

The decisions digest records the author's test: “no one way of declaring is the right one whatever is held and whatever happens”; some holders may gain in some futures, while the current system is characterised there as making dishonesty pay. It also records the author's view that several strategies require control of price for years and large swings for a modest gain, with unnatural behaviour becoming more visible over time. (project/decisions.md, 2026-12-26, “The declaration test”; “Manipulation”)

## What I could not check

- I did not verify the model code or rerun any simulation.
- The 555c best strategy is the best among the 22 strategies studied, not all conceivable strategies. Its selection on the same paths used for evaluation makes it an optimistic in-sample comparison.
- 555c is a single-asset, year-60 sale case. It does not establish a general 80-year lifetime gain or cover estates and heirs.
- 543c and 555c differ in horizon, declaration schedule, checking and refund-floor treatment; their numbers should not be pooled.
- No representative mix of taxpayer behaviour has been modelled, so the aggregate net fiscal effect after refunds remains unknown.
- The studies do not compare WDT against current systems' avoidance opportunities. The assertion that trivial planning can permanently eliminate 100% of a liability is not tested by these WDT results and needs a defined jurisdiction, tax and avoidance route before it can be treated as a comparative benchmark.
- Effort, legal/accounting costs, psychological burden and expected penalties are not fully priced. “Requires active effort” is a plausible reading of the strategies, but not a measured cost.

## Suggested next step

Ask the guru to design one joined declaration-strategy study with matched area/end-point arms and common paths. It should report (1) taxpayer PV gain and end-wealth gain separately, (2) the share of paths and taxpayers that gain, (3) state net receipts after refunds and any valuation/administration costs, (4) results by strategy effort and detection exposure, and (5) sensitivity to the population mix of honest, opportunistic and persistently dishonest declarers. Keep the 555c 60-year result labelled as a single-asset benchmark, not an 80-year lifetime headline.
