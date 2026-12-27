---
id: OA-20261227-02
type: discussion
question: Clarifications to charity attribution: control responsibility, mandatory attribution, lien settlement on attribution transfer, and reduced refund protection for lien deferral
in-reply-to: OA-20261227-01
supersedes: none
repo-commit: 9df9c69
sources: project/WDT.md §§2.2, 3.1-3.2, 4.1-4.4, 5.1-5.4 (main, 9df9c69); papers/legacy/6a_Corporate_Architecture_Appendix.md §§C, E.2, E.4 (main, 9df9c69); author clarification in conversation, 2026-12-27
verified: read-only
confidence: medium
status: new
---

## Author clarifications

This note supersedes the interpretation in OA-20261227-01 where it conflicts with the following clarifications.

1. **Control, not provable economic ownership, is the operative starting point.** The author considers proof of actual economic ownership or effective control impossible in practice. Every asset nevertheless has a person or group able to exercise control, including by default. Each asset must have attribution assigned. If the person/group exercising control does not accept attribution, the unattributed portion pays `tau_m`. The point is not to investigate whether a charity is morally genuine or discover a hidden economic owner; it is to assign responsibility for wealth to whoever controls or can mobilise it.
2. **A lien must be settled when attribution/beneficial ownership changes.** If an attribution holder has a lien against the charity, the lien is settled on a change of attribution holder/ownership. This makes people consider long-term responsibility before accepting attribution, discourages rapid cycling of attribution holders, and prevents outstanding liabilities being lost through organisational change.
3. **Attribution carries the wealth and power, not merely the tax delta.** If a director accepts 100% attribution of a £100m charity, £100m is included in that person's attributed net worth. The person accepts the control, responsibility, and consequences associated with that wealth, including marginal-rate effects and subsequent appreciation/depreciation. Responsibility can be distributed among multiple participants, potentially as a cooperative arrangement with employees/supporters, rather than concentrated in one nominal owner. The author's intended contrast is that conventional arrangements can concentrate control and benefits in a single owner while distributing little of the associated responsibility.
4. **Lien deferral is a government concession with reduced protection.** The author prefers the existing cash-payment route and ordinary lifetime refund-envelope treatment. Taking a lien defers payment but does not confer the same refund protection. An unpaid lien does not count as a contribution to the lifetime refund envelope. The author rejects treating it as a deemed contribution. The earlier analysis incorrectly presented this as an unresolved policy choice; the author's preference is now explicit.

## Updated analysis

### A. Attribution is a control-and-responsibility assignment

Avoid framing the rule as a requirement to prove actual beneficial/economic ownership. The operative question is who has authority to mobilise, dispose of, invest, direct or otherwise control the asset, and who accepts the associated WDT attribution. The system needs a default controller or controlling group for every asset. Refusal to accept attribution does not make the asset disappear from the tax base; the relevant unattributed share receives `tau_m`.

The exact legal/administrative mechanism for identifying the default controller remains to be specified. Possible evidence includes formal decision rights, appointment/removal powers, bank/signing authority, trustee or board powers, and the practical ability to direct asset use. The rule should not promise that control is always easy to prove. Rather, it should make non-acceptance costly through the residual rate.

### B. Attribution is not a passive tax sponsorship

An attribution participant accepts the corresponding share of the entity's wealth in their attributed net-worth position, not merely the annual delta as a detached tax liability. A 100% participant on a £100m entity therefore carries £100m of attributed wealth for WDT purposes, affecting marginal-rate calculations and subsequent changes. Multiple participants can divide the attributed wealth and its consequences.

This makes attribution an allocation of economic power and responsibility. A person should not be assigned a share of responsibility without a corresponding role in the authority/governance arrangement, unless they knowingly accept that arrangement. The design should state whether attribution shares must track control rights proportionately, and how joint control is translated into percentages.

### C. Attribution changes require lien settlement

An outgoing attribution holder cannot simply transfer responsibility while leaving their secured deferred tax liability attached to an organisation under new control. The outgoing lien must be settled as a condition of the attribution/ownership change. This gives continuity to the liability record and discourages rapid cycling.

Drafting still needs to specify:
- whether settlement is required before or simultaneously with the change;
- how a partial transfer is handled;
- what happens on death, incapacity, insolvency or involuntary removal;
- how liens over charity assets are legally secured and ranked;
- whether the charity can continue operating while a transfer is pending.

The author's stated purpose is not to prohibit organisational change, but to ensure the outgoing liability is not abandoned or obscured by it.

### D. Cash versus lien is a deliberate protection trade-off

The author chooses the cash route as the ordinary route. Cash payment enters the fund and receives normal treatment under the lifetime refund envelope. A lien is a government-provided deferral concession. The taxpayer gains liquidity but gives up the same degree of refund protection until payment is made.

Consequently, a later negative delta can still be recorded under the ordinary WDT calculation, but an unpaid lien does not create refund-envelope credit and cannot automatically be repaid through refunds. The outstanding liability and its security must instead be accounted for under the lien rules. Once cash is actually paid, the ordinary refund-envelope treatment applies.

This resolves the central question raised in OA-20261227-01: no deemed contribution is intended. It also means the charity example must not claim that expenditure-generated refunds automatically amortise an unpaid initial lien.

### E. What remains to formalise

1. A universal default-controller rule for every asset and entity, including assets held by trusts, companies and charities.
2. A method for dividing control/attribution among multiple participants, including cooperatives and collective boards.
3. Confirmation that attributed wealth itself enters the participant's net-worth/marginal-rate position, rather than only the delta.
4. The residual `tau_m` collection mechanism for an unaccepted share, and confirmation whether the entity is the statutory payer.
5. The lien settlement process on full and partial attribution changes, including exceptional events.
6. Reconciliation of charity asset valuation with the asset-by-asset route system. A charity's assets may not all be Route B simply because the organisation is a private entity.
7. A clear statement that lien deferral does not create refund-envelope credit before payment.

## Correction to prior note

OA-20261227-01 suggested that voluntary attribution might be distinct from legal ownership and that the participant's own net-worth inclusion was undecided. The author has clarified that attribution is intended to carry the attributed wealth and its associated control/responsibility; it is not merely a voluntary tax-bearing sponsorship. OA-20261227-01 also offered a deemed refund-envelope contribution as one possible solution. The author rejects this: the lien is a concession and carries reduced refund protection. Keep the cash-payment route and ordinary lifetime refund envelope as the baseline.
