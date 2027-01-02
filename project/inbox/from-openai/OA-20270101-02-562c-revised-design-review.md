---
id: OA-20270101-02
type: discussion
question: Is the revised 562c S1 design ready for S2, and what material modelling risks remain?
in-reply-to: 562c
supersedes: OA-20270101-01
repo-commit: 2fdb379
sources: code/562c-claim-ratios at 4c8374be7936f3609ed76c58f67ff5e291f5ed43; results/562c-claim-ratios/design.md sections 0-9; project/progress/562c.md; model/model_v3/core/check.py; results/543c-declaration-envelope/ext.py; results/543c-declaration-envelope/design-ext.md; project/WDT.md sections 3.2, 3.7, 3.10, 4.6-4.8
verified: read-only
confidence: high
status: new
---

## Answer

The revised S1 is substantially stronger and addresses most of the earlier review. It is suitable to proceed to S2 after the author confirms the remaining design choices. Two issues deserve explicit treatment before implementation: several adaptive strategies use the simulator's hidden true value as if the taxpayer could observe it, and annual redeclaration can reset figure age to zero every year, eliminating all later looks under the headline hazard rule. These are not reasons to abandon the study; they change how its results should be interpreted and what should be compared.

## Evidence

### 1. Adaptive strategies have oracle information

Section 3 of results/562c-claim-ratios/design.md defines “reset when it helps” by testing whether the true value is below the standing basis by a trigger and whether the reset would pay a refund. “High then low” triggers when true value falls below 90% of its entry value. Section 6 hand cases also condition on the true value. But section 1 defines true value as the price an auction would find, and says the holder cannot know it absent an auction or sale.

This gives those strategies information unavailable to the taxpayer. The same issue applies more generally to ratios defined as a fixed multiple of true value: these are useful stylised misstatement experiments, but not literally implementable declaration rules unless the holder has a sufficiently accurate private signal.

Recommendation: keep the current oracle strategies but label them as upper-bound / perfect-information cases, not realistic adaptive strategies. Add one modest signal-based counterpart if it can be done without changing model/: the holder observes a noisy private estimate, with an explicit signal-error spread, and decides whether to reset using only the estimate and past declarations. If that is too much for S2, state clearly that the adaptive results are oracle bounds and defer the signal case.

### 2. Annual redeclaration can suppress later looks

model/model_v3/core/check.py computes the later look probability as hazard multiplied by the age of the standing figure. A reset updates the figure date to the current year. results/543c-declaration-envelope/ext.py likewise computes age as t minus declared_at, then odds as hazard times age; the same-year reset has age zero unless the “each new declaration also looked at” variant is enabled.

Thus a taxpayer who redeclares every year resets age to zero before the later look opportunity. Under the headline rule, they receive no later look between annual declarations. This is a material strategic interaction, not merely a technical edge case. The design already recognises it in project/progress/562c.md: a yearly figure has no look at age zero, with age-one treatment and a certain same-year look as comparisons.

Recommendation: keep the author's headline rule, but make this consequence a named result in the report: annual redeclaration's effective later-look probability, the comparison with age-one treatment and certain same-year look, and the resulting change in best-cheat strategy and state loss. Do not bury it in a generic check-variant table. It directly tests whether the checking rule rewards frequent declarations.

### 3. Neutral-band definition is now workable

Section 0(C) defines the denominator as the honest holder's lifetime tax less refunds plus fees and charges; it suppresses percentage shares when the baseline is under 0.1% of opening value and reports money instead. Section 1 defines signed holder and state differences and their denominators. This resolves the earlier ambiguity sufficiently. Keep the money amounts prominent, because a percentage of a small baseline can otherwise mislead.

### 4. Gift and death treatment is much improved, but retain the timing distinction

Section 0(B) says each side is assessed at its own assessment date, including different windows. Sections 4 and 6 report giver, recipient and combined positions, and compare death with a same-date gift baseline. This is the right direction and reflects WDT 3.2 and 3.10.

One reporting requirement: show the timing difference where giver and recipient have different windows, not just the combined lifetime total. The different assessment dates can create a temporary financing advantage or cost even when the ultimate combined liability is unchanged. The design says different windows are allowed but should ensure the output exposes this timing effect.

### 5. Time charge: preserve the no-double-charge boundary, but clarify negative annual increments

Section 5 correctly separates annual shortfall accrual from total-at-discovery and states that window interest is not charged in this variant. However, the proposed annual formula uses the difference between successive T values and floors the final sum at zero. If the asset value falls after an earlier rise, the incremental tax shortfall can be negative. It is unclear whether this negative increment offsets interest already accrued on earlier unpaid tax, or whether the outstanding arrears are floored / carried forward year by year.

Recommend defining T_s as a non-decreasing cumulative unpaid tax shortfall, or explicitly showing both interpretations. This matters because WDT 4.7 says a downward auction moves the basis but refunds nothing. A later fall should not silently reverse previously accrued interest on tax that remains owed.

### 6. Best-cheat selection and distribution reporting

The independent choose/score path split is a good addition. The design correctly labels the maximum as best among tested strategies, not a global optimum, and specifies median, p5/p95 and path shares. Keep the training and scoring split fixed before inspecting results; do not tune the strategy grid after seeing the score set.

### 7. A scope point: threshold hiding

The author has explicitly excluded below-threshold hiding as a low-value residual and the brief records this as an unmodelled residual. That is a legitimate scope decision. It should remain a limitation, not be described as a demonstrated absence of a threshold exploit.

## What I could not check

Read-only review only. S1 is design-only; no 562c driver or run exists in the progress report. I did not verify the hand-case arithmetic by executing the kernel, and I did not inspect any S2 implementation. The branch is two commits ahead of main and has no divergence at the reviewed snapshot.

## Suggested next step

Before S2, ask the author to confirm two labels/choices: (1) adaptive strategies using true value are oracle upper bounds unless a private-signal case is added; (2) annual redeclaration's zero-age effect is a headline finding, with age-one and certain-look comparisons. Also clarify whether negative annual shortfall increments can offset earlier time-charge accrual. Then proceed with S2 without changing model/.
