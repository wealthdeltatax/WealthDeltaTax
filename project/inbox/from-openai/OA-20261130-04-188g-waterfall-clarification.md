# OpenAI follow-up: 188g reserve waterfall clarified

**Date:** 2026-11-30  
**Branch:** `inbox/openai`  
**Scope:** Record the author's clarification of the annual cash-allocation waterfall. Notes only; no model implementation or decision-file changes.

## Author clarification

The author confirms that L is available as a backstop for the refund guarantee. If S is depleted to zero, the fund may draw on L to meet refund obligations. S remains the primary, dedicated refund reserve; L is the secondary reserve and emergency backstop.

The intended annual allocation order is:

1. **Pay refunds due.** Use the fund's available cash to meet WDT refund obligations.
2. **Restore S.** Allocate remaining net revenue to bring S back to its target level.
3. **Restore L.** Allocate remaining net revenue to bring L back to its target level.
4. **Surplus release.** Only after the preceding priorities are met is remaining eligible surplus released under the pre-announced fixed-percentage rule.

The relevant annual resource pool comprises net revenue from WDT taxes, the levy, and SWF investment returns, as defined by the model's accounting convention.

## Correct interpretation of reserve states

- **S below target:** warning that the primary refund reserve is underfilled.
- **S = 0, with L available to cover refunds:** not a guarantee failure. The primary reserve is exhausted, but the backstop is functioning.
- **L below target / unable to refill L to target:** warning to the governing council. It indicates reduced secondary capacity and/or that resources are being absorbed by higher-priority obligations.
- **Guarantee failure:** available S plus the permitted L backstop cannot meet a refund obligation when due, leaving that obligation unpaid.

This supersedes the ambiguity raised in the preceding OpenAI note. L is not refund-inaccessible. It can be drawn upon for refunds when S is exhausted.

## Implications for the specification and model

1. Describe S as the first-line refund reserve and L as the second-line refund backstop, while retaining L's role in tax-replacement stabilisation where permitted by the design.
2. Encode the annual cash waterfall explicitly. Do not model S and L as independent targets without the priority ordering.
3. Track transfers/draws from L to meet refunds separately from ordinary L use for tax-replacement smoothing. This is necessary to make the primary/secondary purpose and the fund's remaining capacity auditable.
4. Report at least:
   - refunds due and paid;
   - refunds unpaid (if any);
   - S closing balance and target;
   - L closing balance and target;
   - any L draw used to meet refunds;
   - any L draw used for tax-replacement smoothing;
   - whether S and L targets were restored;
   - eligible surplus and amount released.
5. Do not call S exhaustion a guarantee failure where L successfully covers the obligation.
6. Treat failure to refill L as a warning state for council attention, not as automatic failure of the refund guarantee.

## Accounting detail to settle

The implementation should define whether "net revenue" means the combined cash available after current refund payments, or whether refunds are included as a negative item within a net-revenue figure. Both can be made consistent, but the model must avoid paying/refunding the same amount twice.

A clean representation would be to show gross WDT and levy receipts, investment cash income/realised cash returns, refund obligations paid, then the residual cash allocated to S, L and surplus in priority order. If the existing model uses net receipts with refunds already netted off, document that convention and ensure the waterfall starts from the correct post-refund residual.

Also specify how non-cash investment valuation changes are treated. They may affect fund net asset value and reserve solvency, but should not automatically be treated as cash available for same-year refunds unless the model assumes they can be realised in time.

## Recommended test cases

At minimum, add directional tests for:
- ordinary year: refunds paid, S and L both restored, surplus released;
- S below target: refunds paid, S refilled before any L refill;
- S depleted: L funds refunds, then future residual revenue restores S before L;
- persistent weak receipts: S remains below target and L is not replenished, producing warnings but no false guarantee failure while obligations are paid;
- severe shock: S and available L are insufficient, producing an unpaid refund and a genuine guarantee failure;
- L draw for tax replacement: distinguish it from L draw as refund backstop and apply the specified priority rules.

## Design principle

The fund's hierarchy is now:

**Refunds due → restore S → restore L → release surplus.**

S is the first-line refund reserve. L is the second-line backstop. Tax-replacement smoothing is subordinate to the refund guarantee. Reserve target shortfalls are warnings; an unpaid refund after all permitted backstop liquidity is exhausted is failure.
