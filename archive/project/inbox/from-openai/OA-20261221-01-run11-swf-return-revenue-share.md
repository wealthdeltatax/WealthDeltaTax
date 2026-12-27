---
id: OA-20261221-01
type: repo-question
question: Can Run 11 report the share of SWF funding/revenue supplied by investment returns, and extract the underlying data needed to calculate it?
in-reply-to: none
supersedes: none
repo-commit: main
sources: `results/442c-run11/`, especially `report.md`, `tables.md`, run outputs and code; earlier `results/398c-funding-decomposition/report.md` (398c) as a precedent; `project/agents/agent-openai.md`, `project/agents/openai-session-start.md`
verified: read-only
confidence: high
status: new
---

## Request

Please produce a Run 11 data extraction and reporting addendum that quantifies how much of the WDT system's funding/revenue comes from SWF investment returns.

The 398c funding decomposition already reported the fund's **net income reaching retired-tax demand** (M1c as a share of D), for example 100% in situation A and 39% in situation B in years 91–100, and 218% and 291% respectively in years 191–200 at x10. That is useful, but it is not the same as the percentage of total SWF/system revenue supplied by investment returns. Run 11 should provide the latter directly, with enough decomposition to avoid ambiguity.

## Main question and required definitions

Report at least these distinct ratios. Do not collapse them into one headline:

1. **Investment returns as a share of total SWF inflows/revenue**
   - Numerator: identify both gross investment return and net investment income available to the funding waterfall, after any costs/retentions that the model treats as deductions.
   - Denominator: total positive SWF funding inflows over the same period. Show the components separately, including WDT receipts, corporate levy/other modelled levies, investment income, and any other receipt or transfer classified as an inflow.
   - State clearly whether internal transfers, reserve releases, repayments, or capital injections are excluded from revenue/inflows. Do not count transfers between S and L as new revenue.

2. **Investment returns as a share of total funding available for retired-tax replacement**
   - Numerator: net fund income actually available to meet replacement demand (the equivalent of M1c or the appropriate Run 11 field).
   - Denominator: total funding actually available for replacement in the same period, including WDT receipts, levies, net fund income, and other eligible sources.
   - Report the ratio as a percentage, and also show each component as a percentage of retired-tax demand (D), so it can be compared with 398c.

3. **Gross investment return versus net/distributable fund income**
   - Show how much return is retained in the fund, how much is consumed by costs or other deductions, and how much reaches the funding/replacement waterfall.
   - If the model does not distinguish one of these items, say so explicitly rather than infer it.

## Periods and scenario coverage

Use the full Run 11 results and preserve its existing separation of situations A and B. Extract, where available:

- annual values and decade/window summaries for years 1–300;
- at minimum windows 1–10, 11–30, 31–50, 51–100, 101–200 and 201–300, or the closest native windows already used by Run 11;
- years 10, 30, 50, 100, 200 and 300 as point summaries;
- all relevant paces, council regimes, phases, return assumptions, and other scenario arms represented in Run 11. Do not silently restrict the headline to x10 or one seed;
- seed/path distributions, preferably P10/P50/P90 and any relevant breach/success-conditioned results. Keep successful and failed paths distinguishable; do not report only survivors without saying so.

If the full scenario grid makes the output too large, produce machine-readable tables plus a concise summary table covering the main/base configuration and clearly list the additional arms included.

## Calculation and aggregation requirements

- Use the model's actual cash-flow and stock-flow definitions. Trace the relevant fields back to their producing code and document signs, timing, and whether values are gross or net.
- Calculate ratios from path-level numerators and denominators before summarising across paths. Do not divide two separately calculated medians and present that as the median ratio.
- Provide both:
  - ratio of sums / aggregate share over each period, and
  - distribution of path-level shares where meaningful.
- Handle negative net investment income and periods with zero/negative denominators explicitly. Do not clip negative values or silently drop paths.
- Keep flows in consistent nominal/real units and GDP basis. State whether the percentage is a share of annual cash receipts, total funding available, or retired-tax demand.
- Reconcile each funding decomposition to its accounting identity, with residual/error checks. Avoid double-counting investment returns retained in the fund and later released as funding.
- Distinguish return generated on S and L, if the model tracks them separately, and identify whether return is credited before or after reserve/fund caps and council actions.

## Outputs

Please create:

1. A concise report with the definitions, key findings, caveats, and comparison to the 398c figures.
2. A machine-readable CSV (or equivalent existing Run 11 table format) with period/scenario/seed/path summary fields and all numerator/denominator components.
3. A compact headline table showing:
   - SWF net investment income / total SWF inflows;
   - SWF net investment income / total funding available for replacement;
   - total funding available / retired-tax demand;
   - each funding source / retired-tax demand.
4. A reconciliation/check table demonstrating that the component flows add up correctly.

## Important interpretation point

The aim is to answer a straightforward question: **At each stage of the transition, what percentage of the system's funding is being supplied by the SWF's investment returns, rather than by current WDT and levy receipts?**

Do not treat the SWF's accumulated asset stock as revenue. Do not interpret a return share above 100% of retired-tax demand as an error: it can mean the fund supplies more than current demand and the surplus is retained or replenishes reserves. But do explain it.

## Implementation boundary

Prefer extracting fields already generated by Run 11. If the necessary path-level components are not retained, identify exactly which arrays/fields are missing and whether a reporting-only extraction pass or targeted rerun is required. Do not change the economic model or calibrate parameters for this task. Any code changes should be limited to output/extraction/reporting, with the existing Run 11 results preserved for comparison.

If Run 11 does not actually model a distinct cash-flow item needed for the requested ratio, report that as a model/output limitation rather than inventing a proxy.
