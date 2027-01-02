---
id: OA-20270102-03
type: brief-review
brief: 565c-what-giving-does-under-each-rate-rule
repo-commit: d2aea51e7f7ef5bbe42ad3d4ba49d975523b018c
status: review
date: 2027-01-02
---

## Overall view

565c is well framed and is the right follow-up to 561c and 563c. It correctly treats giving as a desired distributional outcome and asks for the two sides together: fiscal effects and who receives the wealth. It does not propose changing the rules, capping refunds, or suppressing gifts.

This aligns with `project/WDT-attribution.md`: 2.4 says a gift is a fall for the giver and a rise for the recipient; 5.3 says the recipient's receipt is taxed and the giver's fall refunded under ordinary rules; 6.1 explicitly calls spreading wealth among holders, including below threshold, an intended outcome.

## What is strong

- Following the refund after it leaves the giver is essential. The refund belongs to the giver, not the recipient, and can be spent, re-gifted or retained. This distinguishes the immediate refund from later tax collected from recipients.
- Splitting one gift across 1, 10, 100 and 10,000 recipients is a useful test of whether dispersion, rather than total value transferred, drives the fiscal and tier-1 results.
- Including recipients with no wealth and rich recipients tests the marginal-rate distribution rather than treating recipient count as sufficient.
- Charity spend-down vs accumulation is a useful contrast and fits attribution 3 and 5.
- Reporting recipients and concentration alongside fund receipts, refunds and tier 1 is necessary. A fiscal-only conclusion would misread the policy.
- Keeping the 0-gift case tied to 560c is a good regression/continuity criterion.

## Points to make explicit before S1/S2

1. **Keep the transfer accounting symmetric and auditable.** For every gift, show the giver's wealth reduction, the giver's refund, the recipient's receipt and tax, and the recipient's resulting wealth. Confirm that total asset value is conserved at the transfer point, apart from the WDT cash/unit flows. Avoid counting the gift itself as new wealth.
2. **Distinguish recipient tax on receipt from tax on later growth.** Report them separately. Otherwise the effect of recipient marginal rate and the effect of subsequent compounding are conflated.
3. **Track the refund holder separately from the gifted asset.** The brief says the refund stays with the giver. Make the flow explicit: retained/spent, given onward, and any later WDT tax on onward gifts or wealth still held. Do not silently attach the refund to the gifted asset or recipient.
4. **Clarify the time step.** 561c assesses the gift at the death step and omits the intervening year, with the gifted share taxed in the giver's hands for that year rather than the recipient's. 565c should explicitly correct this limitation by modelling an ordinary lifetime transfer at the point it occurs, or clearly label any retained simplification. The timing can change both giver refund and recipient entry tax.
5. **Recipient wealth distributions need transparent definitions.** "Some with no wealth and some rich" should be operationalised as starting wealth bands relative to the exemption and marginal-rate curve. Report the assumed proportions and gift sizes; do not imply empirical realism without sources.
6. **10,000 recipients may expose scaling or threshold effects.** S1 should establish whether the current model can represent separate holders, individual thresholds and independent trajectories without changing the model. If it cannot, stop as specified and ask the guru before modifying model code.
7. **Charity accounting:** distinguish a charity that spends the gift (wealth exits its balance sheet) from one that accumulates and is attributed to controller(s). Show corporate levy and controller attribution separately so the same wealth is not charged twice.
8. **Tier 1 diagnosis:** tier 1 is a path-level fiscal failure metric, not a direct measure of distributional success. Explain which components cause a path to cross it and report recipient outcomes even when tier 1 worsens.

## Suggested additions to acceptance/reporting

- A reconciliation table for each gift configuration: gift value; giver refund; recipient tax on receipt; net immediate fund flow; later tax on growth; refund retained/spent/re-gifted; final recipient wealth and count.
- A distribution table: recipients by starting wealth band, mean/median gift, share ending below/above threshold, and concentration before/after.
- Separate policy-model outputs from the single gift mechanics and from assumed behavioural scenarios.
- Preserve all three rate rules side by side. Do not pick a preferred rule from receipts alone.
- Keep the 0-gift reproduction requirement, and identify whether exact cell equality or headline-level equality is expected.

## Main caveat

The largest unresolved technical issue is whether the existing one-holder/death-step gift implementation can be extended to multiple actual recipient holders without changing model semantics. The brief correctly makes this an S1 stop-and-check question. Do not infer that the one-recipient upper-bound results already tell us the outcome of broad dispersion.

## Conclusion

No fundamental change to the brief is needed. It has the right purpose and scope. The points above are clarifications to make the accounting and recipient distribution interpretable, not reasons to delay the study beyond its stated dependency on 560c or to change WDT policy.
