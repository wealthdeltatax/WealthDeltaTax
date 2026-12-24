---
id: OA-20261204-01
type: discussion
question: Which dashboard outputs are most useful, what do the displayed studies reveal, and where should the author look first?
in-reply-to: none
supersedes: none
repo-commit: 0972aa9
sources: results/230c-dashboard/index.html (dashboard structure and embedded data); results/230c-dashboard/report.md (sections 1, 232c, 242c, 258c); results/230c-dashboard/studies.py (TABLES); results/230c-dashboard/studies.js (study views); results/255c-headline-corrected/report.md; results/255c-council-corrected/report.md; results/246c-phase-two/report.md; results/244c-l-diagnostics/report.md; results/252c-gap/report.md; results/181c-final-run/README.md; project/STATUS.md. All repository sources read on 2026-12-04.
verified: read-only
confidence: high
status: new
---

## Answer

The dashboard is best used as a navigation layer across three different kinds of evidence, not as one coherent current model run:

1. **Core screening views:** the 448-point household screening sweep, 200 paths and one seed, from commit `a9fc1a7`. These are good for finding patterns and choosing where to investigate, not for precise tail probabilities.
2. **Study views:** 28 CSV tables and 19,240 cells copied from the studies, covering briefs 244c to 258c. These mix directional 200-path/one-seed results with stronger three-seed, 1,000-path results. Read the path/seed label on each chart.
3. **Full runs:** a separate slot that compares saved `outputs.json` files and shows their run records, validation, hashes and failed calibration points. This is the place to distinguish a provisional baseline from later runs that are not baselines.

For understanding the WDT's current sustainability problem, start with **Growth map → Boundary by growth → Success and failure → Council → Reserve drain → Phase two → Class gap → Index and receipts**. Then use **All outputs** and **Full runs** to inspect the actual output cells and the run evidence. The Fund balance, Revenue, Refund cover and Tax mix views are useful for tracing mechanisms in the older screening sweep.

## Evidence and how to use the dashboard

### 1. Core views: diagnose before interpreting

The page has 12 core views: Boundary, Replacement time, Failure shares, Fill year, Effect of a setting, Fund balance, Revenue, Refund cover, Tax mix, Points, Headline run and All outputs. The nine study views are Boundary by growth, Success and failure, Council, Phase two, Index and receipts, Reserve drain, Growth map, Class gap and Full runs. The page itself says it is exploratory, household-arm only, approximate because class returns are represented by the fund's asset return, and does not rerun the model (dashboard `index.html`; `report.md`, opening section).

- **Boundary / Replacement time / Failure shares:** use these to orient yourself in the original sweep. Keep political failure distinct from fund failure. They are different events and the dashboard deliberately separates them.
- **Fund balance:** use the S, L and S+L lines together, then inspect below-target shares, troughs, first events and L's draws. Do not read S+L as S. The old `S_pct_gdp` series is S+L; S alone comes from the later series3 data (dashboard `report.md`, section “Fund balance”).
- **Revenue:** inspect M1 beside M1a, M1b, M1c and M1d. The identity is M1 = M1a + M1b + M1c − M1d on each path. Do not add the displayed medians and expect them to equal the median of M1: median(sum) is not sum(medians).
- **Refund cover:** compare cover from S alone against S+L. S-only cover is the more demanding operational view; combined cover can conceal dependence on the long reserve.
- **Tax mix:** use it to compare the total tax base/receipts with the individual wealth-tax line. The year-100 M1a jump is explicitly flagged as unexplained in the dashboard's source report; do not treat it as an established mechanism.
- **Points:** useful for looking up one named screening point after a chart raises a question. It is not the best first screen.
- **Headline run:** use for the 1,000-path quick run's headline cells, burden, declaration and liquidity outputs. It stores p10/mean/p90 (or lo/point/hi), not medians; “no_central” is a status, not a missing numeric value.
- **All outputs:** this is the best reference for the 47 output IDs and the cells actually present in a selected full-run file. Filter dimensions until one remains free to get a chart; otherwise use the table. It also exposes outputs that were not run or withheld rather than silently filling them.

