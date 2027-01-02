# Decisions digest

One entry per finished brief or settled question, at most 8 lines each. Newest first. Maintained by the guru.

Entries to 2026-12-23: `archive/project/2026-12-26/decisions-to-2026-12-23.md`.

Standing model conventions (author, on 036r; checked by `tests/model/model_v3/accept.sh --r6`): returns are arithmetic means in the generator and the identity check, geometric when quoted as the holder's return; a fall is refunded at tau x loss; the refund envelope resets at death.

## 2027-01-02

- **560c: full rerun on the switched defaults (PR 389).** Fast T2, band 40 to 80, holds under area, end-point and peak. Receipts years 1 to 30 unchanged (central a: 3.74, 4.14, 4.14% of GDP); worst-scenario tier 1 69.9, 39.0, 42.9%. Rating rule not ruled.
- **566c: study tooling (PR 388).** Large printed files decode, the reusable workflow fetches every artifact or fails, and 508c cells run what they say.
- **Liquidity loans (author; `WDT.md` 4.10):** for companies and individuals, in the one facility; not modelled; terms to be reasoned in the papers.
- **Unit votes (author; 7.2):** all holders vote; unissued units have none until issued.
- **Order (author):** the rating rule is ruled after 565c. Large runs one at a time: 565c, 539c, 564c.
- **Who holds what (author, on 567g; `WDT.md` 8.1).** The council holds the rate-curve shape and steepness, auction margins and fees, and the threshold index; the constitution holds the five windows, pension-lien netting (replaces 2026-12-16) and that revenue retires taxes.
- **The council comes first (author; 8.4)** and writes the constitution.
- **One liquidity facility (author; 4.10)** for liens, closure bonds and liquidity loans; the corporate loan facility is not dropped yet. Details open.
- **Units (author; 7.2).** The Custodian splits, with majority support of holders with voting rights.
- **Also agreed (567g):** unaccepted shares pay the maximum rate; no attribution on-ramp; no privacy election; estate disputes under ordinary law.
- **Threshold has no floor (author; `WDT.md` 3.5).** Half a median house per adult is his judgement for today's spread of wealth, not a limit.
- **A flat economy (author).** If wealth evened out, all would bear the same burden, which he does not expect to be resented; he does not think it likely, as the WDT still encourages and preserves accumulation. By the time it reached all households valuation would be mature and most people born under it.
- **Near the threshold (author).** A zone below it is likely to be watched, with reporting enforced, to find anyone who could cross (`WDT.md` 3.6).
- **Starting the fund (author).** A one-off levy is not ruled out; the governing council, not Parliament, chooses the source (1.3, 6.3).
- **Council powers (author).** The split in `WDT.md` 8.1 stands for now; an exhaustive list is briefed as 567g.
- **A fund out of units or cash is a management failure** is now in `WDT.md` 9.3.
- **565c S1 released (author),** ahead of 560c.
- **The rating rule waits for 560c's results (author).** The rebuilt drafts wait until code work has mostly stopped.
- **Declare once and hold is studied** (562c, and under peak in 563c); no further declaration brief.
- **Giving may earn a refund (author).** No cap on the giver's refund; giving is judged on lives improved as well as receipts. A real gift is covered by `WDT-attribution.md`. Study: 565c, after 560c.
- **560c's full run released (author).** Agent 6, after 563c merges (PR 387). The guru added `peak` as a third arm, run last; `WDT.md` 3.4 is not ruled.
- **565c accepted (guru).** With the giver's refund unpaid, giving changes tier 1 by at most 1.4 points: the refund drives the rise (death form, an upper bound, four scenarios). Who receives is measured for rich-list lifetime gifts only. Gift shares are assumed.
- **564c S1 accepted (guru).** The new loss levers are off by default. "No loss equals 560c" is shown at smoke size only; S2 must show it at full size.

## 2027-01-01

