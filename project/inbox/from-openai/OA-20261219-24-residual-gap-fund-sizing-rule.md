---
id: OA-20261219-24
type: discussion
question: Is residual tax-replacement revenue divided by a sustainable fund distribution rate a useful live fund target for the proactive council, and how much of this already exists?
in-reply-to: none
supersedes: none
repo-commit: f205860d
sources: repo: model-specs/fund-size-rule.md; model-specs/fund-cap.md; model-specs/swf-redesign.md; model-specs/reserve-targets.md; results/436c-fund-rules/report.md (436c); results/426c-fund-size-rule/report_s3b.md (426c); results/413c-fund-return-asset-base/report.md (413c); project/briefs/done/426c-the-funds-size-from-standard-actuarial-rules.md; project/briefs/done/436c-the-funds-size-and-the-rule-that-limits-it.md; project/STATUS.md (main f205860d)
verified: read-only
confidence: high
status: new
---

## Answer

The core arithmetic is already in the project. 436c explicitly tests the combined-funding condition T + pF >= D and reports the break-even fund F* = max(D - T, 0) / p, where T is net WDT flow available for replacement, D is the receipts of taxes already retired, and p is the sustainable distribution rate. This is almost exactly the author's proposed residual-gap rule. The genuinely new step would be to turn F* into a forward-looking target for the proactive council, add a stated safety margin, and calibrate p against the joint downside distribution of fund returns and WDT receipts rather than use a single return assumption.

The proposal should therefore be treated as an extension / operationalisation of 436c, not a wholly new fund-sizing concept. It may also replace or simplify the failed 426c replacement-commitment term, but only after its accounting and timing are reconciled.

## Evidence

### 1. The direct match: 436c

results/436c-fund-rules/report.md, section 5, defines the combined-funding condition as:

> T + pF >= D

