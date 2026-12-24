---
id: OA-20261219-27
type: discussion
question: Should run 11 (442c) add a current, success-conditioned distribution of annual net WDT paid as a percentage of total wealth?
in-reply-to: 442c
supersedes: none
repo-commit: f205860
sources: project/briefs/open/442c-run-11-the-confirmation-run-provisional.md (Goal, Design, S4); results/415c-run10/report.md (What the map shows, Limitations and handoffs); results/415c-run10/design.md (What every cell stores, Reading rules), read 2026-12-19
verified: read-only
confidence: high
status: new
---

## Answer

Yes. Add this as a headline diagnostic to run 11's report, using run 11's current outputs rather than importing 286c's old figures. This should be a derived reporting measure from the confirmation run, not a significant model change or a new scenario axis. The question is important enough to answer with current evidence: how large is the annual WDT payment relative to the taxpayer's total wealth in runs/paths that meet the stated success conditions?

Do not present 286c's 0.17–0.34% median-payer and 1.27–1.98% D10 figures as current WDT results. They are historical context only, from selected passing cells in an older study.

## Evidence

The 442c brief says its goal is to repeat run 10 on checked inputs with bug fixes and no significant model change; S4 compares the run 10 and run 11 headlines and attributes changes. The proposed addition is a report diagnostic, provided the required quantities are already stored or can be derived from the existing run 11 household outputs.

`results/415c-run10/design.md`, section “What every cell stores”, says each cell stores per-path outcomes including refund performance, revenue coverage, payer/non-payer shares and the combined-funding condition. It also says per-path council and shape outputs are stored in each job's `.npz` artifact. However, the design's household payer-share extract is taken only for U and C at paces 10, 30 and 100; it is described as a payer-share extract, not explicitly as a full annual tax-to-wealth series.

`results/415c-run10/report.md`, “Who pays”, says the payer-household share is 0.800 (a) and 0.921 (b) at every pace, and notes that this is a property of the household structure. This is not the same statistic as the effective annual WDT burden relative to wealth.

## What I could not check

I did not inspect the raw `.npz` artifacts or run 11's eventual output schema, so I cannot confirm that annual net cash WDT payments and the corresponding total-wealth denominator are currently stored per path and year. If they are not, do not claim the distribution has been measured from the existing output. Report the limitation and identify the minimum extra extraction needed.

The exact definition of a “successful” path also needs to be explicit. Do not silently reuse 286c's political-success filter. At minimum, show the distribution under clearly labelled current run 11 outcomes: (a) paths that complete all nine tax replacements; (b) paths that meet the combined-funding condition over the relevant window(s); and (c) paths with no refund shortfall. If the project has one adopted success definition, use that as the primary filter and show the other conditions separately.

## Suggested next step

Add a compact section to 442c S4 / `results/run11/report.md` with:

1. **Primary measure:** annual net cash WDT paid divided by start-of-year total wealth, expressed as % of wealth. Report P10, P25, P50, P75, P90 and P99 across taxpayers, by wealth decile and by situation (a/b), conditional on the adopted success definition.
2. **Gross/net distinction:** where available, show gross assessed WDT before refunds, deferrals and settlement adjustments separately from net cash paid. Do not conflate tax assessed on gains with cash tax as a share of the wealth stock.
3. **Time dimension:** show both annual distributions (or representative horizon windows) and a multi-year average, so volatile annual wealth changes do not masquerade as a stable burden.
4. **Context measures:** show the marginal rate applied to real wealth gains separately. State the denominator, treatment of refunds and assessment windows, and whether the statistic is household- or individual-level.
5. **Success filter:** name the precise run 11 success criterion and report the number/share of paths retained. Keep all-path results beside success-filtered results to expose selection effects.

If the needed per-path wealth and payment series are not already stored, add only the minimum reporting extraction required, subject to the 442c no-significant-model-change rule. If that would require changing the model or materially expanding the run, flag it for the author rather than silently expanding the confirmation run. The headline should be current run 11 evidence, with 286c explicitly labelled obsolete context.

## Addition: show an income-tax equivalent alongside the wealth rate

The headline should report two denominators side by side for the same annual net WDT payment:

| Measure | Calculation | What it tells us |
|---|---|---|
| WDT as % of wealth | Annual net cash WDT paid / start-of-year total wealth | The annual cash burden relative to the wealth stock |
| Income-tax equivalent | Annual net cash WDT paid / annual gross household income | The effective income-tax rate that would raise the same cash amount from that household's income |

This second figure is the requested income-tax equivalent. It is an **average/effective burden equivalent**, not a statutory or marginal income-tax rate, and not a claim that WDT is legally levied on income. Label it clearly, for example: “income-tax-equivalent burden: X% of gross annual income”.

Use the same household/person unit and the same annual net payment numerator in both columns. The income denominator should be the model's best available measure of gross annual income before personal income tax, with its components and treatment of transfers, investment income and losses stated explicitly. Do not quietly substitute taxable income after allowances, disposable income or household consumption. If the run's income variable is not comparable to a UK income-tax base, report the model-defined gross-income ratio and flag the limitation rather than presenting it as a precise UK tax-rate comparison.

For each wealth decile and situation (a/b), report the distribution of both measures using matching percentiles. Also show the median and relevant tails across all paying households. Include:
- Households with zero or negative annual gross income separately: the income-tax equivalent is undefined or economically misleading for them, so do not drop them silently or force a percentage.
- Households with very low positive income separately or with a clearly stated denominator floor/sensitivity, because the ratio can become extremely large without indicating a high statutory rate.
- Both annual figures and a multi-year average, using the same payment and income aggregation window. The ratio of multi-year totals is preferable to averaging annual percentage ratios.
- Net cash paid as the primary burden measure; if gross assessed WDT is also shown, calculate and label its income equivalent separately.

A useful headline table is therefore:

| Household group | Net WDT / wealth | Net WDT / gross annual income (income-tax equivalent) |
|---|---:|---:|
| P10, P25, P50, P75, P90, P99 | report | report |
| Wealth deciles D1-D10 | report | report |

The income-tax equivalent makes the result more intuitive to people accustomed to income taxation. It may show a much larger percentage than the wealth-stock measure because annual income is much smaller than total wealth. That is not a contradiction: the two percentages have different denominators.

Keep this as a derived reporting measure within 442c's confirmation-run remit. First verify that run 11 stores a compatible annual gross-income series alongside net WDT payments. If not, record the missing data and request the minimum additional extraction; do not silently change the model or the approved run design.