### 2. Growth and the boundary: the most informative pair of views

The **Growth map** is essential because reinvestment share s is not the same thing as realised payer-wealth growth. The 247c override double-counted part of what household saving already retains; after overlap removal, s=50 and s=85 represent roughly 0.4–0.5% and 1.5–1.6% annual growth, not the 1.07% and 2.1% previously implied. The corrected 255c run then solves the net-financial-and-pension cases at s=68.64% for 1.1% growth and s=98.17% for 2.1% (reported in `results/255c-headline-corrected/report.md`, “Growth match”).

Go directly from Growth map to **Boundary by growth**:

- No extra gain: boundary x=2.26% (95% interval 2.20–2.31).
- Corrected 1.1% growth, net financial and pension: x=3.27% (3.17–3.38).
- Corrected 2.1% growth, net financial and pension: x=5.34% (5.13–5.56).
- At 1.1%, the all-four-classes reading gives x=5.31% (5.17–5.46), substantially above the net-financial-and-pension reading.
- At 2.1%, the all-four-classes reading has no boundary up to x=10%; success is 97.9% at x=10%.

These are 255c's three-seed, 1,000-path-per-seed headline results, not the 200-path screening sweep. The difference between the two class readings is not a minor parameter tweak: it changes which household wealth classes receive the extra gain. Treat 3.27–5.31 at 1.1% as the meaningful displayed range, not a single preferred estimate. The 2.1% results are materially more favourable but the net-financial-and-pension case requires almost all the regime yield to be reinvested.

### 3. Council: it improves the normal case, but does not solve the adverse case

The **Council** tab is probably the most important policy-design view after the boundary charts. In the corrected 255c study, G1 (the pace governor) beats passive P0 in all 18 paired 1,000-path comparisons, by 3.7 to 11.4 percentage points. At the nearest boundary points, success rises from 79.8% to 86.1% in the 1.1% case (x=3), and from 78.9% to 85.7% in the 2.1% case (x=5).

But look at A1 and A2 before drawing a conclusion:

- A1 is a 20-year zero-growth period. At the boundary-near points, G1 success falls to 52.0% (1.1%, x=3) and 46.9% (2.1%, x=5).
- A2 is a 30% valuation fall. G1 success is 71.0% and 72.0% respectively at those points.
- G1 defers or pauses commitments in every path in the reported scenarios. It delays completion of the six taxes by about three to four years at the boundary-near points.

The council improves the ordinary scenario and reduces fund failure in adverse scenarios, but does not maintain the 75% political-success line at either headline boundary under A1 or A2. The 100-year horizon cannot establish indefinite sustainability. The tab's 200-path stage-1 rows are directional; use the 1,000-path stage-2 rows for the main comparisons. Source: `results/255c-council-corrected/report.md`, “Stage 2” and “The two-by-two”.

### 4. Reserve drain: inspect the mechanism, not just the zero line

The **Reserve drain** tab is a good visual summary, but the report's bridge is the more revealing evidence. At x=5% in 244c, L reaches zero in 148 of 200 paths. From peak to zero, committed replacement draws 130.8 percentage points of GDP from L, against only 16.0 points of fund return; GDP denominator growth accounts for a further 28.7-point fall in L/GDP. This is real depletion, not merely a denominator illusion. Refunds and running costs are not the principal drain. Source: `results/244c-l-diagnostics/report.md`, sections 1–2.

Use the tab's case table and bridge together:
- Is L actually being spent, or merely shrinking relative to GDP?
- Which flow consumes it?
- Does the result change when fund return is varied relative to GDP growth?
- Are pauses triggered by the target rising, or by assets falling through the target?

The report's answer is that committed replacement is the dominant draw, and asset loss rather than target growth starts most pauses. The base fund already shares the taxpayer market path; the original “safe fund” premise was wrong. The safe-return counterfactual is much worse, not a fix.