It defines T as M1a + M1b less cost paid; fund additions are M1c and are not part of T. It tests p = r - g (the fund's distribution while preserving its value relative to GDP), and separately records p = r as an alternative institutional rule. It requires the break-even F = max(D - T, 0) / p to be shown beside the actual fund.

The 436c report is a map, not a selected rule. It says:
- The funding condition was covered in 56% of paths at year 100 for the uncapped a x 34, 4.74% cell, and 78% at year 300.
- Cap 5 covered 55% at year 100 and 84% at year 300.
- The gate step covered 68% at year 100 and 76% at year 300.
- With p = r, coverage was 86 to 94%, demonstrating that the chosen distribution rule materially changes the answer.
- The report says no shock scenario was run, the asset base was held constant, and T's cost term dominates at very large funds.

These are reported model outputs, not real-world forecasts. The coverage percentages are path shares under that study's scenario assumptions.

### 2. 426c already tried a related actuarial commitment term

model-specs/fund-size-rule.md defines term d as:

> max(D - take, 0) / max(r - g, 0.01)

This is the replacement revenue not carried by the year's net receipts, capitalised as a perpetuity at median return less median GDP growth. The full target adds accrued refund provisions, 12-month liquidity, joint-stress capital, and a chosen share of this replacement commitment.

However, results/426c-fund-size-rule/report_s3b.md diagnoses the failure clearly: the rule failed the replacement promise, not the refund promise. Across 798 runs, no path had an unpaid refund or unpaid cost after S and L, but political ever-breach was 99.9 to 100% for as_built and incremental; the full commitment basis still breached in 19.5 to 100% of paths, with no setting at or below 5%. The note says this diagnoses that particular rule and its commitment base, not actuarial sizing in general.

The important lesson is not that residual-gap capitalisation is wrong. It is that a target based on a commitment must count the obligations from the correct start date and must not release capital before future obligations are accounted for. The simpler 436c break-even identity is more transparent, but it still needs a dynamic implementation that respects the planned tax-retirement schedule.

### 3. It is not yet a proactive-council rule

The current specifications already let the council respond to reserve levels and replacement conditions:
- model-specs/reserve-targets.md: S* and L* are built from a reserve unit A and multiples; L includes n(D + Delta), and a step pauses below a fraction of L*.
- model-specs/fund-cap.md: the GDP-form cap can release excess L to accelerate replacement; the council's pace/reversal logic remains in force, and release is skipped in a reversal year.
- model-specs/swf-redesign.md: S protects refunds first; L backs S and supports replacement.

But 436c's F* is a reported adequacy diagnostic. The report does not say the proactive council actively targets that F* each year. Nor does it show a calibrated target safety margin or a council response to a changing residual gap.

### 4. Proposed extension: a residual-gap target with a joint-stress margin

A clean starting identity is:

F*_t = max(D_t - T_t, 0) / p*_t

Then define a target range rather than a point:
- p*_t: a conservative, net-of-cost sustainable distribution rate, estimated from the joint return / GDP-growth distribution over a stated horizon and confidence level;
- m: an explicit capital margin, shown as a range;
- Ftarget_t = (1 + m) x F*_t, or equivalently require coverage above 1 by a published ratio.

The council could compare actual eligible fund capital with Ftarget and use the gap as one input to its pace decision: slow or pause further tax retirement when coverage falls below the lower boundary; resume or accelerate only after coverage recovers. It should not automatically release capital merely because the median path is above target.

This needs at least four separate quantities:
1. Refund reserve S and accrued refund liabilities (the refund promise).
2. Joint-stress capital against simultaneous refund increases and fund-asset losses.
3. Replacement capital F* for taxes already retired (the residual revenue promise).
4. Liquidity and operating-cost allowance, including any Treasury backstop claim.

Do not count the same capital in two categories unless the waterfall explicitly permits it and the stress test shows both obligations can be met simultaneously.

### 5. The central technical issue: correlated returns and receipts

A simple ratio using average r - g is not enough. WDT receipts, GDP, the retired-tax revenue gap and fund returns can all move together. A market fall can reduce net WDT receipts, increase refunds, lower the fund's asset value and change GDP growth at the same time. The council needs the distribution of the joint residual:

max(D_t - T_t, 0) and the corresponding net sustainable return on F_t, under the same scenario/path.

A more robust calibration would calculate F* path by path (or from a stated tail quantile of the joint distribution), then report the median, P90/P95 and a stress range. A fixed safety margin on a mean return can be misleading if the downside correlation is strong or if returns are sequence-sensitive.

Also distinguish:
- expected investment return from a sustainable distribution rate;
- nominal return from real return;
- real return from return in excess of GDP growth;
- gross return from return net of investment and operating costs;
- temporary drawdown from a permanent reduction in the fund's real or GDP-relative value.

The model already recognises size-dependent return risk: 413c shows that conclusions become sensitive to fund share of the asset base and the return elasticity. But 436c's combined-funding report explicitly says its asset base is constant and no shock scenario was run. Those are material gaps for a live target.

## What I could not check

- I read the relevant specifications and reports at main commit f205860d; I did not inspect every underlying path-level output or recompute any figures.
- I did not establish whether the current proactive-council code can already read the 436c break-even fund outputs, or whether a new council lever is required.
- The report's p = r - g and p = r alternatives are reported, not an empirically calibrated sustainable distribution policy.
- No safety-margin range is supported by the current results.
- The model's existing return-size treatment is not yet a joint stress test of asset returns, receipts, refunds, GDP and replacement demand.

## Suggested next step

A short design brief should extend 436c rather than reopen 426c: calculate a pathwise residual-gap target and coverage ratio using the existing reconciled T and D definitions; compare p = r - g with a conservative net-return distribution rule; add labelled safety-margin ranges; then test whether the proactive council can use the coverage ratio to adjust pace without compromising S, joint-stress capital, or already-committed replacement. Keep the existing council and uncapped fund as reference arms. No default or central margin should be chosen until the joint-stress results are read.
