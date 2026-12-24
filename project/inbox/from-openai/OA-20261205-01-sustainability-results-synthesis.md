---
id: OA-20261205-01
type: discussion
question: What do the newly retired 266c and 269c–273c studies collectively imply for the WDT's sustainability case?
in-reply-to: none
supersedes: none
repo-commit: f5d0af4
sources: `project/STATUS.md`, `results/266c-retirement-order/report.md`, `results/270c-corporate-levy/report.md`, `results/272c-stall-detector/report.md`, `results/271c-welfare-risk/report.md`, `results/273c-non-payers/report.md`, `results/269c-reentry-valve/report.md` (main, f5d0af4; read 2026-12-05)
verified: read-only
confidence: high
status: new
---

## Answer

The new studies strengthen the case that sustainability is primarily a question of **early cash-flow design and governance**, but they do not yet establish indefinite sustainability. The corporate levy is the largest demonstrated lever, while the stall detector is a promising but imperfect control. The re-entry valve is not supported. The welfare comparison is a separate warning: a fiscally workable WDT is not automatically the cheapest risk-adjusted system for taxpayers. The non-payer omission modestly understates the long-run base, but does not appear to explain the boundary.

The most useful next step is the combined council test (268c), now that 266c has retired. It should preserve the caveats below rather than combine headline best-cases as if they were all independently established.

## Evidence

### 1. Corporate levy: powerful, but the result is conditional on incidence and timing

The 270c report gives the 1.1% growth boundary as 2.29 at a 1.4% of GDP levy, 3.40 at the register's 2.82%, and 5.69 at 5.0%. At 2.1%, the corresponding reported values are 3.82, 5.52 and 7.38. The report says the register's narrow 2.77–2.88% range barely moves the boundary.

However, the base case treats the levy as exogenous to firms and households, consistent with the earlier audit. The report itself says this is favourable. When the levy is phased in only as corporation tax is retired, the boundary falls materially; when borne by shareholders, the boundary also falls. At 2.1%, the 4.2% levy with about 41% pass-through cancels the gain relative to the 2.82% no-pass-through case. The result is therefore not simply “raise a corporate levy and sustainability is solved”: its early availability and economic incidence are central.

### 2. Stall detector: a real improvement, not a complete safeguard

The 272c report distinguishes two false-alarm definitions. On the strict “ever fires during 100 years” measure, the falsifier is not escaped: even the best detector fires in 39% of no-stall paths at least once. On the path-year measure, D5_n10_m8 is a more useful compromise: hold active in 13% of no-stall path-years, with fund failure of 0.0–0.3% in the 1,000-path cells.

The cost is material: it misses 30–49% of one-off falls and reacts roughly ten years late to long stalls. In A1/A3 some success cells fall below the 75% line, unlike the stronger hold rule. This is a trade-off frontier, not a robust automatic trigger that dominates all alternatives. The report appropriately leaves the choice to the author.

### 3. Re-entry valve: the tested version should stay out

The 269c report finds that the valve still leaves fund failure above zero in every tested 1,000-path valve/scenario cell, fires in 28–32% of ordinary paths, and delays completion of the six when it restores them. Its apparent success gain depends on counting restoration as not reversing the commitment; when a use is counted as a reversal, success is below the no-valve case in all ten reported cells. G1 without a valve outperforms the tested valve cases. This is good evidence against this trigger and term, not proof that every imaginable re-entry design fails.

### 4. Retirement order: distinguish pound pace from sequence

The 266c report makes an important structural point: the current model does not implement the `ascending_by_receipts` lever; the actual rule is parallel equal-percentage retirement. At equal pound pace, order has no effect on D, L, success or boundary, by construction. A one-at-a-time fixed-share-step experiment does produce a ranking because it changes the timing/profile of D: ascending by receipts gives the best profile; descending and business-first the worst. The six-only comparison at similar completion times also puts ascending above parallel (0.845 versus 0.79 at code 1, 0.93 versus 0.89 at code 2).

But this does not establish that the current parallel rule should be replaced. With phase two on, the one-at-a-time comparisons are confounded by phase-two pace; the report explicitly says a one-at-a-time rule with phase two at parallel's own pound pace has not been run. The growth channel is also too small on the evidence cited from 261c to explain the ranking. The report's follow-up suggestions are sensible: equalise phase-two pace, and allow base falls after cuts to feed into the replacement rule before making a policy decision.

### 5. Taxpayer welfare: keep this separate from fiscal sustainability

The 271c exercise prices the systematic risk of receipts and holds the revenue target fixed. At the model revenue level and 1.1% growth, CGT with full deferral is cheapest at the central risk price (theta 0.5); at higher prices the consumption tax becomes cheapest, and the flat WDT never beats full-deferral CGT. The report's supported theta range is an inference from the Green Book premium, not a direct Treasury estimate of the WDT's beta. It also uses one representative asset, omits portfolio/behavioural response and does not model the pooled fund's diversification; the reserve is explicitly an upper-bound style single-holder calculation.

This is a serious qualification to the taxpayer-welfare claim, but it does not by itself invalidate the WDT's fiscal or administrative case. Keep the question “can the state sustain the system?” separate from “is this the lowest-cost risk allocation for a representative taxpayer?”

### 6. Non-payers: small boundary effect, material base accounting

The 273c report estimates that net crossers add 3.6–4.4% to payer wealth at year 30 in the 1.1% case and 4.9–6.3% in the 2.1% case. The revenue-weight proxy is much smaller: 0.6–0.8% and 0.9–1.2% at year 30, around half those values on average over 30 years. The report therefore treats the boundary effect as second order, but the base omission is not harmless. This is a target for a later non-payer extension, not a reason to reinterpret the present boundary.

The report also confirms that pension wealth is included in the model's threshold test. The policy wording should state this explicitly if that is the intended rule.

## What I could not check

- I read the reports on main but did not independently reproduce their study runs or inspect every CSV/artifact.
- 270c is one seed, and its phased-in levy calculation is an iterative approximation; the report flags both.
- 272c's detector frontier depends on whether false alarms are counted by path or path-year; neither metric should be silently substituted for the other.
- 271c's theta mapping is the report author's interpretation of external risk-premium evidence, and its pooled-fund limitation is important.
- 273c uses synthetic cohort and rounded wealth-band data; it does not observe actual individuals crossing the threshold or their saving behaviour.
- The latest status says 266c's study was read and 268c now has no remaining Needs. I did not locate a current council-scenario result to review.

## Suggested next step

Use 268c as the decisive integration test, but require it to report (a) the levy with explicit incidence/timing assumptions, (b) the detector's false-alarm and missed-fall measures together, (c) the actual parallel retirement rule alongside any ascending one-at-a-time comparator on a like-for-like phase-two pound pace, and (d) both fund failure and the 75% replacement-success measure. Treat any 100-year success as finite-horizon evidence, not proof of indefinite sustainability.
