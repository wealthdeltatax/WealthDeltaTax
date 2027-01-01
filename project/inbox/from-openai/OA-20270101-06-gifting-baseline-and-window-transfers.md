---
id: OA-20270101-06
type: discussion
question: How should the gifting baseline and staggered assessment windows be treated when testing transfers between holders?
in-reply-to: none
supersedes: none
repo-commit: b648cca
sources: `project/WDT.md` 2.2, 3.2, 3.7, 3.10, 5.1; `project/WDT-attribution.md` 2.2, 5.3; `project/briefs/open/561c-gifting-before-death.md`; `project/briefs/open/563c-peak-rate.md`
verified: read-only
confidence: medium
status: new
---

## Answer

The 561c results should be read against a gifting baseline if the intended comparison is the incremental burden caused by death settlement rather than the no-planning case. The next useful quantity is the additional revenue/refund/fund effect as the share of taxpayers who reach death settlement varies, conditional on the gifting baseline. Separately, staggered assessment windows create a possible timing gap: if the calculation only sees each holder's previous and current assessment records, an asset could be moved between people so that no one holds it at their own assessment endpoint. This is not established as a usable avoidance strategy, but the rules currently leave an ambiguity between transaction-level gift treatment and endpoint-only measurement. It deserves an explicit hand-path test before being dismissed as ordinary fraud.

## Evidence

**What the repository says.**

- `project/WDT.md` §2.2: “Each assessment uses the previous assessment record and the current submission to calculate the change in net worth.”
- `project/WDT.md` §3.2: “A gift or inheritance is a rise for the recipient, who is taxed, and, for a gift in life, a fall for the giver, who is refunded under the usual rules.”
- `project/WDT.md` §3.7 says the household elects one assessment window of 1, 2, 3, 5 or 7 years.
- `project/WDT-attribution.md` §5.3 says: “Accepting a share is an ordinary receipt: a rise, taxed. Giving it up is a fall, refunded under the usual rules. Only the last assessment is needed to compare against; no ownership history.”
- The 561c brief says giving in life gets the giver a refund and that the death year is known in advance, making a 100% gift share an upper bound. Its design sweeps gift share but explicitly excludes predicting take-up and gifts to many recipients.
- The 563c brief already asks for the giver's fall under the peak rule, noting that it is refunded at the old rate and may be much larger than under end-point.

**Inference and proposed interpretation.**

1. Rebase the death-settlement comparison on an assumed gift share or gift policy, then vary the proportion of cases that still reach death settlement. Report the incremental receipts, refunds, net receipts, fund path and retirement effects against the gifting baseline. Avoid treating the 561c 100% known-in-advance case as a population forecast.
2. Keep the three assessment rules distinct. Under peak, a genuine gift-related fall is rated at the higher old net-worth rate, so the giver's refund exposure can rise materially. The recipient's rise is assessed on that recipient's own window. This may change the net fiscal effect of gifting, not just the giver's private incentive.
3. For staggered windows, construct a hand-path with holders A, B and C on different windows. Move one asset A→B→C→A around their assessment dates so that it is absent from each holder's submitted balance at the relevant endpoint. Check whether each transfer is still recorded as a gift/receipt, or whether the endpoint comparison sees no change for the intermediate holders. Include variants where the asset ends with a genuinely different owner, where it returns to A, and where each holder has other wealth and different marginal rates.
4. The paper trail is likely available because each genuine transfer must leave one legal holder and enter another. But an auditable transfer record only closes the gap if the WDT requires the record to be reconciled to assessment submissions. Calling the behaviour fraud does not itself specify the reconciliation rule or demonstrate that it is detected.
5. The key distinction is between a genuine gift (legal/economic ownership passes with no equivalent value flowing back) and a temporary nominee/circular transfer where the beneficial owner or control has not genuinely changed. The former is intended and should not be treated as fraud merely because it reduces the giver's net worth; the latter may be fraud under ordinary law, but the attribution/assessment interface needs to make that enforceable.

## What I could not check

I did not inspect the current assessment-record implementation or run any hand-path. I therefore cannot say whether the code already records transfers independently of endpoint balances, whether the encrypted record contains transfer-event data, or whether a staggered-window cycle can actually avoid all recipient-side assessments. The repository text contains both endpoint-comparison language and transaction-level gift language; their interaction needs an explicit ruling.

## Suggested next step

Ask the model agent to add a small hand-path study, independent of the population run: three holders with staggered 1/2/3-year windows, a single asset transferred around assessment dates, and a complete transfer ledger. Assert that every genuine transfer is reconciled once, that the giver's fall and recipient's rise are each attributed to their own assessment window, and that circular transfers cannot make an asset disappear from all assessment records. If the intended rule is strictly endpoint-only, ask the author to decide whether that timing consequence is accepted or whether transfers require event-level reconciliation.
