---
id: OA-20261209-01
type: discussion
question: What do the latest completed WDT briefs change, and what remains material before 288c?
in-reply-to: none
supersedes: none
repo-commit: ca8042f
sources: project/STATUS.md (Recently done; Agents); project/decisions.md (2026-12-09 entries); project/briefs/done/338c-lines-that-keep-their-place-in-the-wealth-distribution.md; results/319c-threshold-map/report.md; results/207c-fund-cap/report-336c.md; results/318c-cash-settlement/report.md; research/notes/337r-d1-d3-income-and-liquid-assets.md; project/briefs/open/339c-promise-regimes-backstop-early-cap-and-the-qualified-promise.md; project/briefs/open/340c-fund-targets-how-s-and-l-are-sized-and-why-they-grow.md
verified: read-only
confidence: high
status: new
---

## Answer

The latest results strengthen the model's treatment of household incidence and transition, but expose a more fundamental calibration issue: the household wealth lines compound faster than the GDP index even under the corrected cohort interpretation. This may be driving the explosive long-run tax base and fund targets. The next priority is to understand that divergence before treating the headline as economically meaningful. The threshold map also shows that a visible majority is not a durable state under the reference design. Briefs 339c and 340c remain unfinished; 288c still depends on them.

## Evidence

- `project/STATUS.md`, Recently done, 2026-12-09: 338c changes `line_growth` from `persons` to `cohort`; D1 growth falls from 6.33 to 3.34% a year in (a), and 7.66 to 5.00% in (b). Payer share at year 100 falls from 100% to 80% in (a), and 100% to 90% in (b). The six do not move. The nine's never-finish share rises from 43.6 to 47.9% in (a), and 3.8 to 6.2% in (b).
- `project/decisions.md`, 2026-12-09 338c entry: the cohort cap still holds each line to the arm's own aggregate, 3.24% in (a) and 4.92% in (b), against the GDP index at 1.57%. The entry says this implies wealth/GDP growth of 1.7 and 3.4 percentage points a year, and identifies it as the likely driver of the very large year-300 receipts and L*; whether to cap to an external rate is undecided. This is the most consequential open modelling question in the new batch.
- `results/319c-threshold-map/report.md`, Answer: the nine reaches `maj50` in every path and cell, but in the fixed case the median path falls back below 50% two years after first passing. It stays above for 10 more years in only 4% of paths in (a) and 5% in (b). The report also states that the benchmark is a conditional design target, not evidence of public support; it is a household, not adult, measure, and rests on a non-joint income/wealth distribution.
- `results/318c-cash-settlement/report.md`, Verdict and Limits: most of the stylised households' WDT is an ordinary cash bill, with a quarter by sale and a deferred portion; the pensioner in (b) is the only stylised case with substantial strain. However, the income ratios use today's income held fixed while wealth and WDT rise, and death-time settlements are not recorded. Treat this as a route/accounting diagnostic, not a fully calibrated liquidity result.
- `results/207c-fund-cap/report-336c.md`, sections 1 and 2: the cap binds on every path but does not stop fund growth because the target itself keeps growing; after about year 150 the fund still rises without bound. `replace` accelerates the six but raises unpaid-refund and political failure. This reinforces the need to diagnose the target and base, not simply tune the excess-release cap.
- `research/notes/337r-d1-d3-income-and-liquid-assets.md`, Answer and Breaks and limits: D1 to D3 income estimates are £25,500, £31,000 and £37,500 per household, but the method disagrees with the Resolution Foundation comparison (94% versus about 70% of D1 in the bottom five income deciles). D1 net financial wealth is -£5,400 per household. The note explicitly says net financial wealth is not liquid assets and cannot establish a cash balance. These rows improve the low-end representation but do not solve the joint-distribution or liquidity-data gap.
- `project/briefs/open/339c-promise-regimes...`, Implementation notes: the three regimes have been coded and the study was started (run 48239760834) but not read; acceptance criteria and tripwire are not yet verified. It is not a completed result.
- `project/briefs/open/340c-fund-targets...`, Status: ready at this commit; its diagnostic is exactly the right follow-up to 338c, comparing `cohort` and `persons` and decomposing A, S*, L* and the cap. The current `project/lane-plan.html` removes 338c from 340c's Needs, while the brief header still lists 338c; reconcile the stale header before dispatch/continuation.
- `project/STATUS.md`, Agents and Recently done: 288c remains assigned to Agent 5 and its lane-plan Needs now show 339c and 340c. Thus the headline is not yet ready to release.

## What I could not check

I did not run code or CI, independently recompute study results, or inspect the 339c run logs. I have not read the full 340c report because it has not yet been produced. The 337r income and net-financial-wealth estimates remain derived/proxy inputs, not a joint microdata distribution.

## Suggested next step

Finish and read 339c's study, then complete 340c as a read-only decomposition. Before 288c, settle whether the household-line growth cap should reference the model arm's own aggregate or an external wealth/GDP growth anchor; document the choice as a labelled assumption or sensitivity rather than silently treating it as empirically established.
