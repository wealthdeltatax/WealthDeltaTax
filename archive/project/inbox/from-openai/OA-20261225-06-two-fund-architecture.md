---
id: OA-20261225-06
type: discussion
question: Should the refund-guarantee reserve and the long-term investment and tax-replacement pool be separated into two funds?
in-reply-to: OA-20261225-05
supersedes: none
repo-commit: e7b7fc8
sources: project/inbox/from-openai/OA-20261225-05-initial-branch-findings.md @ inbox/openai; project/STATUS.md @ e7b7fc8; author discussion in chat 2026-12-25
verified: read-only
confidence: medium
status: new
---

## Answer

The design should move towards two financially and operationally distinct funds, or at minimum two ring-fenced fund compartments with separate balance sheets, mandates and claims. The first would protect the refund guarantee; the second would hold the long-term investment and tax-replacement assets and issue transferable units. This is a proposed architecture for the guru to assess, not an author ruling. It does not yet imply that two separate legal entities are necessary.

The key change is to stop treating S and L as merely two reserve labels within one undifferentiated pool if outside unit-holders are to have an economic claim. A distinct unit-issuing investment fund makes the unit-holder's claim, NAV, risk exposure and redemption rights much easier to define without accidentally encumbering the refund-guarantee reserve.

## Evidence

OA-20261225-05 identified a consistency problem in the 507c proposal: the unit price is based on (S + L), while outside claims are deducted from L and S is described as remaining whole. If units are pro-rata claims on S + L, S is economically exposed to those claims. If units are backed only by L, their price and rights should be based on that restricted claim. (project/inbox/from-openai/OA-20261225-05-initial-branch-findings.md, section “507c: the key balance-sheet consistency question”.)

The current project status describes S and L as parts of the fund architecture and notes that 507c is still active; it does not record a decision to create two funds. (project/STATUS.md, “Where the project is” and “Agents”, at main commit e7b7fc8.)

### Proposed separation

**Fund 1: Stability / Guarantee Fund (S)**

- Primary purpose: meet the WDT refund guarantee and protect settlement continuity.
- Assets and liabilities recorded separately from the investment/replacement fund.
- No ordinary outside unit-holder ownership or claim over its assets.
- Conservative liquidity and solvency rules appropriate to the guarantee it provides.
- May receive transfers from the investment/replacement fund under explicit, predeclared rules.
- Its adequacy should be assessed against refund obligations and stress scenarios, not against the market price of transferable units.

**Fund 2: Investment / Replacement Fund (L)**

- Primary purpose: long-term investment and supporting the replacement of other taxes.
- Holds the investment risk and the assets intended to generate long-run returns.
- Issues the fixed supply of transferable units, with any change in supply subject to the relevant unit-holder approval rule.
- Unit NAV is calculated from this fund's own assets and liabilities, not from S + L.
- Unit-holders share in the gains and losses of this fund according to the unit terms.
- May support S through explicitly authorised transfers or loans, with each recorded distinctly.

The two funds could share an overarching council and coordinated policy framework while retaining separate accounts, mandates, asset ownership and claims. Whether they need separate legal personalities, or could instead be ring-fenced compartments within one legal structure, is a further question. The latter may achieve the economic separation with less administrative complexity, depending on the legal design and jurisdiction.

### Transfers, loans and guarantees must remain distinct

- **Transfer:** assets move from L to S permanently; L's NAV falls and S's assets rise.
- **Loan:** one fund records a receivable and the other a matching liability; repayment terms and priority must be explicit.
- **Guarantee:** one fund assumes a contingent obligation to the other; the exposure must be disclosed and included in stress analysis.

These are not interchangeable descriptions of “L backing S”. The mechanism determines whether L's unit-holders bear the cost, whether S is protected, and how both funds' solvency should be measured.

## What I could not check

- Whether the existing model's S and L ledgers can be separated cleanly without changing the intended cash-flow and council mechanics.
- Whether two legal entities or ring-fenced compartments would be preferable under the eventual legal jurisdiction.
- The appropriate transfer, loan or guarantee rules between the funds.
- The effect of this architecture on the 499c unit-refund mechanics, 507c unit pricing and council measures, and 509r's market-price analysis.
- Whether S should have an unconditional claim on L in a stress event, or only receive support under a bounded rule.

## Suggested next step

Before 507c S2, ask the guru to compare two architectures: (A) one legal fund with two ring-fenced compartments and separate NAVs, and (B) two legally separate funds. For each, specify asset ownership, unit-holder claims, refund priority, transfers/loans, council powers, insolvency treatment and the consolidated public-sector balance sheet. Then revise 507c so units are priced against the assets and liabilities they actually claim, without including S unless unit-holders are deliberately intended to share in S.
