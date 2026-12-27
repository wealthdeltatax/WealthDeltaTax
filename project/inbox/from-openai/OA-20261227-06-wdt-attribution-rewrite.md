---
id: OA-20261227-06
type: discussion
question: What complete replacement text should supersede the current WDT-attribution draft after the author's 27 December clarifications?
in-reply-to: OA-20261227-01 to -05; author discussion in this chat
supersedes: none
repo-commit: 9d97509
sources: project/WDT-attribution.md §§1-4; project/WDT.md §§2.2, 3.2, 3.5, 3.9, 4.1, 5.1, 5.3-5.4 (main, 9d97509); project/decisions.md, 2026-12-27; CORP ownership-tranche and pass-through treatment; author clarifications in conversation, 2026-12-27
verified: read-only
confidence: high
status: new
---

## Answer

The discussion is now sufficient for a full rewrite. The key correction is that WDT beneficial ownership is not a test of who controls or economically benefits from the underlying asset. It is a statutory WDT interest created by registration, identifying the human holder whose net-worth calculation carries the associated tax and refund consequences. It confers no direct control over the underlying asset, but it does confer control over the holder's own WDT interest, including the right to transfer or subdivide it.

The proposed replacement below incorporates the author's clarifications. It keeps the genuinely unresolved implementation questions open rather than carrying forward questions that the discussion has answered.

## Proposed replacement: `project/WDT-attribution.md`

