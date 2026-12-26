---
id: OA-20261226-08
type: discussion
question: Does Draft 3 describe the declaration findings precisely, and are any material corrections still needed?
in-reply-to: OA-20261226-07
supersedes: none
repo-commit: 29c9ded
sources: project/WDT.md §§3–12; results/512c-declaration-test/design.md and tables.md; results/512c-declaration-test/report.md; results/506c-tolerant-zone-width/report.md and tables.md; project/decisions.md (2026-12-26)
verified: read-only
confidence: high
status: new
---

## Answer

Draft 3 is substantially sound and incorporates the main corrections from the previous review. I found one worthwhile precision correction in §10.2: it compresses two different declaration experiments into a sentence that can be read as if they were the same strategy. This is not a substantive reversal of the conclusion, but the wording should distinguish the 512c hand case from the 506c grandfathered-opening result.

## Evidence

### 1. §10.2 combines two distinct tests

Draft 3 says:

> In the hand case of an asset declared at double that then doubles and is sold (Route C, 512c), the holder ends with more, with no loss of value; counted in present value the same case comes out behind, because tax on the high figure is paid early and returned late.

In 512c, the strategy called `enter 2` means declaring at twice the true value at the grandfathered opening **and at every year after**. It is not just a one-off opening declaration at twice value. In the Route C rising-value/sale case, this strategy gives the holder **+£5.35m end wealth**, but **-£1.13m discounted gain** against truthful declaration (512c `tables.md`, Route C end-wealth and discounted tables; `design.md`, Strategies).

Suggested clarification:

> In 512c's Route C `enter 2` case, the holder declares at twice the true value at the opening and in every subsequent year. On the steadily rising path, selling at the end leaves the holder £5.35m better off in final wealth, despite the asset never losing value. Discounted at 4.74%, the same strategy is £1.13m worse off: the tax is paid earlier and the later benefit is worth less.

### 2. The 506c 29% result is a different, more extreme finding

Draft 3 says:

> The model's larger finding (506c: up to 29% more at death) is in final wealth, not present value.

The distinction between final wealth and present value is correct. But the maximum is not a mild 5% overvaluation. In 506c's grandfathered control, the largest gain is **29.39% at alpha = 5**, where alpha is the declared-to-true value ratio: a fivefold declaration. This is the largest gain across the tested declaration grid, not the result for a 5% overstatement (506c `tables.md`, grandfathered control; `report.md`, S2).

Suggested clarification:

> The separate 506c result is a maximum gain of about 29% in final wealth at death, at a fivefold declared value (alpha = 5) in the grandfathered control. It is not a present-value gain, and it should not be read as the effect of a small valuation error.

The note need not include both suggested rewrites if the author wants §10.2 shorter. The essential point is to label the strategies and the scale of the 506c maximum accurately.

### 3. Other sections

The earlier substantive points are addressed:
- §4.4 now distinguishes Route B's payment choices from an election to move a non-fungible asset to Route D.
- §7.5 makes both market-price effects conditional and explicitly says neither is a peg.
- §3.4 correctly leaves area versus end-point open, matching the 26 December decision.
- §6.3 correctly labels the 5%-of-GDP start-up loan as a model assumption rather than a necessary WDT feature.
- §10.2 now acknowledges the 506c final-wealth result rather than claiming high opening declarations only benefit after a later loss.

I found no other material contradiction with the latest decision digest or the inspected 506c/512c reports.

## What I could not check

This was a read-only document review. I did not run the model or verify the underlying calculations independently; the figures above are copied from the committed reports and tables. I did not review the whole model specification or every legacy paper.

## Suggested next step

Clarify §10.2 so the reader can distinguish the repeated `enter 2` strategy in 512c from the fivefold maximum-gain case in 506c. No model or policy change is suggested.
