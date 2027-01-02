---
id: OA-20270102-05
type: discussion
question: What happens if a taxpayer declares an ordinary rock as a Route D asset worth £1 billion?
in-reply-to: none
supersedes: none
repo-commit: 3a4e70e
sources: project/WDT.md headings 3.1, 4.1-4.8, 5.1-5.4; project/WDT-auctions.md headings 2-3; https://www.gov.uk/guidance/shares-and-assets-valuations-for-tax (read 2027-01-02); https://www.rics.org/content/dam/ricsglobal/documents/standards/red_book_uk_supplement_rics.pdf (read 2027-01-02)
verified: read-only
confidence: high
status: new
---

## Answer

A £1 billion declaration does not, by itself, create a £1 billion tax bill or make the rock worth £1 billion. It establishes a Route D basis, subject to the unusually strict opening-declaration check. If the check produces a corrective auction, the market test can replace the declared basis; if it does not, the inflated basis may remain in place and shelter subsequent appreciation until a realisation, reset or death forces the Route D calculation. The key residual risk is therefore not an immediate windfall, but a false high basis that passes the entry screen and is never corrected.

For an ordinary rock with no exceptional provenance or market, the likely path is a large discrepancy at entry. The first Valuation Body seals an estimate. If it differs from the declaration beyond the opening margin (1σ), two more bodies estimate independently, blind to the declaration and the earlier estimates. If both also differ beyond the margin in the same direction, a corrective auction is called. The auction's starting figure is £1bn but is not a reserve: bids can be lower, zero or negative. The owner cannot bid. One bid is enough; no bid sets the price at zero. The owner may keep the rock at the winning price or sell it. A corrective auction that raises the value creates tax due; one that lowers it gives no refund, but resets the basis down.

If all three estimates fail to corroborate the discrepancy, no auction is called. The £1bn figure can stand as the basis. Route D does not revalue the rock each assessment window and a bill arises when a price is realised: sale, auction, soft/hard reset or death. If the rock later sells for £100,000, the difference is a fall from the declared basis, not a £100,000 gain; no tax arises on that movement. If it later rises in value but remains below the overstated basis, that appreciation can remain untaxed under the Route D basis until the basis is reset or exceeded. This is the substantive exploit to test.

This does not mean the owner can simply write £1bn beside any object and bank the figure. Entry scrutiny is specifically tighter, three blind estimates are intended to prevent anchoring, and the auction tests the price with third-party bids. But those protections depend on the estimates being capable of identifying the outlier and on an auction attracting credible bidders. The three-body process does not eliminate correlated error, collusion or a case where the asset has too little market evidence to estimate well. The model's own 545r research says no direct evidence was found for correlations between independent valuer errors, and no evidence was found for several chattel categories; this limits confidence in the assumed independence, not proof that the check fails.

## Evidence

- project/WDT.md, 4.6: “A bill arises when a price is realised: a sale, an auction (even if the owner keeps the asset), a soft or hard reset, or death.” It also says Route D needs no valuation each window.
- project/WDT.md, 4.7: the opening declaration “gets closer scrutiny and a lower margin”; the entry margin is 1σ, later margin 2σ; two further bodies estimate blind; an auction is called only if both also differ by the margin in the same direction.
- project/WDT.md, 4.7 and project/WDT-auctions.md, 2.3, 3.1-3.5: auction bids may be below the declaration, zero or negative; the highest bid sets the basis; no bid means zero; owner may keep or sell; owner cannot bid.
- project/WDT.md, 4.7: corrective auction rise is taxed; a fall is not refunded but lowers the basis.
- results/545r-valuer-error/report.md, sections 2 and 3: “No study found reports the correlation of errors between independent valuers of the same asset”; for chattels other than art, no usable valuation-error source was found. This is an evidence gap, not a measured correlation.
- HMRC's Shares and Assets Valuations page describes a specialist team that checks values declared by taxpayers; RICS UK valuation guidance describes selecting the appropriate method for the market in which the asset trades. These are contextual precedents, not WDT rules.

## What I could not check

I did not run the model or inspect the Route D declaration code. The exact probability that a £1bn rock declaration survives the entry screen is not available from the repository material read here. Nor is there a demonstrated model case for an asset with no meaningful market or comparable sales. I have not assumed the three bodies' errors are independent.

## Suggested next step

Ask a full agent to add a pathological entry-declaration case to the Route D study: an asset with negligible actual market value declared at £1bn, then test (a) three-body entry screening and auction outcomes, (b) no-bid/zero-price treatment, and (c) how much subsequent appreciation can be sheltered if the declaration passes. Report the probability of acceptance and the tax/revenue difference against an honest declaration, across the existing error-correlation sensitivities. The author should decide whether a declaration that cannot be supported by market evidence needs a separate admissibility rule, rather than silently assuming the valuation bodies can estimate every object.