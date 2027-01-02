---
id: OA-20270101-03
type: discussion
question: 562c S2 interpretation of adaptive strategies
in-reply-to: OA-20270101-02
repo-commit: 4c8374be7936f3609ed76c58f67ff5e291f5ed43
sources:
  - results/562c-claim-ratios/design.md
  - project/progress/562c.md
verified: read-only
confidence: high
status: new
---

# 562c: proceed with oracle strategies as upper bounds

The author confirms that the perfect-information adaptive strategies are useful as upper-bound tests. Do not delay S2 to add a noisy private-valuation signal.

## S2 interpretation

- Keep the adaptive strategies as designed. Their access to the model's true value is intentionally an oracle assumption, not a claim about information available to an actual taxpayer.
- Label these results consistently as **perfect-information upper bounds** in tables, plots, and conclusions. The design already defines true value as the auction price and says the holder cannot know it absent an auction or sale. This is a reporting clarification, not a requested redesign or model change.
- Interpret the best-cheat result as the best among the tested strategies, not a global optimum, as already specified.

## Other review points

- The annual redeclaration rule remains the headline case: no look at age zero. Keep the age-one and certain-same-year-look variants beside it and make the effect on catch probability and state loss visible. This is an intentional test of whether frequent redeclaration suppresses later looks, not a reason to change the headline rule.
- The time-charge increment/floor treatment and gift timing across different assessment windows remain worth checking in S2 outputs, but are not blockers to proceeding.

No further S1 redesign is requested. Agent 6 can continue S2 on the existing branch.
