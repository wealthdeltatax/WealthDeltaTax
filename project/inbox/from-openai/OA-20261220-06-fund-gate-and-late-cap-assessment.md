---
id: OA-20261220-06
type: discussion
question: What do 436c and 450c establish, and what is the value and risk of the proposed 456c follow-up?
in-reply-to: project/briefs/open/456c-the-gate-steered-by-the-break-even-fund-and-a-late-cap.md
supersedes: none
repo-commit: e3ced17
sources: project/briefs/open/456c-the-gate-steered-by-the-break-even-fund-and-a-late-cap.md; results/450c-fund-gap-cap/design.md; results/450c-fund-gap-cap/report.md; results/450c-fund-gap-cap/verdict.md; results/436c-fund-rules/report.md; model-specs/refund-architecture.md; results/431c-architecture/report.md
verified: read-only
confidence: high
status: new
---

## Answer

456c is a well-targeted follow-up, but it has not yet produced results: its status is hold and it depends on 450c. Its most valuable possible result is an early algebraic stop: determine whether G1 is already the existing sustainability gate expressed through the break-even identity. If so, G1 should be dropped as redundant, not implemented or studied as a new control. G2, the event-triggered late cap, is the genuinely new question. It may identify a safe way to release excess only after the nine taxes are fully replaced, but completion of replacement is not itself proof that the remaining fund is surplus. The continuing funding condition must still hold.

The completed evidence supports three conclusions:
1. 436c shows a real trade-off: caps reduce the fund by spending it and can breach the replacement promise; the prospective gate protects replacement by waiting, but can leave an implausibly large fund.
2. 450c shows that a cap following the contemporaneous residual gap releases capital too early. Every tested gap-cap margin and timing variant breached on essentially all paths.
3. The next useful control question is therefore not another general fund cap. It is whether the existing gate already expresses the break-even floor, and whether a late, post-completion ceiling can release only genuine excess without weakening either promise.

## Evidence

### 436c: the control trade-off

results/436c-fund-rules/report.md, section 1, says caps 3 and 5 reduce the fund to 1.7–3.5 times GDP but bring breach in some cells; cap 10 is often nearly inert. The prospective step gate has 0.0% breach in all 18 cells, but at the a x 34 reference cell its median fund is 527% of GDP at year 100 and 14,820% at year 300. Section 3 says no tested arm limits the x 10 fund without a material breach.

This is conditional model evidence, not a practical fund forecast: the report explicitly says there is no shock scenario, the asset base is held constant, and the huge-fund cost term dominates at extreme sizes.

### 450c: the residual-gap cap fails through timing

results/450c-fund-gap-cap/report.md reports 486 runs, 26 settings, 1,000 paths, 300 years and three seeds. All four margins had 100.0% reference-cell breach by year 300; the lowest breach by year 100 across the 18 cells was 99.8%. No unpaid refund occurred, but the Treasury draw was on 9.8–10.8% of reference-cell paths.

The cap first bound in year 8 on all paths and released 25.1% of GDP by year 20. The median fund at year 20 was 37% of GDP against 130% uncapped. The report attributes the failure to the early release and the council's later funding needs, not to an inadequate margin. The ahead, from, and alternative smoothing/return variants did not remove the failure. replace_safe reduced breach but made replacement slower.

The verdict (results/450c-fund-gap-cap/verdict.md) excludes this cap from the run 11 base and candidate arms. It allows it only as a labelled negative control if the author wants it shown.

### 456c: what is genuinely new

The 456c brief correctly narrows the question to:
- G1: a gate steered by F*, with a stop condition if the existing gate already implements the same inequality.
- G2: a cap whose activation is the path-specific event that all nine taxes have been replaced, rather than a fixed calendar year.
- G3: the combination, only if the individual arms justify it.

The gate specification in model-specs/refund-architecture.md says a step opens only if commitment is within a tolerance-adjusted envelope: smoothed net receipts plus a retained share of (r-g) times the fund. The 456c proposed G1 compares L with a tolerance-adjusted F* = max(D-T,0)/p. These are algebraically equivalent in the simplified case where the same D, T, p, fund stock, timing and tolerance are used. But the implemented gate also includes a five-year receipts window, a retention factor, refund claims and operating costs, and a prospective commitment D + Delta. So equivalence is plausible, not automatic. The brief is right to require the exact algebra and identify differences in smoothing, tolerance and commitment timing before building anything.

G2 is worth testing because its trigger avoids the early transition period that destroyed 450c's gap cap. But it must not assume that “the nine are done” means the fund can be drawn down freely. The completed plan may still have a positive F*: recurring net WDT flow may remain below the retired-tax commitment. The late cap should therefore preserve the full post-completion break-even requirement plus its stated margin, and the existing S/L and replace_safe protections. It should also report whether the cap causes later gate reinstatements or a renewed funding shortfall.

### Architecture context

results/431c-architecture/report.md found that the refund architecture variants gave nearly identical results; the gate, rather than the placement of refund risk, determined the replacement trade-off. This reinforces the value of testing the gate/cap interaction rather than reopening the fund-only versus backstop architecture question.

## What I could not check

456c has no design or results yet in the current main tree. I have not checked its future implementation, run outputs or the exact algebra in executable code. The underlying model's fixed-return, no-shock limitations remain material. The current gate's foresight/stress assumptions are also not a full actuarial valuation.

## Suggested next step

Proceed with 456c S1 only. Require a written algebraic comparison using identical definitions and timing for D, T, p and fund stock; if G1 is redundant, stop it there. Then design G2 around the post-nine event and the continuing break-even floor, with no build until the guru has reviewed the design.