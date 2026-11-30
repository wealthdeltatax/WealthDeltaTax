---
id: OA-20261130-05
type: discussion
question: How should taxpayer-elected split cash and SWF-unit refunds be reconciled with the unconditional cash entitlement and existing reserve rules?
in-reply-to: none
supersedes: none
repo-commit: b40474e
sources: model-specs/swf-redesign.md sections 3 to 5 (main, b40474e); author clarification in chat, 2026-11-30
verified: read-only
confidence: high
status: new
---

## Answer

The taxpayer may allocate each refund between cash and SWF units in any proportion, and any cash amount elected is an unconditional sterling payment obligation. Unit settlement can reduce realised cash outflows, but it cannot by itself justify reducing the fund's capacity to meet a full-cash election scenario. For reserve design, the cash election share must therefore be stress-tested up to 100% unless the policy explicitly limits the cash entitlement. This also exposes a design conflict to resolve: the current specification makes S the sole refund-paying reserve and treats an S shortfall as a hard failure, while the unconditional cash promise requires the state to honour cash elections even when S is insufficient.

## Evidence

### Author's clarified design (chat, 2026-11-30)

- Taxpayers can split a refund between cash and units at their discretion.
- Cash is unconditional: if elected, it must be paid.
- Units are issued at a value equal to the sterling refund amount at settlement. The stated guarantee is therefore the conversion value at issue, not a guarantee of the units' future sterling value.
- Units are fully transferable subject to a likely temporary restriction on sale or transfer. If ownership passes immediately, this is more accurately a holding/transfer lock-up than delayed vesting.

### Existing repository rule (read-only; main commit b40474e)

`model-specs/swf-redesign.md`, section 3, says:
> “S is paid out only as refunds.”

It also says:
> “a refund that S cannot pay is a hard failure”

Section 4 says:
> “L is the only reserve that may be drawn to cover revenue lost to cuts already made”

Section 5's annual order begins:
> “refunds from S”

These are cash-reserve rules written for the existing cash-refund treatment. They do not yet specify unit settlement or a cash-election right.

### Implications (inference)

Let R_t be total refund value in year t and alpha_t the taxpayer-elected cash share, where 0 <= alpha_t <= 1.

- Cash outflow: alpha_t * R_t.
- Unit value transferred: (1 - alpha_t) * R_t.
- Units transferred: unit value divided by the SWF unit NAV at settlement.

The fund's realised cash outflow may be materially below R_t in ordinary scenarios. But because alpha_t is taxpayer-controlled and cash is unconditional, a valid stress case is alpha_t = 1, including in a downturn when refunds may be high. A fixed average cash share is not a safe reserve-sizing assumption.

This means the unit option improves expected liquidity, not the maximum contractual cash exposure. If the model records only realised cash elected, it should separately report the maximum cash exposure implied by the unconditional election right.

The existing S-only hard-failure rule cannot be silently retained alongside an unconditional cash promise if S can be exhausted while L or other state resources remain. The author must decide which rule governs:
1. S alone must be sized to cover all possible cash-elected refunds; an S shortfall remains a genuine policy failure.
2. L is an authorised secondary cash-refund backstop when S is insufficient; the failure condition moves to exhaustion of all permitted liquidity.
3. A separate committed liquidity facility or borrowing authority honours cash elections; its cost, limit and repayment rule must be explicit.

Option 1 preserves the current ring-fence most closely but may require a larger S. Options 2 and 3 change the existing reserve/failure architecture. The model should not assume one without an author ruling.

A practical first model can avoid full unit-accounting complexity: calculate the refund liability R_t, apply a scenario-controlled cash election share alpha_t, book alpha_t * R_t as cash outflow, and book the balance as a transfer of SWF NAV units. Track the maximum-cash stress separately. Later work can add unit counts, NAV pricing, ownership dilution/transfer accounting and lock-up mechanics.

## What I could not check

- Whether the author intends the unconditional cash right to be paid immediately or within a defined settlement period.
- Whether cash election is irrevocable once made, or whether taxpayers can change their split before settlement.
- Whether the existing S-only refund rule is intended to remain absolute, or whether L / another facility may backstop cash elections.
- The precise unit legal form, valuation frequency, custody, tax treatment, and treatment of stale or illiquid asset valuations.
- Whether the transfer restriction affects only sale/transfer or also voting, distributions and other beneficial ownership rights.

## Suggested next step

Ask the author to rule the interaction between the unconditional cash right and the S-only hard-failure rule before 207c/208c's reserve mechanics are treated as final. Then add a cash-election axis to the refund treatment: full cash, mixed, and full units, with a downturn-correlated election case and a 100% cash stress. Keep unit valuation and transfer-lock-up mechanics as a later implementation layer unless they affect the accounting identity.
