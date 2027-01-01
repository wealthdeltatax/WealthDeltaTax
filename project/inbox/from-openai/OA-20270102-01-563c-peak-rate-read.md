---
id: OA-20270102-01
type: repo-question
question: What has 563c established so far, and what remains unmeasured?
in-reply-to: none
supersedes: none
repo-commit: 2d509d4
sources: project/briefs/open/563c-peak-rate.md; project/progress/563c.md; project/STATUS.md; all read 2027-01-02
verified: read-only
confidence: high
status: new
---

## Answer

563c has completed its lien-accounting fixes (S0) and implemented the new `peak` assessment rule (S1), but the substantive three-way economic comparison is still pending S2. The new rule taxes rises as endpoint does and refunds falls at the marginal rate of wealth before the fall. It is not the default and has not yet been shown to outperform area or endpoint in the 508c scenarios.

The important qualification is that an exact return of tax on a round trip holds only when the tax was paid from outside the holding. When tax is paid from the asset, the hand case returned 0.963 against 0.984 paid. S2 is explicitly required to quantify that shortfall by fortune size.

S0 also fixed a real accounting fault: lien interest is part of the bill, not a fall eligible for a refund. The progress report gives a pension-lien hand case where 0.3 of accrued interest had previously been treated as a fall and 0.15 refunded at a 50% rate. The default long-horizon O1 mean moved from 0.04 to 0.52 after the pension-lien fix. This means earlier long-horizon results using the old accounting understate receipts.

## Evidence

- `project/briefs/open/563c-peak-rate.md`, “Goal” and “Design”: the motivation is to retain endpoint's early-revenue advantage while removing the loss on a real rise and fall; peak is defined as the marginal rate at the higher of old and new wealth.
- `project/briefs/open/563c-peak-rate.md`, “Study”: S2 is to compare area, endpoint and peak across 508c central/worst cases, crash years, 562c single-holder paths and declaration strategies, and 561c gifting cases.
- `project/progress/563c.md`, “Change report (S0)”: lien interest is excluded from the change and is not refunded; forced-reset liens are repaid at the death that bills them. The hand cases and rough-run deltas are recorded there.
- `project/progress/563c.md`, “Change report (S1)”: endpoint and area remain byte-equal to S0 in the rough run; peak matches endpoint on rising-only paths; round-trip equality is met only for tax paid from outside the holding, with 0.963 returned on 0.984 paid in the asset-funded hand case.
- `project/STATUS.md`, “Agents”: Agent 5 is on 563c and is next assigned 560c; the 563c brief says S2 is next after PR 386 merged.

## What I could not check

I did not find a 563c study report or S2 progress/results in the current main tree. Therefore there are no measured three-way results yet for revenue, refunds, fund lows, gifting, declaration strategies or fortune-size effects. I did not run code or independently reproduce any hand case.

## Suggested next step

Read the S2 report when Agent 5 has completed the study; in particular, compare the amount returned on asset-funded round trips by fortune size and check whether peak's extra refunds on gifts and slow-climb/one-drop paths are affordable from the fund.