- **560c runs without declaration cells (author).**
- **A breaking-point sweep of behavioural loss after 560c (author, 564c).** The policy fails at a point if more than 5% of paths are short by over 0.5% of GDP, or more than 10% never retire all nine taxes.
- **Transfers are recorded privately in a ledger (author; `WDT.md` 2.2).** Both sides, as they happen.
- **561c's one-step gift is an accepted approximation (author).** In the rules the gift is each side's own assessment; the heir is assessed as normal afterwards.
- **Peak rate to be studied (author, 563c).** End-point is favoured; a third value rates a fall at the rate fallen from, to remove end-point's loss on a round trip. Not ruled.
- **Noise drag is wanted (author, on 562c).** A noisy yearly declarer pays more, mostly through timing: declare on real events, and promptly. This replaces no rule and is not a levy.
- **Lenders' valuations are public record (author).** Valuation bodies use them in a routine investigation; borrowing still sets no price (`WDT.md` 4.7).
- **Estates and gifts (author, on 562c).** Estate scrutiny is worth demonstrating; how much gets checked is for the council and the valuation bodies' capacity. No special look for gifts: they would be too frequent.
- **Rulings on 562c's results (author, to agent 6).** A new figure is looked at as if 1 year old (`WDT.md` 4.7; the model still gives it no look). The gain from declaring high and holding is accepted. No time charge is wanted.
- **Yearly redeclaring is behaviour to encourage (author).** A holder who volunteers a figure every year has the best information on the asset, even where the figure leans low.
- **560c keeps the old design as its control (author).** The final model is then updated from the findings; 438c freezes it after that.
- **562c rulings, given to agent 6 (author).** A gift is one assessment for each side, each at its own window. Refunds count in lifetime tax paid. Giving is the baseline for death cases. No true value exists: only a flag and an auction test a declaration. Units should follow the fund's return. Reset only when a refund is paid. A yearly figure is never looked at in the headline, as modelled; "1 year old" and "looked at" shown beside (`results/562c-claim-ratios/design.md` section 0, on its branch).
- **560c's I1 fix accepted, both changes (author, PR 379).** A lien cancelled by a unit refund on a line with no units comes off the pension's part first.
- **562c widened, to agent 6 (author, on OA-20270101-01).** Adds redeclaring only when it helps. Only an auction counts as caught. Hiding below the threshold is an unmodelled residual (`WDT.md` 11.4).
- **Declaration study briefed as 562c (author).** Neutral band as a share of tax paid; both discount rates; a soft reset before death stays enough, with entry-level scrutiny of the estate tested beside it; a time charge is tested (missed tax with interest from the last proven value is the guru's proposal).
- **A bookkeeping correction never pays a lien (author, on 554c).** Only a real refund does. Fixed in 560c S1.
- **514c's unit levers stay sensitivities (author).** Off by default; the sizes used are illustrative, not proposals.
- **The declaration study stays open (author, on 543c).** To be discussed separately before any further declaration study; declare once and hold is not yet run.

## 2026-12-31

- **The legacy digest is re-pinned for the retired outputs (author).** O7 and OD1, pull request 373, captured after 369 merges. 530c.
- **The basis falls by the whole fall (author, on 555c).** Also where the cap or floor limits the refund. `WDT.md` 5.1.
- **The shared-walk tolerance is 1e-4 (author, on 554c).** Was 1e-6 (152c): lien interest at the fund return compounds an existing difference in years 97 to 99.
- **The default switch waits for its causes (author).** The settings behind the headline moves are found before pull request 369 merges. 554c.
- **Studies keep full runs (author, on 538c).** No coarse-to-fine driver.
- **Entry declared high stays accepted (author, on 543c S1d).** At about 1.5% to 8% of opening value by asset type, with the state losing about as much. `WDT.md` 10.2.
- **A negative price binds a keeper (author, on 553r).** The owner who keeps pays the bidder. `WDT-auctions.md` 3.5.
- **A move from Route B to D starts the grace period (author, on 536c).** A soft reset with the self-declaration at the window, or a hard reset by an owner-directed auction. `WDT.md` 4.8; the model is fixed by 557c.
- **553r's sources go into the bibliography, marked unchecked (author).** 558r.
- **Which defaults switch (author).** Every 508c-recommended setting and both 554c lien levers become defaults, except `fund_units`, `unit_holders` and `units_in_base`, which stay study settings. The default figures will move, as the model is in progress: the author approves re-pinning the tripwire baseline and fixtures in that pull request (554c).

## 2026-12-30

- **Questions from the finished briefs (author).** Defaults switch after 554c's lien fix. Owners keep the right to retain at the winning bid; 553r's doubt is an accepted limit. A failed bidder's ban follows the beneficial owners; no deposit. A pension lien's shortfall is written off (`WDT.md` 4.10).
- **Unlisted companies with outside owners (author, 551g part 3).** All companies incorporated or doing business here, UK business only; a beneficial owner declares or takes a professional value; nominees are taxed; chains and unclaimed shares follow the existing rules; unclaimed at auction with no decision, sold to the highest bidder. Payouts abroad are beyond the WDT, a matter for ordinary tax. `WDT.md` 9.6, 10.3; an identified outside owner pays the flat foreign rate, no refunds.
- **One state lien, no separate liquidity facility (author, 551g part 2).** Whole cash bill on a kept non-fungible asset, at the fund's return; optional, private lenders compete. Refunds reduce it first; repayable at will; due at once on a change of owner or death, not at a kept auction or reset. No margin calls, no limit; written off at the threshold. Lifelong deferral is accepted: the asset settles its bill when it changes hands. `WDT.md` 4.10; leaving closes the position and settles it under CLOSE's closure bonds.
- **Auctions (author, 551g part 1).** The aim is the truest price, not punishment. Anyone bids, openly, from the last declared value, which is no minimum: bids may be zero or negative. The highest sets the basis; the owner keeps or sells. No bid means zero, with no fallback valuation. Corrective, hard reset and death auctions work alike; only a corrective fall goes unrefunded. A bidder who cannot complete is banned a year (evasion is criminal) and the next bid counts. `project/WDT-auctions.md`; The owner may not bid; the notice omits the estimates; a keeper pays a winning negative price. One identical notice for all three; flag records wait for the close. Liabilities pass by ordinary law. Open: 2.8.
- **534c is folded into 508c before its rerun (author).** 531c and 534c close with 508c; 536c onward merge `main` afterwards. Both new arms take `lien_refunds_routes` and `units_in_base`; declaration cells on both rules with `auction_fall` as a worst case. A diagnosis run first; core and central; tails only after the new core rows.
- **The fund running out of units or cash is a management failure (author).**

## 2026-12-29

- **The corporate levy is not a replacement target (author).** It is a pass-through and attribution device; its size, foreign rate and pace are council settings, shown as sensitivities. Following retirement is the default. Unlisted companies are taxed through their owners (C or D). Replaces the equal-burden assumption; 508c's levy cells stand as sensitivities. Open: foreign-owned unlisted companies (`WDT.md` 11.5).
- **Inflation (author).** Taxing it or not is the council's decision; show the sensitivity (`WDT.md` 11.6).
- **A stale figure (author).** A declaration honest when made that no longer matches today's value is a misdeclaration; the normal rules apply (a lower price moves the basis down with no refund). Reports should say "stale figure", not "honest holder called", for a held figure that has drifted. `WDT.md` 4.7.
- **Unit premiums and the auction lever (author, on 548c).** A unit paying a bill at a premium raises the refund cap only by the unit's worth (`WDT.md` 5.3; 514c). A holder whose declared figure matches today's value loses nothing at a corrective auction; `auction_fall` stays, read as a worst case because it picks at random (534c).
- **Who pays for a corrective auction (author).** The state, if the price is within the margin that triggered the call (1σ at entry, 2σ later) of the declared value; otherwise the owner. Basis and tax stand either way. Replaces "the owner bears the fee" for corrective auctions. Modelled in 543c S1d, with the state's side of each strategy (author, later the same day). `WDT.md` 4.7.
- **545r's spreads adopted for 543c (author), and 521c's two S1 choices accepted.** Briefs 543c (S1c), 534c (end-point declaration cells), 521c. 545r merged (PR 350) and retired; 530c's first part merged (PR 351).
- **How a correction is taxed (author).** The declared figure is assessed at its window and becomes the basis. A later corrective auction taxes only the change from it: declared £12m, found £20m, tax on £8m. Under end-point the £8m is rated at £20m and the earlier £10m to £12m rise stays at £12m's rate; this is wanted, and one reason the author prefers end-point (area or end-point stays open until the data is in). Not re-rated, as OA-20261229-04 proposed. `WDT.md` 4.7.
- **Briefs released behind 508c (author).** Model work is built now on `code/508-new-design` and merged after 508c; agent 3 takes 531c (moved first), 534c, 536c, 514c; agent 5 takes 530c and 521c; agent 2 takes 545r, 525c, then 539c and 538c; agent 4 543c then 544c. Order and conflicts: `project/STATUS.md` and each brief. 438c stays held until reworked.
- **Blind valuation and later entrants (author).** No Valuation Body sees the declared value; the Administrator alone compares, and commissions two further blind estimates only after a first estimate crosses the margin. The one-off 1σ entry check also covers wealth entering later (foreign wealth, crossing the threshold). Errors shared between bodies (0.3) are a provisional assumption, not a measure. Look rate of 2% a year of a figure's age confirmed for study, with 1% and 5% beside it. GOV.B §G.1 gives the confirming bodies the declared value and is outdated: rewrite with the papers. `WDT.md` 4.7.
- **Entry checks and declaring once (author).** The opening (grandfathered) declaration is once-off and public: check it at a 1σ margin, standing for closer scrutiny and a readier valuation body. A holder may then declare once and hold, with looks more likely as the declaration ages; judging against today's value largely ends quiet holding of growing assets, which is accepted. The other holder to study redeclares every five years, honestly or not. Each Valuation Body is ideally a black box with its own institutional culture. `WDT.md` 4.7, 10.1.
- **Checks and a declaration's age (author).** On Route D only, the chance of being looked at rises with the time since the last declaration. That is not a higher chance of being found wrong. A holder tired of checks redeclares (soft or hard reset). Every figure is judged against today's predicted value (author). Also a future requirement (author): as many Valuation Bodies as is practical, sharing results, rotating so one body does not check the same asset again.

## 2026-12-28

- **Auction bids and use (author).** A bid below the declared value counts; the owner keeps at it or sells, with no refund either way. The corrective auction is for occasional, mostly high-profile cases, not routine; the facility also serves hard resets and wider valuation infrastructure. `WDT.md` 4.7.
- **Corrective auctions (author).** A lower price on an over-declared asset stands, honest holder or not: the two look the same from outside, more so for hard-to-value assets, and the holder could have revalued at any time before. The owner keeping the asset at the highest bid is accepted: bidding costs the bidder no fee. Protocol as in legacy VAL §11.3 and GOV.B §G.
- **What calls a corrective auction (author).** Three Valuation Bodies each judge a declared value; only if all three say it is wrong the same way is it auctioned. They name no correct figure. Replaces a statistical boundary as the check studied in 543c. `WDT.md` 4.7.
- **Declaration checks, for study (author).** The chance of a check rises with how anomalous a declaration is; find how far a holder can stray unchecked and what that is worth (543c). Not yet a design rule.
- **Order after 508c (author).** 508c's report, then 534c and the reruns it needs, then 521c, 525c, 514c, then 530c, 531c and last 438c. 541c and 542c (path slices) are dropped: a full run now takes hours.
- **508c is fixed and rerun in full (author).** The speedups (537c, 540c) are evaluated and applied to 508c, a full rerun accepted if needed, and its failed cells are checked, fixed and rerun. Replaces "508c runs unchanged, as the baseline"; the first core run is kept as the comparison. Order: 540c's proof, then 508c's rerun, then the runs of 539c and 541c.
- **Path slices (author).** Investigate and apply splitting each study cell across the runner's four cores: 541c (go or no-go), then 542c. Neither touches 508c.
- **Coarse-to-fine (author, on 538c S1, before 508c's rows were read).** Option B; the lever thresholds of the report's section 5; tails from every arm's worst six on ten seeds. The automated driver waits for the 508c backtest.
- **Council target (author).** Measure what reading the other paths' medians does (539c) before changing anything.
- **Speedups (author).** Plan their application: 540c.

## 2026-12-27

- **Route moves (author, on 527g).** The new route's rules take the window's change; entering D is a soft reset; part of an asset may follow its own route. A lien carries the fund's return as part of the bill and falls due at any realised price or death.
- **Route D (author, on 527g).** A sale is assessed at the window's end; D only needs no valuation each window. A corrective auction's lower bid moves the basis down with no refund. A gift is a reset at the agreed figure. Auctions and hard resets, sold or kept, are assessed at the window's end; a kept asset's bill may use Route B choices; a part's price prices that part only. A soft reset is made on assessment day, so nothing short of death is billed before a window's end (delayed reset bills are not a fault). Detail: `model-specs/route-moves.md` section 5.
- **O7 and OD1 are retired (author).** The tolerant zone and declaration curve on 3.5% consumption; 506c and 512c replace them. Removal in 530c; stored run results stay.
- **No wealth or fund figure past year 100 is quoted in the papers (author)** until a bound on wealth to GDP is designed.
- **A systematic novelty review is wanted, low priority (author):** 535r, after the outline (529w).
- **Retained rights follow their route (author).** Route B: the professional value. Route D: declared, and an auction with no bid means worth nothing; the WDT asks no more. `WDT.md` 4.7, `WDT-attribution.md` 2.6.
- **Attribution moves no value (author).** Net worth falls only when economic ownership passes by the appropriate legal means; attribution decides who gets the bill or refund. Giving shares of a home to people below the threshold is then a real gift they may sell: allowed, and the author does not expect it to be wise.
- **Attribution: small shares and the payer (author, reported in OA-20261227-04).** Dispersal below the threshold is an intended outcome; the body is liable for any unaccepted share. The base of that charge and its losses stay open.
- **Attribution of charities and controlled wealth (author).** Control, loosely defined, decides it: an attribution stands while the others attributable agree. The holder carries the wealth itself; an unaccepted share pays the maximum rate; an unpaid lien earns no refund credit and is settled at a change of holder. `project/WDT-attribution.md`. Legacy papers not updated.
- **Taking on attribution is an ordinary receipt (author):** taxed as a rise, and giving it up is a fall under the usual rules. Consistent with gifts; control is a real advantage; whoever wants the maximum rate avoided finds and pays the holders.
- **520r (OpenAI notes OA-20261226-12 to -14) accepted (guru): equal burden on companies is not supported at current levy rates.** Hand back-test, 2015-2024, unphased, no behaviour: the state keeps £166bn, against £574bn corporation tax and £825bn with business rates (0.72% of GDP against 2.47% and 3.56%). Matching takes about 3.5 or 5 times the rates. Not matched to listed companies; incidence unresolved. Not a model result.
- **Soft resets are the expected behaviour (author).** The death auction is the most disruptive route for a family and is likely to be planned around, so 508c keeps `soft5` with `death_waiver any` as central and runs its declaration cells that way only. A hypothesis about holders, not a model result.
- **518c (PR 339) accepted (guru).** A fall at the final valuation was already refunded and in the heir's tax; `estate_refund` closes the one gap, a unit refund that paid the pension lien. `declaration` now runs stepped, so with fund units; a reset declares alpha x value. `route_d_auctions` moves values up only. Both levers off by default; 508c runs them on.
- **Read in 508c:** under annual timing with auctions on, a high declarer's value stays high until a reset or death.
- **Rebuilt papers (author, on 529w).** Split by subject. Theory and argument may be drafted from the legacy papers; where they differ from the rulings, the rulings hold.
- **Standing design (author, on 529w).** Closure bonds, liens and the liquidity facility sit in one ring-fenced fund, to be defined by experts; the public valuation register is kept; the three-body corrective auction, the three chambers and the executive bodies stand. `WDT.md` 3.8, 4.7, 4.10, 4.12, 8.4.
- **Unaccepted shares (author).** A flat tax at the maximum rate, no refunds on falls, since a refund needs a person; settled as for an unattributed foreign holder; an unidentified direct holder of a company leaves the tax on the company as a liability. `WDT-attribution.md` 4.2.
- **Disclosure (author).** No disclosure discount and no privacy premium: a behavioural lever, left out entirely.
- **Paper style (author).** WP and MF are the best examples of the style wanted; the current plain style is accepted for plans, not papers.

## 2026-12-26

- **Death and estates (author):** the estate is valued at the next assessment cycle (heirs may bring it to the nearest year); the deceased's tax comes out of the estate, by sale or borrowing as its manager sees fit; the rest is split by the will and each heir is billed that day. A refund due to the deceased joins the inheritance and is taxed with it. A long dispute delays the next assessment, assets frozen (`WDT.md` 3.10).
- **Code faults before 508c (author):** fix the end-point bill that goes below the threshold and the units left out of payer records (519c); only label delayed reset bills under windows and the lien not reduced across routes.
- **Corporate levy (author):** 508c adds runs on the two centrals with the levy phased in as corporation tax retires, and with a much smaller levy. The pin to corporation tax rests on an assumed equal burden on companies; measure it (520r).
- **508c (author):** run as written, about 225 runner-hours. End-point's qualities are written as tests before the results are read.
- **Units (author, 514c):** receipts keep lifting the price, with one arm without it to measure the cost; model a yearly redemption cap that closes in a crash, a dividend, and a premium when units pay a bill; a unit is worth taking when its risk-adjusted value is at least cash, shown over a range of holders.
- **Open items (author, 517c):** the ceiling is a council setting (90% illustration); longer windows carry interest both ways at the fund's return, no levy; an auction time charge is optional, set at zero; units pay WDT only; the liquidity facility has its own ring-fenced fund, still under design; a one-off tax is dropped as a start-up source; effect by decile gets a household study after 508c (521c).
- **Estate refunds and declarations (author, on 516c; replaces its first reading):** the passing of an estate at death refunds nothing to the deceased. Only a refund due from the final valuation is paid, joins the inheritance and is taxed with it. Gifts in life are refunded as before. Model changes approved (518c); 508c waits for it, and its auction cell joins the declaration cells.
- **A unit refund with no unit price is paid in cash (author, on 511c),** under the same cap.
- **`project/WDT.md` is the baseline (author):** it matches the author's understanding. 508c's runs wait for a check of the code against it (516c); 517c sets out its open items.
- **High grandfathered declarations (author):** the tested cases are extreme and are what the independent valuation bodies are there to catch; the bounds are stated in `project/WDT.md` 10.2.
- **Topics left to the legacy papers until rewritten (author):** leaving the country (CLOSE), trusts and charities (CORP.A), the council's constitution (GOV), valuation rules (VAL), pilot and launch (PHASE1).
- **Area against end-point is open again (author, OA-20261226-06; replaces "area rule confirmed" of 25 December).** Neither is the settled default. 508c already runs both.
- **The start-up loan is a model assumption (author, same note),** not a required part of the WDT; loans, grants, donations or a one-off tax could start the fund. The model keeps 5% of GDP.
- **Draft 2 of `project/WDT.md` carries the author's corrections:** routes as two yes-or-no questions; Route B payment as a choice of liquidity routes; a state liquidity facility under design; no refund-promise test of failure; the corporate levy under development.
- **Transfers between spouses are taxed, on purpose (author, told to the 515c session).** Splitting an estate among recipients as it is received carries less tax, and that is wanted: it spreads assets and house ownership among partners, family and children.
- **The Route D soft-reset trap is not a fault (author, on 512c).** A soft reset at an old high value waives the death auction; the owner has other choices first (a hard reset, gifting and so on) and need not rely on a soft reset that is no longer right.
- **One consolidated design document is wanted (author):** the author's thinking and intentions in one place, superseding the loose documents; where the code differs it says why.
- **Declaring high at the grandfathered opening is a known residual (author).** Only conventional valuation standards regulate it; accepted as part of bootstrapping and as a concession to existing wealth.
- **Detection is a cost, not a free remedy (author):** money, a worse relation between state and taxpayer, and strategic use by either side.
- **Assignments (author):** agent 6 takes 511c then 508c; agent 4 512c; agent 5 513c; agent 2 509r then 438c; agent 3 514c (new, after 508c).

- **Refund cap is lower-of (author):** unsold shares count at the lower of receipt and value now. 508c runs it.
- **Start-up loan (author):** 5% of GDP; fund top-ups and surplus releases keep back what is unrepaid.
- **The declaration test (author).** "Honest revenue" has no basis: it assumes every true value is known. The test is that no one way of declaring is the right one whatever is held and whatever happens. Some holders will gain in some futures; today any dishonesty pays. 512c.
- **508c adds a cell with Route D auctions at 20% a year (author).** Briefs 511c, 512c, 513c written; 509r released (author).

- **Delayed declaration is a known residual (author).** Holding an old value is accepted, with no late charge; settled, not to be reopened without new evidence on how common it is. The argument is in `project/mechanism-current.md`, "Known residuals".
- **Snapshot principle (author).** An assessment should need only the last cycle's assessment data and this year's; no per-taxpayer record of rates paid at each wealth level. So no remembered-rate refund rule. Guru's reading, for the author to correct: running totals carried on the last assessment (tax paid and not refunded, the floor's starting value, what the fund received) are within it.
- **Manipulation (author).** Weigh magnitude and frequency: several strategies need control of the price for years and large swings for a modest gain, and unnatural behaviour shows more with each year.
- **Units pay WDT bills only (author).** Settling other government bills with them is an open idea, not designed or modelled.
- **Transfers are taxed as received (author):** a gift or inheritance is a rise in the recipient's wealth and is taxed, and the giver of a gift in life is refunded for the fall (not at death, see above). That this is a heavier charge on inheritance than today's is accepted; forgiveness on inheritance is a flaw, not an aim (answers OA-20261226-04).
- 508c also reports unit refunds sold at discounts of 0, 10, 20 and 30% (509r).
- **Author's expectation, to test (515c, agent 5):** differences from today's system are far smaller for the lower deciles, who are most WDT payers, and grow with wealth because WDT is progressive where current taxes are often regressive.

## 2026-12-25

- **501w retired unmerged (author).** The legacy papers (`papers/legacy/`) are not edited to follow the new decisions. The work stays on `write/501-settled-choices` (PR 321 closed) for reference.
- **Liens (author, replaces the earlier "unpaid bills are left out").** All existing debts, including unpaid Route B liens (the pension lien is one), reduce net worth. The bill being assessed is not subtracted before it is calculated. Deferral continues; its risk is the holder's.
- **Route D (author).** A basis only; no bill until a sale, a soft or hard reset, a flagged auction or death. A voluntary reset bill is due at once: no balance, no deferral charge (this drops the 24 December lever). 500c rewritten.
- **Death (author).** Forced auction for unreset Route D assets; a hard or soft reset within a council grace period avoids it. The paper (VAL §6.4) lets only a hard reset qualify. A lien on a forced reset is a council option; a liquidity facility sits outside the tax.
- **500c's five choices accepted (author):** Route B pays by sale by default; an heir's Route D tax is due at once; the refund cap stays; a reset bill is the rate rule on total wealth; refunds reduce the pension lien first, built off, on at the next change of defaults.
- **Unit supply (author, "hypothetically yes").** Fixed, splittable; a holder vote for new issuance. The state holds them all at the start, so running out is the fund failing, as with cash (guru's reading). 499c.
- **End-point against area is compared (author, later the same day).** Area stays the recorded rule; 510c makes unit refunds, cap and floor run under both, tests the lower-of cap on unsold shares and sets both beside today's system; 508c runs both.
- **Area rule confirmed (author).** Tax is the area under the marginal-rate curve across the change; no longer under study. 508c runs it, with one matched cell at tau_0 5.5%. The new rules are refinements towards the design; defaults switch on the author's ruling after 508c.
- **Route D refunds follow how the fall was shown (author, replaces "C and D in units" for D).** After a sale, hard reset or death auction the holder chooses cash or units; after a soft reset, units only. Route C stays units only. A corrective auction that lowers a value still refunds nothing (GOV.B §G). 507c.
- **Units claim L only (author, accepting the guru's proposal):** priced on L, redeemed only from L, never S. Replaces the 507c session's net assets of S and L. The rest of the current design is in `project/mechanism-current.md`.
- **499c's readings (author):** the floor counts tax paid and not refunded; start is the earlier low; unsold shares at value when received. A 10, 100, 10 ending above 10 is accepted; the custodian sells into a hot market as it can.
- **507c session rulings (author):** price struck on assessment day; a start-up loan the government owes, size swept; L gives up units; unit growth deducted from M1c; an unpaid redemption is deferred and counted.
- **502c session rulings (author):** Route C can be auctioned (the paper says otherwise); a raising auction makes tax due that year; a part auction values the whole; an auction time charge is optional; tax lost to collection is accepted.
- **Fund units are modelled (author):** ledger, council response and holder behaviour now (507c); market price later (509r); full reruns of the policy results accepted (508c).
- **Refunds (author).** C and D in fund units, A and B choose cash or units; at the unit price; usable for tax at once, sellable after a council vesting period; counted in net worth; liens first. Route C shares paid are not returned. The cap stays. Arbitrage on a stale price is left to the market. 499c rewritten.

## 2026-12-24

- **Integrated marginal rate under study (author, not yet switched).** Tax as the area under the marginal-rate curve across the change. 505c builds it as a switch and compares. If switched it replaces the end-point rulings (417c F1, F2 and the accepted speed charge). Recalibrating the rates is acceptable.
- **WDT payments and refunds are left out of the change in wealth (author).**
- **Share route (author).** The fund sells handed-over shares; refunds are in cash or SWF units, or the shares where still held. A refund never exceeds what the fund got for the shares, and the fund keeps at least the tax on the gain left over the starting value. 499c, rewritten.
- **Guru's hand figures for the area rule (reconstructed schedule, not a run).** Heir from zero, area against end point: 0.06 against 0.12 at 1, 3.2 against 4.7 at 10, 59 against 67 at 100. Deferred 10, 100, 10 nets to zero. True 5 then 8, declared 50: cash refund uncapped ends 14.1, capped 8.0, with the floor 6.8 (honest).
- **498c: the short reserve stays at 6 A (author).** The sensitivity is done: `results/498c-reserve-size/` (run 51581648907). No rerun of the moved-from-L arms; a bigger run comes later.
- **External review (OA-20261224-04), author's rulings.** The whitepaper on windows is outdated (a window changes the amount; rate read at its end). Route D self-values each window, is checked only as an outlier, and its bill is calculated then and charged at sale. Nobody goes into debt for a WDT bill: tax is taken only to net worth at the threshold, the rest written off. A Route D deferral charge is added as a lever. Extending the auction to Route C is open. Inflation is nominal; no loss carry-forward.
- **Spikes (author).** The rule judges no intent; there must be no clearly better path than honest declaration, and a round trip ends with the owner's original wealth. The rule is not chosen: 499c measures, the principle is discussed (`project/inbox/to-openai/20261224-01-deferred-bills-and-spikes.md`).
- **Guru's hand figures (reconstructed schedule, not a run), for 499c and 500c.** True 5 then 8 on Route C: honest ends 6.7; declared 15, 50, 150 for one year ends 6.8, 8.0, 8.0. Round trip 10, 100, 10: cash about 15, shares 10, deferred 18 still owed against 10.
- **496c (PR 315) accepted (guru).** In two adverse scenarios short paths stay under 0.5%; what gives is completion, with up to 15% of paths unfinished at year 300 under faster spending growth.
- **478c (PR 316) accepted (guru).** A declaration haircut of up to 20% keeps the breach inside 1% in all 37 scenarios and moves the median retirement year by 5 to 11 years. One policy, model results only.

- **489c (PR 314) accepted (guru).** At 10,000 paths the worst of six scenarios leaves refunds unpaid in at most 0.18% of paths and replacement short in at most 0.36%. The other 31 scenarios were not run at that size.
- **497c (PR 312) and 496c's switches and stage 1 (PR 313) accepted (guru).** 496c stays open for stage 2.

- **496c stage 2 approved (author).**
- **497c's fund-cap result accepted (author):** quote nothing from it without a study.
- **Tier 1 (author):** not a critical failure, the money is there but assigned to the wrong reserve; a calibration issue, S probably mis-sized; stays flagged. 498c sizes S.
- **488c (PR 311) accepted (guru).** The 40 to 80 band cuts the paths short of Fast T2 in all 37 scenarios at about the same speed. The tolerant zone and haircut arm move to 478c S3.

- **The recommended policy (author): Fast with T2 and the runway band 40 to 80.** Light-75 and the old band are dropped; 489c and 496c run this one policy.
- **The safe rate on S is the default (author); 497c, with the fix for S credited at L's return in the funding figures (moved there from 496c).**
- **464c to the held lane (author); 478c to agent 3 (author).**
- **475c ruled (author):** the proposed values stand; losses of base run flat and rate-dependent, both ways (his hypothesis: avoidance falls under the WDT, paying being cheaper); three policies for run 13 (guru's recommendation). 496c.
