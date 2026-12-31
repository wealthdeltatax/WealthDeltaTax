---
id: 553r
brief: project/briefs/open/553r-evidence-on-the-auction-rules.md
question: What does published evidence say about the weak points of the ruled auction design?
repo-commit: dd5e1f05
status: current
---

# 553r: evidence on the auction rules

## Answer

No study found tests this design or one close to it. The evidence bears most on three things: the owner keeping the asset at the best bid (3.2) is likely to thin bidding; open bidding (2.2) is the weaker format where bidders are few or hesitant; and a ban alone (4.1) is a weak answer to a bidder with little to lose. Findings only; no rule is changed.

All reads 2026-12-30, by WebFetch, so **verified-by-reader** (research guide, rule 6), not checked against a file. Several were stored copies or part of a long document. "Transfer" lines are the agent's judgement, not the source's.

## 1. Does the right to keep the asset deter or shade bids?

| Finding | Quote and locator | Source |
|---|---|---|
| A right to match the best bid is inefficient and, with correlated values, worsens other bidders' winner's curse (theory) | "the presence of a special buyer exacerbates the winner's curse on regular buyers" (abstract) | [S1] |
| German farmland auctions, 2007 to 2018: tenants' right of first refusal went with fewer bidders and lower prices (matching study) | "RFR-related reductions in the number of bidders and prices" (abstract, p. 302) | [S2] |
| The holder and seller can gain jointly at the third party's expense | "by reducing the third party's profit" (abstract) | [S3] |
| Against: in some first-price and clock settings rivals bid harder and joint surplus rises (theory, working paper) | "the expected joint surplus of the buyer and the preferred supplier is higher" (Prop. 4) | [S4] |
| A seller's undisclosed power to refuse (secret reserve), eBay field experiment on cards | "reducing the probability of the auction resulting in a sale" (abstract) | [S5] |

**Transfer: direction partly, size not at all.** A first-refusal holder pays the matched price; the WDT owner pays no price, only tax on the new basis. The owner sells when the bid is above what the asset is worth to them net of tax, so a winning bidder tends to get the asset when they have overbid. That is the agent's reasoning from [S1]'s winner's curse, not a finding. It cuts the other way for OA-20261229-05's point that exposure to having to buy restrains excessive bids: it does, and it also gives a serious bidder reason to shade or stay away. **No evidence found** on auctions where the owner may keep the asset without paying.

## 2. Self-assessed values with third-party purchase (Harberger)

| Finding | Quote and locator | Source |
|---|---|---|
| The proposal: owners declare, pay tax on the figure and must sell to anyone at it | "buyers can force sales" (p. 4 of the 2016 draft read) | [S6]; `Harberger1965` (recalled, not read) |
| Its own proponents leave performance open | "only empirical evidence can resolve questions about whether our system would work well or poorly" (p. 11 of the draft) | [S6] |
| Restraining over- and under-statement together is much harder than one alone | "It is far more difficult to get systems that can put effective constraints on both sides of the market" | [S7] |
| Taiwan 1954 to 1977: most landowners declared below market value, because purchase was far less likely than the tax was heavy | "condemnation probabilities were much lower than the property tax rates" (abstract) | [S8] |

**How WDT differs.** No forced sale, the declared figure is not the price, and a bill comes from a change in value, not a yearly levy on the figure. So the Harberger incentive result does not carry over. [S8] transfers to declarations, not to bidding: a self-declared figure is disciplined only by how likely and how costly a check is (compare `WDT.md` 10.1 and 543c).

## 3. Strategic and rival bidding

- Bidders who dislike a rival's gain bid more aggressively, in theory and as an account of laboratory overbidding: "bidders bid more aggressively when they have spiteful incentives" ([S9], section 5).
- Ascending auctions can help bidders collude: "offering a mechanism for punishing rivals" ([S10], p. 171, page inferred).

