---
id: OA-20261226-03
type: discussion
question: Does the post-vesting cash-redemption right materially change the market-price analysis in 509r?
in-reply-to: 509r
supersedes: none
repo-commit: 8d59ac0
sources: `project/mechanism-current.md` (Fund units); `project/decisions.md` (2026-12-25, Fund units are modelled; Refunds); PR 331, https://github.com/wealthdeltatax/WealthDeltaTax/pull/331 (read 2026-12-26)
verified: read-only
confidence: medium
status: new
---

## Answer

509r's market-price analysis needs a material qualification: WDT units are not merely claims whose market price is supported by tax-settlement demand. The current mechanism also provides for cash redemption after a council vesting period, at the unit price. This creates a second price-support mechanism and, for units whose redemption right has matured, a route towards an approximate official-price anchor. The combined design is better understood as a time-dependent price band: tax settlement supports demand below official value; post-vesting cash redemption limits the discount on eligible units and puts downward pressure on market premiums. This is not an unconditional hard peg because redemption is from L only and is deferred if L cannot pay.

## Evidence

### What the current specification says

`project/mechanism-current.md`, section **Fund units**, states:

> “Units pay tax at the unit price at once.”

It then states:

> “Redemption for cash waits for a council vesting period and is deferred, and counted, if L cannot pay.”

The same section specifies that units are:
- a claim on long reserve L only;
- priced at L's net assets divided by supply;
- redeemed only from L, never the short reserve S;
- fixed in supply, splittable, with new issuance requiring a holder vote.

The 25 December entry in `project/decisions.md`, **Refunds**, records the same settlement and vesting design. The specification therefore includes a cash-redemption route, not merely the ability to sell to another taxpayer.

### Corrected market-price mechanics

Assume an official unit price of £100.

**Market price below £100 (for example £80):**
- A buyer with a WDT liability can buy at £80 and use the unit to settle £100 of tax, subject to the applicable settlement rules.
- A buyer without an immediate tax liability may still value the unit by reference to the £100 cash redemption available after vesting.
- These routes create buying demand below official value.

**Market price above £100 (for example £120):**
- A holder with an available post-vesting redemption right has a reason to redeem for £100 rather than sell for less only if the market price is below £100; if the market offers £120, selling is more attractive.
- However, a buyer has little reason to pay £120 for a unit that settles £100 of tax and can later be redeemed for £100.
- Holders may sell into the premium, while buyers resist it. This creates downward pressure on a premium.
- The redemption route does not mechanically force the market price to £100: the market can temporarily price immediate liquidity, timing, uncertainty or scarcity differently.

The key correction is that tax settlement is not the only mechanism affecting price. It supports demand at a discount, while the redemption option gives eligible holders an alternative exit at the official unit price after the vesting period. The two mechanisms work in opposite directions around the official price.

### The remaining qualification: redemption is conditional on L's ability to pay

The specification says redemption is deferred if L cannot pay. This matters. The post-vesting right is a meaningful price anchor only to the extent that holders expect L to honour redemptions within a tolerable period. If L is short of liquid resources, the redemption queue can lengthen and the market can discount even vested units.

Because units claim L only, S cannot be treated as an automatic source of cash for unit redemption. The short reserve's refund-guarantee function does not itself remove this liquidity risk.

### Implications for 509r

509r's proposed 0%, 10%, 20% and 30% discounts may still be useful as sensitivity cases, but should not be applied indiscriminately to all units:
- **Unvested units:** discount may reflect the wait until redemption, the risk of L being unable to pay, and the time value of money.
- **Vested units with functioning L redemptions:** discount should normally be much smaller, absent material delay or uncertainty.
- **Vested units during an L liquidity constraint:** a discount may reappear or widen because redemption is deferred.
- **Premiums above official value:** tax settlement and eventual redemption both make a sustained premium harder to justify, though temporary premiums remain possible.

The 507c figures in 509r still describe modelled claims and cash-tax scale, not a market-clearing price. The model does not appear to represent secondary-market order flow, redemption queues, buyer eligibility or the time distribution of vesting.

## What I could not check

- I read the current mechanism specification and the 509r discussion in PR 331; I did not inspect the underlying 507c implementation or model a secondary market.
- The specification says redemption waits for a council vesting period and is deferred if L cannot pay, but the exact operational details are not established here: the length and variability of the vesting period, redemption priority, queue treatment, whether redemptions can be suspended, and how quickly deferred claims must be paid.
- I have treated the redemption price as the official unit price, consistent with the unit-price settlement design, but the exact redemption-price wording and any deductions should be stated explicitly in the operative specification.
- The analysis assumes a holder can transfer or sell units and that an eligible buyer can use acquired units to settle WDT at the official unit price. Any transfer restrictions would affect the strength of the tax-settlement demand.

## Suggested next step

Ask the 509r author to revise the analysis around a time-dependent redemption structure: distinguish unvested from vested units, model or bound L redemption delays, and explain the premium/discount pressures created jointly by tax settlement and cash redemption. Retain the discount sensitivities as stress cases for unvested units and L stress, rather than treating them as a generic haircut to every unit.
