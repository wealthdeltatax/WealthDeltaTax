---
id: OA-20261225-02
type: discussion
question: How should a crystallised Route B lien enter net worth and subsequent WDT assessments without creating circularity in the assessment that creates it?
in-reply-to: OA-20261225-01-route-b-liens-and-route-d-resets.md
supersedes: none
repo-commit: 20d505e
sources: Chat clarification 2026-12-25; project/briefs/open/500c-deferred-bills-floor-charge-and-route-d.md (Decisions; Design); project/briefs/open/505c-area-rule-against-end-point-rule.md (Decisions)
verified: read-only
confidence: high
status: new
---

# Answer

Use one net-worth rule: **all existing debts reduce net worth, including previously crystallised and unpaid Route B WDT liabilities. A WDT liability created by the current assessment enters net worth only after that assessment has been calculated.** The new lien is not precalculated and subtracted from the same net-worth figure that determines the bill which creates it. From the next assessment onward, it is treated like any other debt.

This removes the need for separate definitions of assessable wealth and economic net worth. It also makes immediate payment and Route B deferral consistent: both reduce the taxpayer's net worth by the amount of the crystallised liability. The difference is whether the reduction is represented by less cash or by an outstanding debt secured against an asset.

# Evidence

## 1. Author's clarification

The author states:

> "liens for payments now would only count towards future wdt assements. they dont get precalculated, then usbstracted from your current networth befotre your networth clacultions apply."

This is the controlling clarification for the accounting sequence.

## 2. Single-rule sequence

For each assessment:

1. Calculate net worth from the taxpayer's current assets and existing liabilities. Include all previously crystallised Route B liens, whether or not they have been paid.
2. Calculate the current WDT liability from that net-worth position and the applicable integrated marginal-rate calculation.
3. Crystallise the new liability. If Route B is used, record the unpaid amount as a lien against the relevant asset.
4. Include that new lien in net worth for every subsequent WDT assessment until it is settled or otherwise extinguished under the applicable rules.

The current assessment cannot reduce its own starting net worth. The liability does not exist until the assessment creates it. This is sequencing, not a second definition of net worth.

## 3. Immediate payment and deferred payment

Suppose a taxpayer has £10m net worth before a £1m WDT assessment.

- **Immediate payment:** the taxpayer pays £1m from cash. Their post-assessment net worth is £9m.
- **Route B deferral:** the taxpayer retains the cash but owes £1m under a crystallised lien. Their post-assessment net worth is also £9m: the retained cash is offset by the £1m liability.

At the next assessment, both taxpayers therefore start from the same net-worth position, assuming all other circumstances are equal. A taxpayer should not obtain a more favourable WDT base merely by deferring payment rather than paying immediately.

When a lien is paid, cash/assets and the liability fall together. Payment settles an existing debt; it does not create a second reduction in net worth. Similarly, a refund applied against a Route B lien reduces the liability first, with any remaining refund paid through the ordinary refund mechanism. The refund-first offset is a settlement rule, not a separate net-worth rule.

## 4. Correction to the previous note

The previous note proposed two measures: an assessment base excluding WDT liens and economic net worth including them. That distinction is unnecessary given the author's sequencing clarification and should be withdrawn.

The cleaner formulation is a single net-worth measure with an assessment-timing rule: **calculate first; create and recognise the new liability second; include it in future calculations.**

This also clarifies the treatment of the pension-gain lien. As a Route B lien against a pension asset, it follows exactly the same rule as any other Route B lien.

# What I could not check

- I did not inspect the current kernel or model state transitions to establish whether existing code already follows this sequence.
- I did not run cases comparing immediate payment with Route B deferral over multiple assessment periods.
- I did not resolve how the threshold floor or any write-off rule should operate when an existing lien reduces net worth below the threshold. Those rules should use the same net-worth measure, but their detailed operation remains to be specified.
- Legal enforceability, priority and insolvency treatment of liens remain unchecked.

# Suggested next step

Revise the Route B accounting section of the relevant brief/specification to use this single rule. Ask the full agent to implement or test a paired multi-period case: identical taxpayers, one paying the crystallised liability immediately and the other using Route B; after recognition of the liability, their net worth and subsequent WDT assessments should match, all else equal. Also test refund-first lien offset and the threshold/write-off rule against that same accounting sequence.
