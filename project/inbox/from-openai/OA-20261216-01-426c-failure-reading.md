---
id: OA-20261216-01
type: repo-question
question: Does 426c show that an actuarially sized fund is impossible, or does its failure metric and commitment definition need a different reading?
in-reply-to: none
supersedes: none
repo-commit: 9a589b0
sources: repo: code/426c-fund-size-rule at d073af2f (project/progress/426c.md; results/426c-fund-size-rule/report.md; results/426c-fund-size-rule/report_s3.md; results/426c-fund-size-rule/tables_sweep.md; model-specs/fund-size-rule.md; model-specs/swf-redesign.md; results/292c-headline/run.py); https://www.iais.org/uploads/2022/01/13__Guidance_paper_No__2_1_1_on_the_structure_of_regulatory_capital_requirements.pdf (read 2026-12-16, paras 9-16); https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32009L0138 (read 2026-12-16, Arts 100-102)
verified: read-only
confidence: high
status: new
---

## Answer

426c does **not** show that an actuarially sized fund is impossible, and its 99.8-100% headline is not a 99.8-100% fund-solvency failure rate. The sweep's breach measure is an annual **replacement shortfall**: the amount of already-replaced tax revenue not raised in a year, above 0.01% of GDP. This is the project's political-failure axis, not the fund-failure event. The specification defines fund failure separately as a refund or operating cost left unpaid after S and L. 426c's S3 report does not publish that separate unpaid-refund result, so it cannot establish that the fund's refund guarantee itself failed.

The tested sizing/release rule nevertheless has a serious failure: it releases the early surplus against a small commitment measured only from replacement already completed. At launch, D is zero, so the replacement-commitment term d is zero. The rule therefore sees only liquidity and stress capital, releases the excess to accelerate replacement, and drives L to its floor. Later, as more tax is retired, the replacement commitment grows, but the fund has already been spent and this rule has no mechanism to rebuild it. The model then records large shortfalls in meeting the revenue of taxes already retired.

The most accurate conclusion is: **the 426c rule, as specified, is unsafe for the combined promise to refund losses and finance the replacement of retired taxes. The experiment identifies a timing/commitment-recognition defect, not a proof that a smaller actuarial fund cannot work.**

## Evidence

### What “breach” actually measures

- `results/292c-headline/run.py` constructs `shortfall_pct_gdp` from `f['unmet']`, and `political_failure` from the cumulative unmet amount.
- Its `axes()` function defines a breach as annual `shortfall_pct_gdp > 0.01`; `paths_with_breach` is the share of paths with at least one such year during the horizon. Thus 99.8-100% is an **ever-breached path share over 300 years**, not the share of years in failure or the share of funds that cannot pay refunds.
- `model-specs/swf-redesign.md`, section 3, defines two distinct events: fund failure is an unpaid refund or operating cost after S and L; political failure is committed replacement not met after L is exhausted.
- `results/426c-fund-size-rule/report_s3.md` reports 99.8-100% paths with the replacement shortfall, while 56-100% have a maximum gap of at least 20% GDP. This is not merely the 0.01% trigger producing trivial false alarms. However, the report does not give the separate unpaid-refund/fund-failure series for S3.

### What the sizing rule did

- `model-specs/fund-size-rule.md` defines d as `max(D - take, 0) / max(r - g, 0.01)`: the current year's replaced revenue not carried by net receipts, capitalised as a perpetuity.
- `model/model_v3/core/fund_size.py` applies that value to the current year, then sets the release ceiling to T less S, never below L*. There is no prospective term for the full future replacement schedule.
- `results/426c-fund-size-rule/report_s3.md` says d is zero before replacement begins; the release then takes the fund down to S* + L*. The commitment rises later, but the rule cannot rebuild the released capital. It identifies this as a design property of the chosen d definition, not a hook bug.
- S1's large unconstrained fund is 1.8-8 times the four-term target in the relevant proactive cells. This is not a valid contradiction: S1 measures T while the unconstrained fund is allowed to compound; S3 switches on a rule that releases that accumulated surplus early. The two are different paths, not a controlled comparison of two steady-state fund sizes.
- S3 reports the nine are completed earlier on paper, but with replacement shortfalls on the way. Faster completion is therefore not a successful outcome under the project's own two-part promise.

### Actuarial interpretation

The IAIS framework explicitly distinguishes technical provisions (assets needed to meet obligations over their lifetime) from required capital (additional resources against adverse losses), and calls for a total-balance-sheet view of assets, liabilities, capital and resources (paras 9-13). It says capital should keep obligations payable as they fall due under adversity (paras 15-16). Solvency II likewise separates technical provisions from eligible own funds/SCR and calibrates the SCR against unexpected losses (Arts 76-77, 100-102).

This supports the four-part separation in 426c, but it does not validate its particular proxy for d. The model's current-year D-based perpetuity is a valuation of the commitment already accumulated, not the whole planned replacement programme. Whether future planned cuts count as a liability from day one is a policy/legal question: if the state has made an irrevocable commitment to retire the whole schedule, the liability should be prospective; if the commitment arises only as each tax is actually retired, the rule still needs to prevent an early release from undermining the later obligations it creates.

## What I could not check

- I did not rerun the model or inspect the raw per-path S3 artifacts. The S3 report and progress note say the run was read, but this is a read-only review.
- The S3 report does not show the separate unpaid-refund/fund-failure share. Therefore I cannot say whether refunds remained fully paid under the rule.
- The actuarial analogies are frameworks, not a direct regulatory template for a sovereign tax-and-refund fund. The IAIS/Solvency II material does not prescribe a GDP multiple or a WDT-specific target.

## Suggested next step

Before changing the fund-size formula, ask the full agent to produce one diagnostic table from the existing S3 path outputs: (1) political shortfall ever/annual/cumulative, (2) unpaid refunds and costs after S and L, (3) years and amounts L backstops S, and (4) fund assets against accrued refund provisions and stress capital. Then compare two explicitly different commitment bases: the full planned replacement schedule recognised from launch, versus obligations recognised incrementally as each tax is retired, with a release rule that cannot spend the capital required by the newly created obligation. Keep both as labelled arms; do not infer a default from 426c.