```markdown
# WDT beneficial ownership: charities, trusts and other controlled wealth

**Draft 2, 27 December 2026.** Companion to `project/WDT.md` §3.9. This document defines WDT beneficial ownership for assets assessed under Routes B and D. It does not replace ordinary property law or the corporate levy arrangements in CORP. Correct by point number.

Marks: **[open]** an implementation detail not yet decided. Nothing here is modelled.

## 1. Purpose and scope

1.1 WDT beneficial ownership identifies the human person or persons whose WDT net-worth calculations carry an asset's value and the associated tax and refund consequences. Its purpose is to place those consequences with identifiable human holders under the WDT's jurisdiction.

1.2 The general WDT attribution definition applies only to assets assessed under Routes B and D. Route A ownership is established through the ownership of the relevant fungible holding. Route C ownership is established for each fungible portion of the declared asset. These routes already have their own ownership mechanics and do not require the general B/D attribution framework.

1.3 Routes A and C can nevertheless contain portions for which no beneficial owner is identified, including unidentified foreign ownership. The corporate levy provides the relevant collection and pass-through mechanism. Its ownership chain follows the identified holders and ends at the last identified owner; the charge applies there rather than requiring the WDT to identify a hypothetical ultimate owner. The detailed treatment belongs in CORP, not here.

1.4 Registration is conditional on entry into WDT assessment. A private business whose owner remains below the personal threshold is not automatically registered as a WDT asset and does not acquire WDT attribution or corporate-levy treatment merely because it exists. When the owner crosses the threshold and the business enters assessment, it is registered as an asset and assigned to one of the four routes for that assessment window.

1.5 WDT beneficial ownership is created by WDT registration. The person lawfully registering the asset initially receives the right to distribute its WDT beneficial ownership. Registration does not create legal title to the underlying asset, nor does it authorise someone to register an asset they have no legal right or authority to register.

## 2. What WDT beneficial ownership means

2.1 A WDT beneficial ownership interest is a registered share of an asset's value for WDT purposes, together with the tax and refund position arising from changes in that share. The holder carries the attributed value in their net worth, not merely the annual change. It therefore contributes to the holder's position on the marginal-rate schedule.

2.2 WDT beneficial ownership does not, by itself, confer direct control over the underlying asset. It gives no management, possession, use, voting, disposal or distribution rights in that asset. Those rights continue to be determined by the asset's existing legal and governance arrangements.

2.3 The WDT holder does, however, control their own WDT beneficial ownership interest. They have a legal claim to the tax and refund position attached to it and may transfer, sell, give away or subdivide it. This is a real, limited form of power, but it is power over the WDT interest, not direct control of the underlying asset.

2.4 The holder carries the financial consequences of the interest. An increase in its attributable value creates the corresponding WDT liability; a decrease gives rise to a refund under the ordinary WDT rules, subject to the applicable cap, floor and route-specific settlement rules. Accepting attribution is therefore a substantive financial responsibility, not a nominal registration.

2.5 A charity's expenditure on its work reduces the wealth it retains. The corresponding reduction in the attributed share is reflected in the holders' WDT positions and treated under the ordinary rules. The holder need not personally receive the charity's expenditure or control its use to carry the WDT consequences of the registered interest.

2.6 A holder may reject beneficial attribution. The rejected portion remains unattributed and is subject to the maximum marginal rate, `τ_m`, under the residual-charge rule. The relevantly interested parties may instead agree and register a different allocation between willing holders. No person has to accept another person's proposed allocation. While a portion remains unattributed, the body is liable for its residual charge.

2.7 Distributing WDT beneficial ownership among many people can reduce each person's attributed wealth, potentially below the entry threshold. This can be a desirable consequence of genuinely dispersing WDT ownership; it is not a required objective, nor is a small share by itself evidence of a sham arrangement. WDT does not require the distribution of WDT interests to mirror the allocation of management or voting rights over the underlying asset.

## 3. Registration, allocation and transfer

3.1 The initial registrant receives the right to allocate the WDT beneficial ownership created by registration. They may retain it or distribute it among other people. The allocation records which human holders carry the corresponding WDT positions.

3.2 Existing property law supplies the legal basis for ownership and shared interests in the underlying asset. Where an asset is jointly or fractionally owned, WDT follows the established legal conventions and instruments for that asset. It does not create a parallel property-law system or prescribe new forms of co-ownership. The WDT interest remains distinct from direct control of the underlying asset.

3.3 A holder may transfer all or part of their WDT beneficial ownership to another person, for consideration or as a gift. The associated WDT position moves with the interest. The transferor's net worth falls by the interest given up and the recipient's rises by the interest received, with both changes recorded at their relevant assessment windows.

3.4 A sale for equivalent value changes the composition of the parties' net worth but need not change either party's total net worth or the aggregate net worth involved. A gift is treated under the ordinary gift rules: a fall for the giver and a rise for the recipient, subject to the usual WDT treatment.

3.5 Once a holder transfers an interest, they have no continuing authority over the transferred portion. The recipient decides whether to retain, transfer or subdivide it. The original registrant cannot control how a recipient subsequently distributes their share.

3.6 Taking on an interest is an ordinary receipt; giving it up is an ordinary fall. The usual WDT assessment, refund cap and other rules apply. No separate ownership-history calculation is required merely because the interest has changed hands.

## 4. Boundary with ordinary law

4.1 Existing law determines who owns the underlying asset and who is legally entitled to register it. WDT relies on those settled property-law arrangements, including the ordinary legal mechanisms for shared ownership and transfers.

4.2 Registering an asset that does not belong to the registrant, or for which they have no authority to register, is fraud. Detection, investigation and prosecution are outside WDT's authority and remain matters for the ordinary legal system.

4.3 Coercing or threatening a WDT holder to prevent them from transferring their interest is likewise a matter for ordinary criminal law and enforcement. WDT is not designed to detect or investigate coercion. It relies on the existing legal system to protect and enforce the rights that registration creates.

4.4 WDT does not add a separate body of rules to align WDT beneficial ownership with management, voting or operational control of the underlying asset. Nor does it attempt to settle broader questions of economic incidence, civil disputes or social ownership. Those may be affected by, or may later make use of, WDT's attribution definitions, but they are not the purpose of this mechanism.

## 5. Liens and refunds

5.1 A later fall in an attributed position reduces an outstanding lien first. Only any excess can proceed as a potential refund under the ordinary rules.

5.2 Cancelling unpaid lien principal is debt cancellation, not a cash receipt by the fund. It does not create or increase lifetime refund-envelope credit. Only qualifying amounts actually received by the fund enter that envelope.

5.3 An unpaid lien is settled when the WDT beneficial ownership holder changes. It is not left behind with the organisation or transferred silently to a new holder.

5.4 **[open]** The procedure for settling liens on partial transfers and on death, incapacity, insolvency or involuntary removal remains to be specified.

## 6. Remaining open points

6.1 **Unattributed B/D portions.** The body is liable for the residual charge at `τ_m`. The precise calculation base and the treatment of negative changes or refunds on an unattributed B/D portion remain to be specified. This is distinct from the corporate levy treatment of unattributed A/C holdings, which is covered in CORP.

6.2 **Registration and transfer procedure.** The administrative record, timing and evidence needed to register the initial allocation and subsequent transfers remain to be specified. These procedures should implement the rights described above without recreating property law inside WDT.

6.3 **Lien handover.** The detailed settlement process for partial transfers and exceptional changes of holder remains open under 5.4.
```

