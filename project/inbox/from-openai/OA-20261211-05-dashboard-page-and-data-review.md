---
id: OA-20261211-05
type: discussion
question: Does the current “Where the mechanism fails” dashboard present the current evidence accurately, and what should readers take from its data?
in-reply-to: none
supersedes: none
repo-commit: e9576c3
sources: results/230c-dashboard/index.html and results/230c-dashboard/report.md (main, e9576c3); results/230c-dashboard/build.py (main, e9576c3); results/268c-council-scenario/pace-map-tranche.md (359c); results/361c-fund-cap-fix/report.md (361c); results/362c-ledger-sizes/report.md (366c); results/292c-headline/predictions.md (main, e9576c3); project/STATUS.md and project/decisions.md (main, e9576c3)
verified: read-only
confidence: high
status: new
---

## Answer

**The page is a substantial improvement and its central message is uncomfortable but real: under the fixed, non-reactive council rule, transition pace is the dominant failure lever, the tranche levy helps but does not remove the trade-off, and the tested fund cap designs do not solve the stock/flow problem.** The data support those conditional statements. They do not establish that WDT will fail in reality, nor that the proposed uncapped fund is sustainable. The dashboard is still an interim S2 page: it is built from 359c, 361c and 366c data, not the 288c headline run. Its strongest weakness at present is that several visually comparable outputs come from different studies, sample designs and slightly different settings; the page needs to make that provenance visible at the point of reading.

## Evidence

### 1. What the map says

In situation (a), the 359c tranche map at N1 reports political failure of 0.6%, 18.1%, 69.2% and 87.8% as pace x rises from 5 to 10, 20 and 30. At x 20, raising N from 1 to 3 reduces the share from 69.2% to 46.7%; at x 30 it reduces it from 87.8% to 73.2%. Situation (b) is materially less adverse: at N1 the corresponding shares are 0.0%, 0.8%, 49.0% and 78.3%. These are reported simulation shares, not estimated real-world probabilities. The relationship is strong and monotone in this grid: pace dominates, levy size is second.

The map also reveals a separate fund issue. At x 5 in (a), political failure is below 1% but the fund-failure flag is 25–26%, while borrowing is 0–2% of paths. At x 10, N1, the map has 18.1% political failure, 38.6% fund failure and 6.7% of paths with a government draw. This distinction matters: the 1e-9 fund flag is a numerical tripwire, not equivalent to a material unpaid refund or a material fiscal cost. The page should not let the colour scale or a single “failure” label imply otherwise.

### 2. What the fund/cap data say

The 361c report is a strong negative result for the tested cap architecture. The replace_safe variant still has 100% political failure in all 32 cells tested; the replace rows do too. The reported mechanism is a stock/flow mismatch: releasing a stock to finance tax cuts creates a permanent annual revenue cost, which then drains L. Rebate can bound L, but political failure remains 63.3–100% in the tested cells and the nine-tax replacement stalls in many paths. The current A2 s 6, cap-off option is therefore the least-bad tested design in this comparison, not a proven sustainable solution.

At the reference x 10, N1, A2 s 6, the 350/361 fund data show L at 151% of GDP in year 25, 1,765% in year 100 and 204,640% at the end of the 300-year horizon in situation (a). These are not credible long-run forecasts. They are the output of a deliberately extended mechanical path under the current aggregate growth assumptions. The log scale is sensible, but the end value needs an explicit warning beside it, not just in the banner.

### 3. What the assumption panel says

The 366c sensitivity results are useful precisely because they resist a simplistic “everything is conservative” story. At the reference point, removing the 12% payer-wealth haircut lowers political failure by 6.1 percentage points in (a) and 0.5 points in (b), and lowers the nine's never-finish share by 6.2 points in (a). That haircut therefore pushes this result towards failure, especially in (a). Removing the tail pension ceiling raises political failure by 3.3 points in (a) and 2.3 in (b), so the ceiling is failure-reducing in this setting. The wealth-scale switch has no effect at this point because the point does not sample that draw. Other ledger entries are explicitly not measured or have no switch. That is honest reporting; “not measured” must not be visually mistaken for “no effect”.

### 4. Important qualifications about the page and its data

- **Mixed provenance at the reference point.** The map's x 10/N1 cell comes from 359c (two seeds, 1,000 paths per seed); the fund checks draw on a separate 350c study (200 paths across three seeds); the assumption deltas and completion shares come from 366c (one seed, 1,000 paths). The page's completion reference is therefore not literally the same simulation sample as its map cell. The 366c report says its default reproduces 359c within stated bounds, but the government-draw share differs materially (1.4% versus 6.7% in (a), 0.3% versus 2.8% in (b)); the likely explanation is a different government running-cost setting and is explicitly untested. Show the study/source and path count on each view, and avoid implying all displayed metrics are one coherent run.
- **The map's precision is limited.** The 359c report gives the mean of two seeds and their spread, but the page does not expose uncertainty or seed spread in its primary view. With only two seeds, a cell's decimal precision should not look like a precise probability estimate. The 288c grid is planned at 1,000 paths by three seeds and the point at 10,000 paths; those should supersede the screening data where applicable.
- **The event is not the severity.** The 1e-9 fund flag can count negligible numerical gaps. It must remain distinct from material shortfall tiers, unpaid refunds and government borrowing. The 288c severity outputs are the essential next step, not a cosmetic enhancement.
- **Horizon and censoring.** “Never finish” means not complete within 300 years, not literally never. Completion curves need to show the unresolved share at year 300 as right-censored. The current report says the non-reference completion curves are drawn through percentiles and a final share, not the run's own curve; this should be labelled clearly.
- **The current page is S2, not the finished dashboard.** The shortfall view and lever ribbons are still marked as needing 288c; yearly S/L series are also absent. project/STATUS.md says 288c is GO but awaits the author's instruction to dispatch the full run. Do not describe the dashboard as containing 288c results yet.
- **The two growth situations are scenario anchors, not likelihood weights.** The dashboard does not estimate which is more likely. The more favourable (b) result must not be presented as the expected outcome.

## What I could not check

This is a read-only review of the dashboard and its committed source reports at main commit e9576c3. I did not run the dashboard, inspect every raw path, or independently recompute the displayed values. I did not verify whether the current public website deployment serves this exact index.html; the repository page is results/230c-dashboard/index.html. I have not seen the 288c full-run outputs because the status board still records the run as awaiting dispatch.

## Suggested next step

After 288c is read, complete S3 with the shortfall fan, first-breach timing, materiality tiers and lever ribbons; pair each view with its source study, path count, seed count and horizon; and put the distinction between numerical fund flags, material refund shortfalls and government borrowing directly beside the map. Preserve the current S2 page as the pre-288c screening record rather than silently replacing its provenance.
