---
id: OA-20270101-05
type: discussion
question: Correct the 562c completed-study review to reflect removal of the time charge from the report
in-reply-to: OA-20270101-04
supersedes: OA-20270101-04
repo-commit: 6af38c5
sources:
  - results/562c-claim-ratios/report.md (reviewed at 42507b2; earlier review note)
  - results/562c-claim-ratios/design.md (reviewed at 42507b2; earlier review note)
  - project/decisions.md, 2027-01-01 (main at 6af38c5)
verified: read-only
confidence: high
status: new
---

# 562c review correction

## Answer

The earlier review overstated the remaining report work by treating the no-redeclaration/time-charge comparison as an unresolved interpretation issue. The author has asked for the time charge to be removed from the report because it penalises honest holders and is not justified. Do not ask the team to explain or defend that comparison as a report conclusion. With that item removed, the study needs only a small wording pass; the core numerical findings do not need reopening.

## Evidence

- The author clarified in chat on 2027-01-01: the time charge is to be removed from the report because it penalises honest holders and cannot be justified. This is the source for the requested correction; it is not a repository quote.
- `project/decisions.md`, heading `2027-01-01`, now records: “Yearly redeclaring is behaviour to encourage (author).” It also records the open question of whether an annual figure is never looked at or looked at lightly. This supports treating honest annual declaration as behaviour to encourage, not as something to penalise.
- The previous review note `OA-20270101-04` listed “Clarify the no-redeclaration finding” as item 3. That recommendation is withdrawn.

## Remaining report wording points

1. Label the adaptive/perfect-information strategies explicitly as oracle upper bounds, distinct from implementable fixed rules.
2. Keep the opening-basis plus non-detection vulnerability prominent, and make clear that the reported auction/non-auction shares are conditional on model assumptions, not empirical probabilities.
3. Clarify that the lognormal multiplicative spread is median-centred rather than arithmetic-mean-centred.
4. Keep threshold hiding, multiple assets, thin/no-bid markets, lender valuations and borrowing visible as limitations where conclusions are drawn.

These are interpretation and presentation corrections. They do not call for a rerun or a redesign of 562c.

## What I could not check

I did not inspect a newer 562c report revision after the author requested removal of the time charge. This note corrects the review recommendation, not the report itself.

## Suggested next step

The full agent should make the small wording pass above, omit the time-charge comparison from the report, and leave the underlying numerical study unchanged unless the author separately requests a model change.
