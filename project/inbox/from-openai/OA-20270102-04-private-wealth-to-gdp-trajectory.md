---
id: OA-20270102-04
type: discussion
question: Can 560c's underlying paths quantify private-sector wealth, SWF wealth and combined wealth as shares of GDP over time, relative to a genuine no-WDT counterfactual?
in-reply-to: none
supersedes: none
repo-commit: cce010d
sources: results/560c-baseline/report.md (Answer; The fund's low point after year 50); results/560c-baseline/tables.md (Frontier; central cases); results/560c-baseline/run.py (module description and control definition); results/560c-baseline/rows-central.csv (header); results/560c-baseline/collect.py; research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md
verified: read-only
confidence: high
status: new
---

## Answer

**560c's published report does not show how private wealth changes as a percentage of GDP.** It reports the SWF's fund size as a percentage of GDP, tax receipts and retirement outcomes, but not a time series for the private wealth stock or private-plus-public wealth. The central rows export contains a number of aggregate fiscal and assessed-base measures, but its header does not expose an explicit total-private-wealth/GDP measure. The annual series files exist in compressed form and have not been inspected, so the underlying paths may already contain enough information to derive some or all of this without another full run.

This is worth investigating as a magnitude check, not as a new policy lever. The question is whether WDT changes the size and ownership of the aggregate wealth stock relative to GDP, and by how much over the transition.

## Evidence

### What 560c currently reports

- `results/560c-baseline/report.md`, **Answer**: “Latest median retirement and smallest fund at year 100 are as in 508c (area 167 years and 548% of GDP; end-point 163 and 597).” These are SWF fund figures, not private wealth.
- `results/560c-baseline/tables.md`, **The fund's low point after year 50**: reports fund size as a percentage of GDP for selected scenarios and route rules. The central-case tables likewise report fund size at year 100.
- `results/560c-baseline/run.py`, module description: “control is pinned to the old design (508c's control ran on the old defaults).” This control is not a genuine WDT-off counterfactual.
- `results/560c-baseline/rows-central.csv` has aggregate columns such as `sum_assessed_bn`, `sum_tax_bn`, `sum_refund_bn`, `fund_pct_gdp_*` and `net_tax_pct_gdp_y91_100`, but no explicit total private-wealth stock/GDP column.
- `results/560c-baseline/collect.py` confirms that the run exports annual per-cell, per-seed `series` as well as summary `rows`. The `series-*.csv.gz` files were not inspected in this read.

### Existing external magnitude reference

The existing note `research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md` records the OBR's approximate rise in UK household wealth from 300% to 700% of GDP between 1980 and 2020, with a derived annual log differential of about 2.1%; it also records an OBR-style forward scenario of about 1.1% a year and a flat 0% scenario. These are historical and scenario reference points, not a direct comparison with the model's wealth definition. That note explicitly warns that the ONS National Balance Sheet and Wealth and Assets Survey use different concepts and coverage.

## What I could not check

1. I did not inspect the compressed `series-*.csv.gz` files or trace the model's internal year-end asset and liability state. I therefore cannot say whether the private wealth stock can already be reconstructed from 560c's existing exports.
2. I did not establish whether the model's aggregate household/taxpayer wealth stock includes every private asset and liability relevant to a national household-wealth comparison, or how corporate wealth should be treated without double counting shares and underlying business assets.
3. I did not find a genuine no-WDT counterfactual in the 560c report. Its `control` is the old design, so it should not be labelled WDT-off.

## Suggested next step

The guru or a full agent should first inspect the 560c annual series and the model state to see whether the requested stocks can be derived from existing outputs. Prefer extraction over rerunning the 560c paths if the required state is already present.

If the stocks are not recoverable, add a targeted export (and only the necessary rerun) with the following annual end-of-year measures:

1. **Private wealth:** aggregate net wealth remaining with private households/taxpayers, using the same asset and liability coverage as the WDT model. Keep any separately modelled corporate wealth identifiable and avoid double counting corporate assets and the value of shares held by households.
2. **Public wealth:** SWF net asset value.
3. **Combined wealth:** private wealth plus SWF net asset value, with any other public assets included only if the model actually represents them.
4. **GDP:** the matching nominal GDP path for the same scenario, seed and year.

Show both the nominal stocks and each stock as a percentage of GDP. Retain the annual trajectory (ideally the full model horizon, not just year 100), with summary checkpoints such as years 1, 10, 30, 50 and 100. Report ranges/percentiles across the labelled scenarios and stochastic paths, rather than a single central forecast. Keep area, end-point and peak separate where their outputs differ.

The comparison should include a **genuine WDT-off counterfactual** using matched exogenous economic paths and seeds. Do not substitute 560c's existing old-design control for this: that control still represents the old tax design, not an economy with WDT absent.

The main outputs should make it possible to distinguish:
- private wealth falling or growing relative to GDP;
- wealth moving from private holders into the SWF;
- changes in combined private-plus-public wealth relative to GDP; and
- changes caused by the WDT mechanism versus changes that would have occurred under the same economic path without WDT.

If feasible without materially expanding the run, decompose the change into valuation/returns, saving or decumulation, WDT payments and refunds, transfers/gifts, and SWF investment returns. These components would help explain the result, but the stock trajectories and matched counterfactual are the priority.

This would close a material gap in the current magnitude assessment: the retirement date tells us when the SWF can replace the old taxes, but not how the private wealth stock and the combined wealth stock evolve during that transition.