**Transfer.** Bears on 2.1 (connected people may bid) and 3.3 (a rival's high bid stands). The bidder's check on spite is having to complete if the owner sells. The check is weak where the bidder can be fairly sure the owner will not sell (a controlling stake, a family asset): the rival then raises the owner's bill at little risk. That is reasoning. Connected bidders can also set a low price; one bid is enough (3.1). **No evidence found** on rival bidding to raise a tax bill.

## 4. Negative prices for liabilities

- Where a party can escape a liability through bankruptcy, firms with little to lose take on risk. Texas oil and gas: a bond requirement that limited this "substantially improved environmental outcomes and reduced production" among small firms ([S11], abstract). The study is about drilling under insurance rules, **not** about auctions.
- **No evidence found** on open auctions that settle a negative price with no check on the bidder. The search for negative-bid evidence returned bank-resolution and troubled-asset auction titles, not opened.

**Transfer (mechanism only).** Under 2.5 and 3.5 a shell with no means can bid below zero, be paid to take the asset and fail on the liability; 3.6 leaves that to ordinary law.

**A point in the rule itself, not from the literature.** Under 3.5 an owner who **keeps** an asset at a negative price also pays the amount to the bidder, who then gives nothing for it. With a positive bid, keeping costs only tax. A negative bid is therefore a claim on the owner unless a higher bid displaces it, and the only protection is that someone turns up (3.5, second sentence). With thin bidding (section 1) that is the weakest place in the draft. The author should confirm the payment on keeping is intended.

## 5. Completion failure and bidding bans

| Finding | Quote and locator | Source |
|---|---|---|
| Where default is cheap and borrowing dear enough to meet, the most budget-constrained bidder can outbid others and then default (theory, first-price; related to the US C-block spectrum auction) | "When the borrowing rate is above a threshold, high-budget bidders win, and the likelihood of bankruptcy is low." (abstract) | [S12] |
| Chinese art auctions: many winning lots unpaid (trade report) | "less than half of the lots sold were actually paid for by bidders" | [S13] |
| Major auction houses use deposits for high-value lots; suing small defaulters is often not worth it (press) | paraphrase; Christie's required a $100m deposit for the Salvator Mundi paddle | [S14] |

**Transfer.** [S12] is the reason to doubt 2.4, 2.5 and 4.1 together: free entry and limited liability favour the bidder who loses least by defaulting, and a one-year ban costs a one-off entity nothing. [S13] and [S14] are market reports, not tests of any remedy. **No evidence found** on whether bidding bans reduce default or how often they are evaded.

## 6. Open against sealed bids

| Finding | Quote and locator | Source |
|---|---|---|
| In an ascending auction the strongest bidder is expected to win, so others may not enter | "may not do so if they have even modest costs of bidding" ([S10], p. 172, page inferred) | [S10] |
| US timber: sealed bids drew more small bidders and could raise revenue | "sealed bid auctions attract more small bidders" (abstract) | [S15] |
| An extra bidder is worth more than the seller's best bargaining or reserve (standard assumptions) | "public auction is always preferable" (working paper) | [S16] |

**Transfer: fair to the logic, weak to the asset.** Timber tracts are repeated sales to trade buyers, not single unusual assets. [S16] supports 2.3 (no minimum) and 2.1 (anyone may bid): draw bidders rather than protect a price. It does not say one bid is a price. **No study found** comparing the formats for single unusual assets with an owner's right to keep.

Also **no evidence** for 3.4 (no bid means worth nothing). Sections 1 and 6 give reasons a bidder may stay away from an asset that has value.

## Points in WDT-auctions.md the evidence puts in doubt

| Point | Doubt | Strength |
|---|---|---|
| 3.2 with 1.1 | Keeping at the best bid is likely to thin and shade bidding, against "the truest value" | Moderate: theory and one field study of a related right; [S4] points the other way in some settings |
| 2.2 | Open bidding may deter weaker entrants and ease collusion | Moderate, from other markets |
| 3.1 with 3.3 | One bid is enough: a lone connected or rival bid sets the basis | Weak: theory and reasoning |
| 3.4 | No bid need not mean no value | Weak: inference from entry deterrence |
| 3.5, 2.5 | Keeper pays a negative bidder for nothing; a shell can take a liability and fail | 3.5: reading of the rule, no literature. Shell: mechanism from a related field |
| 4.1, 2.4, 2.8 | A ban alone does not bite on a bidder with little to lose | Moderate: theory; no evidence on bans |

## Limits of this search

One web search engine, one to three queries a question, first results only; no database search or citation chasing. No scope template was put to the author (the brief was taken as the scope, as in 535r). "No evidence found" means this search found none.

## Sources

Proposed for `references.bib`, **not added**: the research rules need the author's confirmation. `Harberger1965` is already there.

- [S1] Bikhchandani, Lippman and Reade (2005), "On the right-of-first-refusal", *B.E. Journal of Theoretical Economics* 5(1). doi:10.2202/1534-5963.1194. <https://econpapers.repec.org/RePEc:bpj:bejtec:v:advances.5:y:2005:i:1:n:4>
- [S2] Isenhardt, Seifert and Hüttel (2023), "Tenant favoritism and right of first refusals in farmland auctions", *Land Economics* 99(2), 302-324. <https://muse.jhu.edu/article/884870>
- [S3] Choi (2009), "A rent extraction theory of right of first refusal", *Journal of Industrial Economics* 57(2), 252-262. doi:10.1111/j.1467-6451.2009.00377.x. <https://ideas.repec.org/a/bla/jindec/v57y2009i2p252-262.html>
- [S4] Burguet and Perry (2008), "Preferred suppliers in auction markets", working paper. <https://core.ac.uk/download/13283887.pdf>
- [S5] Katkar and Reiley (2006), "Public versus secret reserve prices in eBay auctions", read as NBER WP 8183 (2001). <https://www.nber.org/papers/w8183>
- [S6] Posner and Weyl (2017), "Property is only another name for monopoly", *Journal of Legal Analysis* 9(1), 51-123. doi:10.1093/jla/lax001. Quotes are from the 2016 draft <https://www.law.nyu.edu/sites/default/files/upload_documents/Property%20Monopoly.pdf>; check against the published text before citing a page. Not the same work as `PosnerWeyl2018`.
- [S7] Epstein (2017), "The use and limits of self-valuation systems", *University of Chicago Law Review Online*. <https://lawreview.uchicago.edu/online-archive/use-and-limits-self-valuation-systems>
- [S8] Chang (2012), "Self-assessment of takings compensation: an empirical study", *Journal of Law, Economics, and Organization* 28(2), 265-285. doi:10.1093/jleo/ewq013. <https://ideas.repec.org/a/oup/jleorg/v28yi2p265-285.html>
- [S9] Morgan, Steiglitz and Reis (2003), "The spite motive and equilibrium behavior in auctions", *Contributions to Economic Analysis and Policy* 2(1). <https://www.cs.princeton.edu/courses/archive/spr08/cos444/papers/spite03.pdf>
- [S10] Klemperer (2002), "What really matters in auction design", *Journal of Economic Perspectives* 16(1), 169-189. <https://scispace.com/pdf/what-really-matters-in-auction-design-4gtm9gj2f1.pdf>
- [S11] Boomhower (2019), "Drilling like there's no tomorrow", *American Economic Review* 109(2), 391-426. doi:10.1257/aer.20160346. <https://ideas.repec.org/a/aea/aecrev/v109y2019i2p391-426.html>
- [S12] Zheng (2001), "High bids and broke winners", *Journal of Economic Theory* 100, 129-171. doi:10.1006/jeth.2000.2715. <https://economics.uwo.ca/faculty/zheng/research/zhengHiBidsJET.pdf>
- [S13] *China Daily*, 14 August 2018, on unpaid auction lots. <https://www.chinadaily.com.cn/a/201808/14/WS5b722a67a310add14f38590d.html>
- [S14] *The Art Newspaper*, 23 January 2018, on non-paying bidders. <https://www.theartnewspaper.com/2018/01/23/from-van-gogh-to-richterwhat-happens-when-bidders-fail-to-pay-up-at-auction>
- [S15] Athey, Levin and Seira (2011), "Comparing open and sealed bid auctions: evidence from timber auctions", *Quarterly Journal of Economics* 126(1), 207-257. <https://www.nber.org/papers/w14590>
- [S16] Bulow and Klemperer, "Auctions vs. negotiations", NBER WP 4608 (1994). <https://www.nber.org/papers/w4608.pdf>
