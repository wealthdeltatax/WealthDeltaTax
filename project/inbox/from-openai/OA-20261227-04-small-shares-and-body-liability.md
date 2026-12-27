---
id: OA-20261227-04
type: discussion
question: How do the author's replies resolve the small-share and maximum-rate-payer objections in the attribution design, and what remains open in 4.3?
in-reply-to: project/WDT-attribution.md §4.1 and §4.3; OA-20261227-03
supersedes: none
repo-commit: 9d97509
sources: project/WDT-attribution.md §§1-4 and project/decisions.md, main at 9d97509; author clarification in conversation, 2026-12-27
verified: read-only
confidence: high
status: new
---

## Answer

The author rejects the proposition that small attribution shares are inherently a defect. If a wealthy person deliberately disperses control and attributed wealth among many individuals, reducing each person's share below the entry threshold is an intended outcome: it spreads power and constrains concentrated, unconstrained compounding without compulsory redistribution or confiscation. The company/body itself is the statutory payer for any unattributed share. It can pay the maximum-rate charge or find people, including existing directors, willing to accept attribution. It may also divide the unattributed share among enough people that each person's attributed wealth remains below the threshold. This is a mechanical incentive to distribute control and wealth, not a requirement for the state to prove hidden ownership. The payer question in 4.3 is therefore answered in principle; the tax base and treatment of falls on an unattributed share remain open.

## Evidence

### 1. Small shares are an intended distributional outcome

The author says a wealthy person may deliberately democratise wealth by splitting attribution among individuals. The fact that each share is below the entry threshold is not, on its own, evidence of nominee ownership or abuse. The relevant design objective is real dispersal of control and wealth, rather than preserving a concentrated body-level attribution simply because it is easier to administer.

For the author's illustrative £100m body and £150,000 threshold, 670 equal shares are approximately £149,254 each (derived: £100,000,000 / 670), assuming the participants have no other attributed wealth. This illustrates how the threshold can make wide dispersal tax-free at entry. It should not be framed as an automatic avoidance finding.

The existing draft says attribution shares and authority shares should usually match, with a large gap a reason to look but not evidence of wrongdoing (§1.6). It also says an attribution stands while the other attributable people agree (§1.2). The user's clarification is consistent with that approach: someone may accept attributed wealth because they support the project but have little interest in daily operations. A statistical divergence between attribution and authority remains a review signal, not a presumption that the arrangement is false.

### 2. The body is liable for the unattributed share

The author clarifies that the body/asset/company is liable for the maximum-rate charge on the unattributed portion. If 40% remains unattributed, the other directors or participants need not prove that they personally own it to contest or settle the body's liability. The body has options:
- pay the maximum-rate charge on the unattributed portion;
- find one or more willing attribution holders, including existing directors;
- distribute the attribution among enough people that each person's attributed wealth remains below the entry threshold.

Taking on a share is already ruled to be an ordinary receipt, taxed as a rise; giving it up is a fall under the usual rules (decision recorded in project/decisions.md, 2026-12-27; main commit 9d97509). Thus the proposed mechanism is symmetrical with other transfers. The tax system need not identify a hidden economic owner. The statutory charge falls on the body while the share remains unattributed; participants can choose to take on the wealth and control.

This resolves the identity of the payer in principle and weakens the earlier legal-challenge concern. The body may still challenge the calculation or legal validity of its own assessment, as any taxpayer may, but it need not claim that a trustee or director is the owner.

### 3. What remains open in 4.3

The author's clarification answers who pays: the body itself is liable for the unattributed share. It does not yet specify the base on which the maximum rate is charged.

WDT is otherwise a tax on changes in net worth. If the maximum rate applies only to positive annual changes in the unattributed share, a body with a large but static stock of unattributed wealth may pay nothing in a period with no increase. That is the unresolved stock-versus-delta issue identified in the author's message. The specification must also say whether a fall in the unattributed share creates any refund or loss symmetry, and if so who receives it and under what cap/floor conditions.

The note does not assume that the maximum rate is a recurring tax on the entire stock, nor that it applies only to annual increases. Either would be a substantive rule not yet supplied by the author.

## What I could not check

- No implementation or model check was run. The current draft marks 4.1 and 4.3 open, and the user's latest clarification is a design instruction in chat, not yet a change to the main specification.
- The precise base for the body's maximum-rate charge remains unspecified: total stock, annual positive delta, or another defined measure.
- Whether an unattributed body's negative delta can reduce prior liabilities or generate refunds remains unspecified.
- How to define and evidence meaningful shared control without turning the review flag for attribution-authority divergence into routine intrusive investigation remains for the full specification.

## Suggested next step

Update the attribution specification to record the author's answer on 4.1 and the body as statutory payer in 4.3, while keeping the tax base and loss treatment explicitly open. The next author ruling needed is whether the maximum-rate charge is intended to apply to the stock of the unattributed share or only to its annual positive change, and how falls are treated.
