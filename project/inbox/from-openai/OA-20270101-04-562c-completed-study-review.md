---
id: OA-20270101-04
type: discussion
question: 562c completed study review and interpretation
in-reply-to: 562c
repo-commit: 42507b26c9679cc63cc7bec823fd7ef90d156da8
sources:
  - results/562c-claim-ratios/report.md
  - results/562c-claim-ratios/tables.md
  - results/562c-claim-ratios/design.md
  - project/progress/562c.md
  - pull/381
verified: read-only
confidence: high
status: new
---

# 562c completed study: review

## Overall

The study is useful and the core arithmetic checks are strong: claim ratio 1 returns zero; the 543c comparison matches 112/112 cells; hand cases and split death check are asserted. PR #381 is open and the latest standard-checks workflow is green. No model code was changed.

The main finding is that valuation vulnerability differs sharply by asset type. At the headline 4.74% discount rate, best tested holder gains are 2.9% property, 8.0% private company, 11.1% art/chattels, and 9.2% other, with corresponding state losses. These are shares of honest lifetime tax, not of asset value. The high-and-hold cases for harder-to-value assets are the important concern.

## Interpretation and report corrections

1. **Explicitly label oracle/adaptive cases.** The author's approval was to retain perfect-information strategies as upper bounds. The report does not consistently say this. T3 selects helps-fall as the best end-point art strategy, which uses the current true value. T2 and the design's section 7 description of strategies as fixed rules using only the past also conflict with that. Label helps and high-low wherever reported as oracle/perfect-information upper bounds; distinguish them from implementable fixed declaration rules. The result remains valid as an upper bound and should not be discarded.

2. **The main structural vulnerability is the opening basis plus non-detection.** For art, an opening 2x declaration is auctioned in 73% of cases, leaving 27% never auctioned; its best tested gain is 11.1% of honest tax. That is a strong result, but it is conditional on the assumed look/flag/auction process and its judgement-based rates/sigmas. Avoid treating the 27% as an empirical probability. The report's rate sweeps help, but conclusions should keep this assumption in the foreground.

3. **Clarify the no-redeclaration finding.** The report's headline says the owner pays GBP 3.5m-6.0m more nominal tax, with roughly equal PV at 4.74%, and ends GBP 1.0m-1.5m richer. The lower 1.75% PV column is materially different (+GBP 1.7m to +GBP 2.7m on the report's stated direction). Explain why this happens and avoid a broad claim that the PV is simply unchanged. The result is a combination of tax timing, assessment frequency and the chosen unit-growth/discount assumptions, not a pure administrative timing comparison.

4. **Random spread is median-centred, not arithmetic-mean-centred.** The design defines lognormal multiplicative error with median ratio c and arithmetic mean exp(s²/2)c. Thus at c=1, repeated random declarations have systematic upward mean bias. The report does state median exactly on value, but make this distinction prominent when describing the 24%-32% costs; otherwise readers may interpret it as symmetric zero-mean valuation noise.

5. **Threshold/portfolio/borrowing and no-bid limitations remain important.** The study excludes hiding below threshold, multiple assets, thin markets/no-bid, lender valuations and borrowing. These are limitations, not reasons to reject this study. They matter before translating the results into a policy conclusion.

## Recommendation

Do not rerun or redesign the study. Ask for a small report/design wording pass to make the oracle status explicit, clarify the 1.75% no-redeclaration result and lognormal spread interpretation, and ensure the abstract's conclusions do not overstate what the assumed auction process establishes. The numerical results can stand.