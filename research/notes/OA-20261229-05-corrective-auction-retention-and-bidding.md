---
id: OA-20261229-05
type: discussion
question: Can a corrective auction preserve the owner's right to retain an asset while attracting credible binding bids and producing useful valuation evidence?
in-reply-to: none
supersedes: none
repo-commit: ab0dc2e
sources: project/WDT.md §4.7 (main, ab0dc2e, read 2026-12-29); author's statements in the 2026-12-29 conversation
verified: read-only
confidence: medium
status: new
---

## Answer

The owner's right to retain the asset should be treated as a fundamental property-right constraint, not removed merely to make the auction resemble a conventional sale. The auction's purpose is to obtain a credible market signal and reset the valuation basis, not to guarantee a transfer of ownership. The proposed design is potentially coherent if bids are free to submit, legally binding if the owner elects to sell, and backed by proportionate evidence that the bidder can complete.

The key correction to the earlier analysis is that the owner's ability to sell after an excessively high bid does not simply make the bidder's offer a costless expression of interest. If the owner accepts, the bidder is committed to buy at the offered price. The bidder risks overpaying for an asset that may be difficult to resell profitably, and may face a later corrective auction if the purchase price proves to be a statistical outlier. This is a material deterrent to reckless overbidding.

## Evidence

### Existing WDT rules and proposed extension

The current text already establishes several relevant elements. Section 4.7 says third parties bid; a bid below the declared value is valid; the owner may keep the asset at the new lower figure or take the sale; and there is no refund either way. It also says the auction price settles the value, and an auction with no bid means the asset is worth nothing. The existing text does not expressly extend the owner's retain-or-sell choice to every winning bid, including bids above the declaration. That is the principal proposed clarification from this discussion.

The author proposes that:
- Anyone within WDT jurisdiction may bid.
- The highest valid bid establishes the new basis, whether above or below the starting declaration.
- The owner chooses whether to retain the asset at that basis or sell it to the winning bidder at the bid price.
- A bidder must demonstrate sufficient capacity to complete.
- Bidding should have no buyer fees or unnecessary financial friction, to maximise the pool of people willing to investigate and bid.
- Bids should be legally binding. A bidder should not be able to submit an offer they could never finance without consequences.

These are proposals discussed here, not yet recorded as formal changes to WDT.md.

### Why the owner's retention right matters

The author considers the retention right necessary to prevent corrective auctions from becoming a mechanism for forced confiscation. The auction should not compel an owner to surrender an asset merely because a third party has made an offer.

The earlier concern was that the owner's right to retain might create a free option that discourages bidding: the bidder is committed, while the owner can choose whether to sell after seeing the bid. The author argues that this risk should be weighed against the fact that bidding is free to enter and offers a potential acquisition opportunity. For a bidder whose offer is not accepted, the direct cost is principally time and research, not a bid fee or deposit. Free participation may therefore attract additional people and new information, especially for assets with extreme declared values.

The bidder's commitment is nevertheless real. If the owner elects to sell, the bidder must complete. An excessively high bid can therefore expose the bidder to:
- Paying more than the asset can readily be resold for;
- Difficulty disposing of the asset at a profit; and
- A subsequent corrective auction if the acquired asset's purchase price proves to be a statistical outlier.

This reverses the earlier suggestion that the owner alone bears the downside of an excessively high bid. The bidder's exposure is a reason to expect some restraint in bidding. The author considers a reduction in excessively high bids desirable, particularly where those bids could have adverse consequences for the owner if the owner retains the asset.

### Participation and information

The author expects public information to attract interest, particularly in extreme cases. Potential bidders would be able to see the declared value and the valuation information supplied by the three Valuation Bodies. A challenged asset may therefore attract new observers who see an opportunity to acquire an undervalued asset or test an apparently extreme declaration.

The author raises an alternative disclosure approach: perhaps the auction notice need only acknowledge that the valuation is at least two standard deviations from the declared value, without publishing the exact estimates. This may reduce direct anchoring on the individual estimates. However, the author notes that the underlying values or thresholds may be back-calculated from the published rules and other available information. Secrecy should not be assumed to work.