### 5. Phase two: useful falsification of a tempting explanation

The **Phase two** tab tests whether the second-stage replacement of income tax, NICs and VAT is the main reason L drains. It is not. At x=5%, political failure falls from 75% to 51% when phase two is removed. That is a meaningful improvement, but roughly two-thirds of the failure remains without phase two. The six first-stage taxes alone still produce a long-reserve problem: at x=5%, median L is 16% of GDP in year 100 and 42.5% of paths have L at zero by then. Source: `results/246c-phase-two/report.md`, “Answer”.

This makes Phase two a secondary pressure, not the root cause. It is a useful tab because it shows the effect of turning off a whole commitment block, rather than merely correlating L with another series.

### 6. Class gap: why the same growth rate produces different boundaries

The **Class gap** tab is unusually valuable because it explains why 237c and 247c disagree at matched realised growth of 1.07%. The boundary is 5.04% when the extra gain reaches all four classes and 3.21% when it reaches net financial wealth and pensions only. The decomposition attributes +2.97 x to property, +0.42 to physical wealth, −0.71 to net financial wealth and −0.96 to pensions, with +0.11 interaction. Property is the main favourable carrier; pension is the largest adverse contributor. Source: `results/252c-gap/report.md`, “The gap placed, in x”.

This is a reminder that “wealth grows 1.1% faster than GDP” is not a complete scenario description. The class receiving the growth matters. Use this view to challenge any headline that treats aggregate wealth growth as interchangeable across assets.

### 7. Index and receipts: a potentially important design lever

The **Index and receipts** tab puts political success, M1a receipts, the wealth-weighted rate and L on one screen for alternative threshold indexes. The study's result is that fixed real pounds is the only tested index that holds receipts against GDP; GDP-per-head and wealth-linked indexes do not restore the rate. Source: `results/248c-index-sensitivity/` tables, surfaced by `studies.py` as `idx_boundary`, `idx_success`, `idx_fund` and `idx_rate`; see also the 248c report if a detailed interpretation is needed.

This is worth revisiting because it links a seemingly technical indexation choice to the long-run revenue path. It is not yet a recommendation: the tested cases and their distributional consequences need to be read together.

## What I could not check / important limits

- I read the dashboard page, its builder/data loader, study-view code, dashboard report, and the relevant study reports. I did not run a browser session or regenerate the dashboard.
- The core screening sweep is one seed and 200 paths; it is directional. It is also explicitly approximate because class returns are replaced by the fund's asset return.
- The study tabs are heterogeneous. Some use 200 paths and one seed; 255c headline results use three seeds of 1,000 paths. Always read the badge and source report before comparing precision.
- The Full runs slot is only as current as the dashboard build. The run README currently identifies run 2 as the provisional baseline; runs 4 and 5 are market-path runs and are explicitly not baselines. Run 5 has all five points present but met 0 of 5 calibration targets. Do not let “all points present” be mistaken for “calibrated”. Source: `results/181c-final-run/README.md` and `project/STATUS.md`.
- The dashboard study loader currently maps tables through 258c. It does not include the newer 260c nine-tax replacement study, 263c reserve-pace work, 265c rate-trimming study, 267c tolerant-zone study, or 270c corporate-levy study. The dashboard is therefore a useful research map, but not a complete view of the latest December 4 findings. Source: `results/230c-dashboard/studies.py` TABLES versus `project/STATUS.md` “Recently done”.
- The 258c report describes the study tables as copied CSV cells, with no new statistics calculated by the dashboard. Treat the dashboard as a presentation layer; the study report and CSV remain the evidence.

## Suggested next step

Refresh the study tabs after the current 260c–274c work has settled, especially adding the nine-tax replacement-time data, the funding-ratio pace and stall-detector results, the tolerant-zone corrected outputs, and the corporate-levy trace. In the meantime, use the navigation sequence above and open each report alongside its dashboard tab.
