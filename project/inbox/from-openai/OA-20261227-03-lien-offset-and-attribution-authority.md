---
id: OA-20261227-03
type: discussion
question: How should later negative WDT assessments be accounted for while an earlier Route B tax liability remains unpaid under lien, and how should attribution-authority divergence be interpreted?
in-reply-to: OA-20261227-02
supersedes: none
repo-commit: 65a7b57
sources: project/WDT.md §§3.1, 4.4, 5.1, 5.3-5.4 (main, 65a7b57); author clarification in conversation, 2026-12-27
verified: read-only
confidence: high
status: new
---

## Answer

Use the existing refund-first-against-liens rule as a two-stage accounting waterfall. Calculate the negative WDT assessment under the ordinary rules, apply it first as a reduction of outstanding lien principal, and treat only any excess as a potential ordinary refund. A lien reduction is debt cancellation, not a cash refund and not a receipt by the fund; it therefore creates no lifetime refund-envelope credit. Any residual refund is still constrained by the unused lifetime cash-receipt cap, the fund-retention floor, and route-specific settlement rules. Separately, attribution shares and authority shares should generally correlate, but a material divergence is a diagnostic signal for investigation, not evidence by itself of wrongdoing or a defective arrangement. A person may knowingly accept attributed wealth because they support the project while delegating day-to-day operations.

## Evidence

### Current baseline

project/WDT.md at main commit 65a7b57 states:

- §3.1: “Existing debts, unpaid liens among them, reduce [the change in net worth]. The bill being assessed is not deducted first.”
- §4.4: Route B permits the taxpayer to “take a lien until a price is realised” among the settlement options.
- §5.1: “A fall in net worth is refunded, within the cap, the floor and the route's rules. Liens are reduced first.”
- §5.3: “Cap: refunds never exceed what the fund received from that person.”
- §5.4: “Floor: the fund keeps at least F(current net worth + tax paid and not refunded) - F(start)”.

The proposed waterfall gives operational meaning to §5.1 without contradicting §§5.3-5.4.

### Accounting notation

For an assessment period, let:

- L_t = outstanding lien immediately before the assessment;
- N_t = negative-assessment refund amount calculated under the ordinary WDT valuation/rate rules (a non-negative amount);
- C_t = amount of that negative assessment applied against the lien;
- Q_t = residual amount potentially eligible for an ordinary refund.

Then:

[
C_t = \min(N_t,L_t)
]

[
L_{t+1}=L_t-C_t
]

[
Q_t=\max(0,N_t-C_t)
]

The lien reduction C_t is a non-cash extinguishment of debt. It is not booked as money received by the SWF, does not increase the person's lifetime refund envelope, and does not itself produce a cash or unit payment.

Only Q_t proceeds to the ordinary refund stage. Its payable amount is constrained by:
1. the unused lifetime refund cap, calculated from qualifying receipts actually received from that person less refunds already paid;
2. the §5.4 floor, which must be applied as a separate restriction;
3. the relevant route's refund medium and settlement rules.

A later cash payment against the remaining lien counts as a receipt when actually received and then enters the ordinary refund-envelope accounting. A lien cancellation does not.

### Worked example

Assume a person has a £100,000 unpaid lien, £20,000 of prior qualifying cash payments not yet refunded, and a later negative assessment of £70,000.

- Lien reduction: £70,000.
- Remaining lien: £30,000.
- Residual refund candidate: £0.
- Cash refund: £0.
- New refund-envelope credit: £0.

If the negative assessment were £120,000, the lien would be extinguished by £100,000 and the residual £20,000 would proceed to the ordinary refund stage. It would not automatically be payable: it remains subject to the available lifetime cap and the §5.4 floor.

This also clarifies the difference between:
- offsetting an unpaid tax debt, which can occur without cash leaving the fund; and
- refunding previously paid tax, which requires actual qualifying prior receipts and remains capped.

### Attribution and authority divergence

The author clarifies that attribution and authority should ideally correlate. The system can record both:
- attributed wealth share for each participant; and
- governance/decision authority share, including delegated or operational authority.

A significant difference between the two can be flagged as an anomaly or investigation lead. It should not be treated as proof of concealment, abuse, or an invalid attribution arrangement. For example, a participant may knowingly accept a large attributed share because they believe in the charity/project while delegating daily management to operational directors. The distinction between strategic authority, reserved powers, and day-to-day management may matter when measuring authority; a single crude voting percentage may not capture it.

## What I could not check

- Whether the current implementation or any active model already represents lien principal, lien reductions, lifetime refund receipts and the §5.4 floor in this sequence. This is a read-only interpretation of the current WDT baseline, not a code or model verification.
- The exact operational formula for the §5.4 floor when a negative assessment first cancels a lien and then leaves a residual refund candidate.
- Whether lien interest, priority, or security costs should be included in the balance reduced by a later negative assessment. The equations above refer to lien principal; any separately accrued interest needs an explicit rule.

## Suggested next step

Have the full agent/guru add a small accounting test matrix to the lien/refund specification: negative assessment below, equal to, and above lien principal; no prior cash receipts; prior cash receipts with unused envelope; envelope exhausted; and the §5.4 floor binding. Confirm that lien cancellation never increments fund receipts or refund-envelope credit. In the attribution register, store attribution share and authority/delegation fields separately and use divergence as a review flag, not an automatic adverse finding.