A possible design choice is therefore whether to publish:
1. The fact and nature of the discrepancy, including the applicable statistical threshold; or
2. The exact three estimates as well.

The trade-off is between giving bidders enough information to investigate the asset and preserving some independent price discovery. Publishing estimates may anchor bids around the Valuation Bodies' figures. Withholding them may be ineffective if bidders can reconstruct them.

### Owner's position after correction

The author rejects the idea that an increased assessed value necessarily leaves the owner worse off in economic terms. WDT taxes changes in net worth. An increase in the asset's assessed value is therefore treated as an increase in the owner's net worth, with the corresponding tax liability. The owner retains meaningful choices:
- Sell the asset and receive the sale proceeds. If the asset was initially underdeclared, the sale may still produce a substantial gain after the additional tax liability.
- Retain the asset at the new basis and pay the resulting liability.
- Use available liquidity or borrow against the asset to meet the liability.

The author also argues that the owner has had opportunities before corrective auction to avoid reaching this position, including making an honest declaration and using the system's available declaration or reset mechanisms. Research discussed by the author suggests that the potential loss from underdeclaration may be up to around 5% of asset value over 30 years in the scenarios examined. This figure is reported here as the author's description of existing research, not independently checked in this note; it should not be presented as a general or guaranteed outcome.

The distinction remains that a retained asset has no sale proceeds to fund the liability. Borrowing and other liquidity options may be available, but are not costless. The design question is therefore not whether the owner can avoid every cash-flow difficulty, but whether the owner retains meaningful choices and whether WDT's liquidity arrangements are adequate.

### Manipulation and ordinary law

The author considers it possible for a bidder to impose an artificial valuation increase on an owner by making an extreme offer. The bidder's binding commitment and potential acquisition exposure make this costly to the bidder. The author also points out that fraud, coercion and harassment remain illegal and should be addressed under ordinary law, rather than by inventing a separate WDT criminal-law framework.

This does not settle every case of strategic but lawful bidding. The auction design still needs to distinguish:
- A genuine but ultimately unsuccessful bid;
- An excessively high bid made with the genuine capacity and willingness to complete;
- A bid made without a genuine intention or capacity to complete; and
- Conduct already covered by ordinary laws against fraud, coercion or harassment.

The proposed capacity check should establish ability to perform, not create a wealth/status threshold or a substantial upfront participation cost. The consequences of failing to complete after the owner elects to sell need to be meaningful and specified.

### Points left open

- Whether the owner's retain-or-sell choice should expressly apply to every winning bid, above or below the declaration.
- Whether bids are open or sealed, and whether other bids are visible during the process.
- Whether the auction notice publishes the three estimates, only the discrepancy/threshold, or some intermediate disclosure.
- What evidence of capacity is proportionate, and what consequences follow from failure to complete.
- How to handle lawful strategic bids that are genuine and financeable but may create an unusually high valuation for an owner who retains the asset.
- How often owners retain assets after high bids, and how much the retention option affects bidder participation and bid shading. The author considers these empirical questions that can only be answered reliably through implementation data.

## What I could not check

- I did not review the underlying model outputs or source work behind the author's description of a potential loss of up to around 5% of asset value over 30 years.
- I did not conduct external auction-theory research or test the proposed mechanism mathematically.
- I did not establish the legal treatment of binding contingent offers, completion failure, or the interaction with existing UK property and contract law.
- I did not assess whether the current WDT tax calculation creates any particular liquidity or solvency problem in a worked high-bid case.

## Suggested next step

Ask the full agent or guru to turn the proposals into a short auction-mechanics design brief. It should compare open and sealed bidding, specify the binding-offer and seller-election sequence, set proportionate capacity and default rules, and test bidder participation and bid shading under the owner's unconditional right to retain the asset. Keep the retention right as a fixed constraint rather than treating forced sale as an available solution.
