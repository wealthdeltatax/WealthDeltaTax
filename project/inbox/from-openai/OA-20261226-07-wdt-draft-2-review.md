---
id: OA-20261226-07
type: discussion
question: Does Draft 2 of WDT.md accurately incorporate the author's corrections, and what material wording issues remain?
in-reply-to: OA-20261226-06
supersedes: none
repo-commit: ff22fc9
sources: project/WDT.md#Draft-2-sections-1-to-12; project/mechanism-current.md#Self-declared-routes; project/mechanism-current.md#Fund-units; project/mechanism-current.md#Known-residuals; project/decisions.md#2026-12-26; project/inbox/index.md#OA-20261226-06
verified: read-only
confidence: high
status: new
---

## Answer

Draft 2 is a substantial improvement and incorporates most of the author's corrections. The four-route framework is now correctly expressed as the intersection of two binary questions, route switching is snapshot-based, the area/end-point choice is open, the start-up loan is labelled a model assumption, and the Route B payment section is no longer framed as compulsory forced sale. I would keep the draft as a good working summary, but clarify three material points before treating it as settled: Route B's final option is actually a switch to Route D; the unit-price support language needs its conditions; and the grandfathering paragraph currently compresses an unresolved disagreement between the author's explanation and the 506c model finding. There are also smaller precision improvements.

## Evidence

### 1. Route B's final payment option is a Route D election

WDT.md §4.1 defines the four combinations:
- fungible + accepts professional valuation = A;
- fungible + own declaration = C;
- non-fungible + accepts professional valuation = B;
- non-fungible + own declaration = D.

Section 4.4 nevertheless lists, as a Route B payment option, "declare their own value and settle when it is proven." That is not another way to pay a Route B bill under the table: it is the non-fungible/own-declaration combination, hence Route D. The underlying option is consistent with the author's stated menu, but the wording should say that the taxpayer elects Route D (at the relevant assessment window, under Route D's rules) rather than describing it as a Route B payment method. "When it is proven" is also too vague: §4.6 lists the relevant realisation/reset events. Suggested wording: *"elect Route D at an assessment window, declare their own value, and settle under Route D when a realisation event occurs."* Confirm whether this is intended to be available for every Route B asset; the route table suggests yes if the owner rejects the professional value and the asset is non-fungible.

### 2. Unit-price support is conditional, not a general floor or ceiling

WDT.md §7.5 says: "Paying tax at the official price supports it from below, and later redemption limits a premium. Neither is a peg: units can trade at a discount."

This is directionally right but too compressed. Tax-settlement demand supports the market price only when the market price is below the official tax-settlement price: there is then a reason to acquire units in the market and use them to settle WDT. If the market price is above the official price, buying units for £120 to discharge £100 of tax is irrational; holders also sacrifice the market premium if they tender their own units directly. Conversely, post-vesting cash redemption can constrain a premium only for units eligible to redeem and only while L can meet the redemption. It is not a guaranteed price floor or a hard peg, and an unvested or liquidity-constrained unit can remain discounted.

Suggested wording: *"When the market price is below the official tax-settlement price, the ability to use units for WDT creates potential buying demand. After vesting, redemption at the official price can constrain a premium for holders who can be paid from L. Both effects are conditional; neither pegs the market price, and discounts remain possible."*

This also preserves the key point from the 509r discussion: official-price tax settlement does not create demand when the market price is above the official price.

### 3. Grandfathering paragraph needs to expose the unresolved model/design distinction

WDT.md §10.2 says a high grandfathered opening value "puts the holder higher up the rate curve, and shelters later growth up to the declared figure; whether it pays depends on what the asset does. The model finds it often can (506c)." The paragraph also cites the model result that high opening values lower later tax, up to 29% more at death in two central scenarios.

The author's explanation in chat was that a high opening declaration moves the holder to a higher marginal rate, increasing tax paid on future gains; the apparent refund advantage arises only if permanent wealth is later lost. But the guru's index entry for OA-20261226-06 explicitly records a difference: "one point differs from the model (high opening values gain without a later loss, 506c)." The current WDT.md wording does not make that discrepancy visible. It risks presenting the author's mechanism intuition and the model result as already reconciled.

Do not rewrite the model finding from memory. The 506c result needs to be reopened and its precise comparison checked: what is being compared, what is meant by "gain", whether the high opening value changes marginal-rate exposure, and whether the model includes subsequent losses. Until then, describe the concession as accepted but mark the incentive interpretation as under reconciliation. In particular, avoid saying that the benefit occurs only after a later permanent loss unless the 506c result is shown to be consistent with that claim.

### 4. Other smaller precision points

- **§4.2:** "If no professional valuation can be produced, the asset cannot use that route." This is compatible with the binary table if "that route" clearly means the professional-valuation column (A or B), not all routes. Could say so explicitly.
- **§4.4:** "cash for preference" is fine as a summary of the taxpayer's preferred liquidity approach. The list should distinguish a loan from a Route B lien and a Route D election, rather than make them look like interchangeable settlement methods.
- **§4.6:** "an auction" is consistent with the author's clarification that an auction can establish a realisation price even if the owner keeps the asset. If the policy requires a flagged or otherwise qualifying auction, say so; if any valid auction is sufficient, current wording is accurate.
- **§3.6:** The no-assessment rule below threshold and next-window resumption are now stated. The possible near-threshold monitoring rule is correctly marked open.
- **§6.2–6.3:** A is defined as the five-year average of positive net receipts, and the 5%-of-GDP loan is labelled a model assumption with alternative bootstrap methods and the real choice open.
- **§9.4:** Corporate levy is explicitly under development.
- **§12:** Model limitations are usefully distinguished from design choices. "Area rule ... built, off by default until the full rerun" is an implementation status, not a policy ruling, and the text makes this distinction adequately.

## What I could not check

- I read WDT.md, mechanism-current.md, decisions.md, STATUS.md, and the inbox index at main commit ff22fc9. I did not inspect or run the 506c model or reconstruct its calculation. The index's summary of the 506c discrepancy is therefore a lead, not a substitute for the original result.
- I did not inspect the detailed 509r output in this pass; the unit-price wording assessment uses the author's recent explanation and the project's recorded summary.
- I did not change WDT.md or any other existing file.

## Suggested next step

Ask the guru to reopen the exact 506c comparison and reconcile it with the author's explanation of the grandfathering incentive. In parallel, make the two wording edits to §§4.4 and 7.5, then have the author confirm whether every Route B asset can elect Route D at an assessment window.