## Evidence

### Current repository baseline

- `project/WDT.md` §3.9 currently says: “whoever can control it carries it in their net worth; a share nobody accepts pays the maximum rate”. The new wording makes clear that the registered WDT interest is distinct from direct control of the asset.
- `project/WDT.md` §3.2 treats a gift as a fall for the giver and a rise for the recipient. The proposed transfer section applies that existing rule to WDT beneficial ownership.
- `project/WDT.md` §3.5 sets the personal threshold; §4.1 assigns an asset to one of four routes at each assessment.
- `project/WDT.md` §§5.1, 5.3 and 5.4 establish lien-first reduction, the lifetime receipt cap and the fund-retention floor. The proposed lien section retains these mechanics.
- `project/decisions.md`, 27 December 2026, records that taking on attribution is an ordinary receipt, giving it up is a fall, an unpaid lien earns no refund credit, and a lien is settled when the holder changes.
- CORP's existing architecture distinguishes identified holders, intermediaries and unattributed ownership, with the charge terminating at the last identified holder. The proposed attribution paper defines the boundary and leaves the detailed pass-through mechanism in CORP.

### Author clarifications in this discussion

The author clarified that:
- The general attribution definition applies only to Routes B and D; A and C use their own ownership mechanics.
- WDT registration creates the WDT beneficial ownership interest and initially gives the registrant the right to distribute it.
- WDT beneficial ownership creates no direct control over the underlying asset, but holders have tax/refund rights and can transfer or subdivide their interests.
- Existing property law already provides the necessary arrangements for shared ownership of buildings and other assets; WDT should follow those conventions.
- Fraudulent registration and coercion are outside WDT's detection and enforcement remit.
- A holder can reject attribution; the rejected portion is subject to `τ_m`, while interested parties can agree a different allocation.
- Dispersal below the threshold can be desirable, but is not itself the purpose of the design.
- The charge on unidentified A/C ownership is handled by the corporate levy and ends at the last identified owner.

## What I could not check

- This is a proposed replacement, not a change to `project/WDT-attribution.md`. The OpenAI agent is restricted to adding new notes on `inbox/openai`; the guru/full agent must decide whether to promote and replace the existing file.
- The exact base and negative-change treatment for an unattributed B/D portion remain open. OA-20261227-05 clarifies the corporate-levy base for A/C; it does not settle this separate B/D residual-charge question.
- The precise lien settlement procedure for partial transfers and exceptional changes of holder remains open.
- No legal research was done on any particular jurisdiction's property, trust or criminal law. This draft relies on the author's stated design premise that the relevant property-law environment is mature enough to provide settled instruments and enforcement.
- Main was read at commit `9d97509`. The `inbox/openai` branch is substantially divergent: 290 commits ahead and 1,675 behind main at the time checked. The note is written to the required branch and should be read/copied as a note, not merged as a branch.

## Suggested next step

Have the guru/full agent review this proposed replacement against the current WDT baseline and CORP, then promote it into `project/WDT-attribution.md`. Keep only the B/D unattributed-charge base and exceptional lien-handover mechanics open; do not reopen the settled scope, registration, transferability, property-law or enforcement boundaries.
