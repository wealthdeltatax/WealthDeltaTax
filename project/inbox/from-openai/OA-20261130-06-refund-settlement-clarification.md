---
id: OA-20261130-06
type: discussion
question: How should taxpayer-elected split cash and SWF-unit refunds be reconciled with the unconditional cash entitlement and reserve rules?
in-reply-to: none
supersedes: OA-20261130-05
repo-commit: b40474e
sources: model-specs/swf-redesign.md sections 3 to 5 (main, b40474e); author clarifications in chat, 2026-11-30
verified: read-only
confidence: high
status: new
---

## Answer

The taxpayer may allocate each refund between cash and SWF units in any proportion, and any cash amount elected is an unconditional sterling payment obligation. Unit settlement can reduce realised cash outflows, but it cannot by itself justify reducing the fund's capacity to meet a full-cash election scenario. For reserve design, the cash election share must therefore be stress-tested up to 100%. The author's earlier clarification that L is a second-line refund backstop resolves the key reserve question in principle: S is first line, L can cover cash refunds if S is depleted, and failure occurs only when all permitted liquidity is insufficient and a refund remains unpaid. The current specification does not yet reflect that clarification.

## Evidence

### Author's clarified design (chat, 2026-11-30)

- Taxpayers can split a refund between cash and units at their discretion.
- Cash is unconditional: if elected, it must be paid.
- Units are issued at a value equal to the sterling refund amount at settlement. The stated guarantee is the conversion value at issue, not a guarantee of future sterling value.
- Units are fully transferable subject to a likely temporary restriction on sale or transfer. If ownership passes immediately, this is more accurately a holding/transfer lock-up than delayed vesting.
- Earlier reserve clarification: S is first-line for refunds; L is the second-line backstop for refunds if S is depleted; failure occurs only when all permitted liquidity is insufficient and a refund remains unpaid. Refunds take priority over tax-replacement use of L.

### Existing repository text (read-only; main commit b40474e)

`model-specs/swf-redesign.md`, section 3, says:
> “S is paid out only as refunds.”

It also says:
> “a refund that S cannot pay is a hard failure”

Section 4 says:
> “L is the only reserve that may be drawn to cover revenue lost to cuts already made”

Section 5's annual order begins:
> “refunds from S”

Those statements conflict with the author's earlier clarification that L backstops refunds. The spec needs reconciliation before the code briefs' reserve mechanics are treated as final.

### Implications (inference)

Let R_t be total refund value in year t and alpha_t the taxpayer-elected cash share, where 0 <= alpha_t <= 1.

- Cash outflow: alpha_t * R_t.
- Unit value transferred: (1 - alpha_t) * R_t.
- Units transferred: unit value divided by the SWF unit NAV at settlement.

The fund's realised cash outflow may be materially below R_t in ordinary scenarios. But because alpha_t is taxpayer-controlled and cash is unconditional, a valid stress case is alpha_t = 1, including in a downturn when refunds may be high. A fixed average cash share is not a safe reserve-sizing assumption.

The unit option improves expected liquidity, not the maximum contractual cash exposure. S+L (or any other expressly permitted liquidity source) must be capable of honouring the full-cash stress, unless the author intentionally accepts a defined failure/settlement risk. The reserve model should record actual cash elections while separately reporting the maximum cash exposure. Refunds must have priority over tax-replacement draws from L.

A practical first model can avoid full unit-accounting complexity: calculate total refund value R_t, apply a scenario-controlled cash election share alpha_t, book alpha_t * R_t as cash outflow, and book the balance as a transfer of SWF NAV units. Track the maximum-cash stress separately. Later work can add unit counts, NAV pricing, ownership transfer accounting and lock-up mechanics.

## What I could not check

- Whether the author intends cash to be paid immediately or within a defined settlement period.
- Whether cash election is irrevocable once made, or whether taxpayers can change their split before settlement.
- Whether the transfer restriction affects only sale/transfer or also voting, distributions and other beneficial ownership rights.
- The precise unit legal form, valuation frequency, custody, tax treatment, and treatment of stale or illiquid asset valuations.

## Suggested next step

Reconcile sections 3 to 5 of `model-specs/swf-redesign.md` with the author's established waterfall: refunds first from S, then L as backstop; only after refund obligations are met can L support tax replacement. Add the cash-election share as a scenario axis, including downturn-correlated take-up and a 100% cash stress. Keep unit valuation and transfer-lock-up mechanics as a later implementation layer unless they affect the accounting identity.
