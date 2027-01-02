---
id: OA-20270102-06-rating-rule-after-565c
type: discussion
question: Which WDT rating rule best fits the design after the completed 560c, 563c and 565c results?
in-reply-to: none
supersedes: none
repo-commit: a9323a3
sources: `project/WDT.md` 3.4, 5.1-5.4 and 11.1; `results/563c-peak-rate/report.md` sections 1-3; `results/565c-giving/report.md` sections 1-5; `project/decisions.md` 2027-01-02
verified: read-only
confidence: high
status: new
---

## Answer

**Area is the strongest fit and should be the preferred rule, with end-point retained only if the author deliberately values permanent taxation of temporary gains more than symmetric treatment of losses. Peak is not a compelling compromise: it repairs end-point's round-trip asymmetry, but 565c shows that its generous giver refunds create a material reserve cost when large estates are transferred.** This is a normative recommendation, not a result established by the safety runs.

The three rules are all inside the policy's safety envelope in 560c. That means safety does not select between them. The real choice is the treatment of temporary wealth changes and the refund obligation created by a fall or gift.

## Evidence

### What the simple round-trip example establishes

For a continuous marginal-rate curve with cumulative function F, area charges the signed difference F(W_new) - F(W_old). The charge on a rise is exactly reversed by the charge on the same fall, before the refund cap, floor and route rules. This is the cleanest mathematical expression of taxing the change in wealth rather than treating a temporary high valuation as a permanent taxable event.

End-point instead applies the rate at the new wealth to the whole signed change. It is intentionally asymmetric: the rise is charged at the higher rate and the fall is refunded at the lower rate. The difference is not a modelling accident; it is the design choice illustrated by the 10 -> 20 -> 10 example.

Peak applies the higher of the old and new wealth rates to the signed change. It therefore makes a simple round trip symmetric, like area, but unlike area it is not the integral of the marginal-rate curve. It is a different rule with path-dependent consequences once there are multiple steps, caps, floors and transfers.

The example should say explicitly that it abstracts from tax-funded shrinkage, caps, floors, assessment windows and investment returns. It demonstrates the rule's local arithmetic, not the realised cash refund in the full WDT.

### 560c and 563c: safety does not settle the principle

The 560c result is correctly read as no decisive safety winner. In the first central case, receipts in years 1-30 are 3.74, 4.14 and 4.14% of GDP for area, end-point and peak; worst-scenario tier 1 is 69.9, 39.0 and 42.9%. Paths short by over 0.5% of GDP are 0.30, 0.33 and 0.33%. These figures show a trade-off, not a safety failure: tier 1 is a warning and S has L behind it.

563c adds the individual behaviour that matters to the principle. A £1m holder who doubles and falls by the same pounds gets 86% of the bill back under area, 44% under end-point and 89% under peak when tax is paid from the holding. The shortfall from 100% is not evidence that the rule is asymmetric: paying the tax from the holding means the post-tax holding did not return to its original value. At larger fortunes the percentages converge, as the marginal-rate curve is nearer its ceiling.

Peak's no-gift policy results are close to end-point: receipts are level or slightly higher, refunds slightly higher, retirement differs by 0.4 years in the first central case, and tier 1 rises by 0 to 6 points. That is not enough to justify the extra conceptual machinery if area already expresses the intended rule.

### 565c changes the weight of the gifting objection

565c confirms that the giver's refund is the main driver of the tier 1 increase in the death-form scenarios. With the refund not paid, the change from share zero is at most 1.4 points across the four tested scenarios, all three rules and the gift shares examined. The report says the death form is an upper bound: the year between gift and death is omitted and the death year is known.

For whole-estate gifts in the first central case, tier 1 is 77% under area, 17% under end-point and 87% under peak. This is a material cost of the generous refund under peak, not a reason to describe giving as undesirable. The life-form results show wealth being spread among recipients and are not a full-population inequality measure. The gift shares are assumed, not estimated behavioural responses.

The author has already decided that a genuine lifetime gift may earn the giver a refund and that there is no cap on that refund against the recipient's tax. That normative choice should be held fixed while choosing the rating rule. Otherwise the choice risks being driven by a fiscal consequence that the author has expressly said is not, by itself, the objective.

### The refund floor is not a substitute for choosing the rule

WDT.md 5.4 defines the floor using F, the area under the marginal-rate curve. The design text says the floor exists only with unit refunds in the current model. It should not be conflated with the rating rule itself. 563c reports that without the floor peak can be used to take back earlier tax by climbing slowly and dropping once; none of the tested cases did so with the floor. This is a reason to preserve and test the floor, not a reason to choose peak.

## What I could not check

I read the merged reports and current design text, not the underlying code or raw run artifacts. The 565c report itself says recipient tax and later growth are not fully separated in the death-form reconciliation, and its lifetime-gift recipient study is restricted to rich-list lines. No model result establishes which rule maximises long-run welfare or the political legitimacy of the system.

The inbox branch is behind the main commit read for this note. Main was read at `a9323a3`; the note is being added to the existing `inbox/openai` branch, whose head was `a6da78e`.

## Suggested next step

The author should rule area unless they affirmatively want a temporary rise to leave a permanent tax liability after wealth has returned to its starting point. Keep the 560c safety comparison as evidence that the choice is affordable, and record the reason as a constitutional principle: the WDT taxes the net change in wealth, so equal and opposite changes should cancel before the stated refund cap, floor and route-specific rules.
