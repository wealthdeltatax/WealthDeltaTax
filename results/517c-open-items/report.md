# 517c: the open items of WDT.md section 11, and the corporate levy, explained

For the author, before ruling. Theory and existing results; no new runs. Nothing here rules anything. Section 11 of this report is the closing table.

**Reading the figures.** Model figures are results under named scenarios, not forecasts, and behaviour is mostly assumed. "a" and "b" are the model's two central scenarios (b is the kinder to the fund). Pairs written "x / y" are a / b. **Tier 1**: the long reserve has to pay a refund the short one could not; nothing goes unpaid. **Tier 2**: a refund goes unpaid. Hand cases follow one holder and one asset who knows the future, which is the worst case for gaming.

## 1. Area or end-point

**What it is.** How a change in net worth is rated. End-point: the whole change at the rate of the new wealth. Area: each slice between old and new wealth at that slice's own rate, so the tax is the area under the rate curve.

**Choices.** Area or end-point. (The threshold, windows and refund rules are separate settings and work with either.)

**What changes, and for whom.** Schedule: 4% entry, 90% ceiling, £ millions (505c and 510c hand cases).

| case | end-point | area |
|---|---|---|
| tax on a rise 5 to 8 | 1.92 | 1.80 |
| tax on an inheritance of 10 (heir starts from zero) | 6.81 (68%) | 4.90 (49%) |
| 10 up to 100 and back, cash: taxed, then refunded | 78.5, then 61.3; holder 17.2 worse off | 75.0, then 75.0; nil |
| top holder 100 to 200, dies holding: reaches the heir | 14.0 | 21.6 |

- **End-point** charges more on a jump, so a large rise in one year costs a little more than the same rise spread over several. A round trip leaves the holder behind.
- **Area** treats a path and its end alike. That removes the penalty on lumpy gains and on round trips. It also removes a brake: under area with refunds in units and the cap counted at the value when received, declaring high just before a known fall gains (6.85 against 5.86 honest). The lower-of cap closes this in the hand cases (510c).

**Known.** Whole economy, today's refunds, eight scenarios (505c):
- Area raises 11 to 13% less in years 1 to 30 (2.79 to 2.44% of GDP in a, 4.67 to 4.17 in b), about the same in years 31 to 100 and 2 to 5% more after.
- Tier 1 is more frequent (27 to 39% of paths in a). Tier 2 and replacement shortfalls stay at or under 0.4% under both.
- Retirement of taxes comes 1 to 3 years later; the fund at year 100 is 2 to 8% smaller.
- Matching end-point's early receipts under area takes about a 5.3 to 5.6% entry rate or a steeper curve (an interpolation, not a run).

With refunds in units (510c, two centrals) the gap narrows in safety: tier 1 is 11.8% under area and 2.3% under end-point in a, 0.0% under both in b.

**What 508c will add.** Both rules on the full new design, over the three policies and 37 scenarios, tails at 10,000 paths, the lower-of cap, and one area cell at a 5.5% entry rate.

**Not known.** How people behave differently under the two (timing of gains, route choice). How far the end-point qualities you value matter in figures: they have not been written down as a test.

**Cheapest way to find out.** Read 508c. Before that, write one line per end-point quality you want to keep, so that 508c's output or a hand case can be checked against it.

**Recommendation.** None until 508c. On present figures the two are close as whole designs; the choice is early receipts and a brake on lumpy gains (end-point) against round trips that net to zero and lighter inheritance (area).

## 2. The rate ceiling

**What it is.** The rate the curve approaches for very large wealth. It is a share of the change, not of wealth.

**Choices.** 50, 70 or 90% have been tried. Above 100% the tax takes more than the gain.

**What changes, and for whom.** Entry rate 4%, inheritance from zero, computed by hand with the model's schedule function:

| ceiling | rate at £1m / £10m / £100m | tax on £1m | on £10m: area (end-point) | on £100m: area (end-point) |
|---|---|---|---|---|
| 50% | 18 / 43 / 49% | £0.10m | £3.3m (£4.3m) | £46m (£49m) |
| 70% | 20 / 56 / 68% | £0.11m | £4.2m (£5.6m) | £64m (£68m) |
| 90% | 21 / 68 / 87% | £0.11m | £4.9m (£6.8m) | £80m (£87m) |

The ceiling hardly touches gains around £1m and settles what is taken from tens of millions upward. It also caps the extra tax a high opening declaration causes later (WDT.md 10.2).

**Known.** 397c varied only the ceiling (end-point rule, an older policy with a council that does not react): from 50 to 150%, taxes replaced at year 30 moved from 0.92 to 0.98% of GDP (a) and 1.31 to 1.45 (b). Paths with a replacement shortfall fell from 18% to 13% (a) and stayed under 1% (b). Entry rate, curve steepness and threshold move failure more than the ceiling does.

**Not known.** The ceiling under the area rule and the current policy. Any effect on behaviour (leaving, holding back gains, declaring), which is where a ceiling is likely to matter most.

**Cheapest way to find out.** A small study after 508c: 50, 70 and 90% on the two central scenarios under each rule, about the size of 505c. It will not answer the behaviour question.

**Recommendation.** None on the value: it is a judgement about large fortunes more than a fund-safety question. Keep it at or below 100%, and leave 90% as the labelled illustration for 508c.

## 3. Window charges

**What it is.** A household may assess every 1, 2, 3, 5 or 7 years instead of yearly (WDT.md 3.7). Waiting moves cash, and changes what netting within the window catches. The question is whether a longer window costs anything.

**Choices.** No charge. A deferral charge: interest on the delayed amount, symmetric, so a delayed refund grows too. A flexibility levy: an extra per year of window beyond the first, for the freedom itself. Both. (The legacy paper VAL §8 had both, modest, set by the council; it is not a source for the baseline.)

**What changes, and for whom.** A £1m bill due in year 1 and paid in year 5 is worth about £831,000 to the fund at 4.74% a year. With no charge the household keeps that difference; with a 4.74% charge it keeps nothing. A household owed a refund is in the mirror position.

**Known.**
- With no charge, long windows cost the fund present value (to year 300, against annual): 2.3% for 2 years, 4.6% for 3, 8.7% for 5, 12.3% for 7 (446c, discounted at 4.74%). At a 2% discount rate the gaps are 1.0 to 5.8%.
- The fund breaks even with a charge equal to its return (4.74% real), or about 3.5 to 3.6% plus a levy of 0.5% per extra year.
- A single holder gains from a 7-year window 35% of the honest tax on a jump under end-point, 24% under area (502c).
- Long windows also help: they cut the peak refund in a crash (from 29% of GDP annual to 14% mixed and 5% all 5-year, one fall scenario, a), and the charge does not undo this.
- Taken as tested, windows did not create a reserve breach.

**Not known.** Who would elect which window. How households would pay the charge: the model moves only the cash, and their wealth does not feel the deferral. 446c predates the area rule as a tested choice.

**Cheapest way to find out.** No study is needed to fix the principle. The rate can be set from 446c's break-even; the levy needs real election data.

**Recommendation.** A symmetric deferral charge at the time value of money, and no flexibility levy until there is election data. It removes the cost to the fund without penalising the window itself. The rate to name is the open part: the fund's expected return (4.74% in the model) makes the fund whole; a safe or borrowing rate would not.

## 4. The start-up source

**What it is.** The fund starts empty. Refunds can fall due before receipts have built it, and units cannot be priced on an empty long reserve.

**Choices.** A government loan; a private loan; a government grant; donations; a one-off tax; or no seed.

**What changes, and for whom.**
- **Loan** (the model): 5% of GDP over 20 years at 1.5% real costs the government about 0.29% of starting GDP a year. Taxpayers generally carry it; the fund holds it back from releases until repaid.
- **Grant:** the same cash and no repayment from the fund. The cost falls on the same public purse, only without a schedule.
- **Private loan:** dearer, and the lender ranks against the fund.
- **Donations:** no cost to taxpayers, no reliable size, and a question of influence.
- **One-off tax:** falls on those taxed at the start. It also sits awkwardly with WDT.md 1.3 ("no one-off levy on existing wealth"), though 6.3 lists it as a possibility: one of the two lines needs a word.

**Known** (507c, area rule, units on):

| loan, % of GDP | 2 | 5 | 20 | 50 |
|---|---|---|---|---|
| taxes retired, median year (a / b) | 89 / 69 | 88 / 68 | 84 / 66 | 78 / 63 |
| tier 1 paths, a, % | 11.5 | 11.6 | 11.6 | 12.1 |

A bigger loan barely changes safety. The earlier retirement is flattered, because the loan's cost is not charged against it. Public funds abroad have started with about 0.2 to 1.8% of GDP (OA-20261208-10); none of them promises refunds of this kind.

**Not known.** The smallest seed that works on the new design, and what happens with none.

**Cheapest way to find out.** One extra cell in a later study: loan 0 and 2% on the two central scenarios.

**Recommendation.** Leave it open in the papers: name the need and the options, and label 5% as the model's assumption. Nothing to rule now.

## 5. The liquidity facility

**What it is.** A state lender for a taxpayer who owes on an asset that cannot be sold in parts and has no ready cash (Route B, WDT.md 4.4 and 4.10). The other ways out are selling, taking a lien until a sale, borrowing privately, or moving to Route D.

**Choices.**

| question | options | author's present indication |
|---|---|---|
| price | time value; fund return; market rate plus a margin | council's, likely the time value |
| funding | the long reserve; a separate ring-fenced fund that may fail alone | either |
| default | liquidation under bankruptcy rules; lien to death | liquidation |
| who and how much | Route B only or any cash route; a cap on loan against value | not said |

The loan counts as debt and so reduces net worth. Tax paid with it is still left out of the change, so borrowing to pay should not itself make a new fall or rise; the build would need to check this.

**What changes, and for whom.** A holder of a £10m business owes £1m. Selling a tenth may be impossible. A lien waits for a sale. Borrowing £1m at 3% (an assumed rate) leaves £1.16m owed after five years, with the business kept. The holder carries the risk that it falls; the lender carries the risk that it falls below the debt. A lien gives much the same delay with no interest and no default date, so **the facility will only be used if it is better than the lien**, or if the lien is restricted. That comparison is the main design question.

**Known.** Deferring all Route B bills as liens (500c, the far case) lowers receipts in years 1 to 30 by 22 to 23%, lowers tier 1 from 39% to 11% (a) and leaves the fund 3 to 4% smaller at year 100. A lending facility would instead pay the tax at once and put a loan asset, with its risk, on whoever funds it.

**Not known.** Demand, default losses, and the size relative to the fund. The model has no facility.

**Cheapest way to find out.** An upper bound on demand from the Route B bills in 508c's runs (all of them borrowed, at its peak). Then a design note with hand cases comparing lien and loan.

**Recommendation.** A separate ring-fenced fund, so that its losses cannot reach refunds or the unit price (units are a claim on the long reserve). Price it at least at the time value, and decide beside it what the free lien still offers. Describe it in the papers as under design.

## 6. A time charge on corrective auctions

**What it is.** A corrective auction is the check on a self-declared value. If it raises the value, the tax becomes due. A time charge would add something for the years the tax was not paid. The council may already impose one (ruled optional, uncalibrated).

**Choices.** No charge (tax and fees at cost, as designed); a flat share of the tax caught; a yearly rate on it.

**What changes, and for whom.** £1m of tax caught ten years late: no charge, £1m; a 25% charge, £1.25m; 4% a year simple, £1.4m. It falls on anyone whose auction raises the value, including an honest holder who judged low.

**Known** (502c). Holding an old value until shown is worth 74% of the honest tax (present value at 4.74%) with no checks. "Effective check rate" is the yearly chance of being checked and caught.

| effective check rate a year | 0% | 5% | 10% | 20% |
|---|---|---|---|---|
| gain from holding the old value, no charge | 74% | 44% | 29% | 15% |

Checks alone end the gain only if they are certain every year. With a charge it ends at a check rate of 15.5% (25% charge), 8.5% (50% charge) or 23% (4% a year); at 1 or 2% a year it takes 58 to 78%. The model uses a 5% check rate, where none of these charges ends the gain. A holder billed yearly on Route D gains nothing by holding.

**How this sits with what you have ruled.** Delayed declaration is an accepted residual with no late charge (WDT.md 10.1), since the state cannot tell hidden growth from none. An auction charge is narrower: it applies only where an auction has shown a higher value. It still cannot say when the rise happened, so it would have to run from the last declaration.

**Not known.** Real check rates and catch chances (no source). How honest but uncertain holders would respond.

**Cheapest way to find out.** Nothing cheap and reliable before there are data.

**Recommendation.** Keep the council's power and set it to zero. A charge strong enough to matter at a 5% check rate is large and would fall on honest misjudgement too.

## 7. Units for other government bills

**What it is.** Today a fund unit pays WDT only (WDT.md 7.3; ruled 26 December). The idea is to let it settle other taxes or charges too. An OpenAI note of 25 December read units as paying any tax; the later ruling replaces that.

**Choices.** WDT only; named taxes; any government bill.

**What changes, and for whom.**
- **Holders** can use a unit even with no WDT bill, so it is worth more to them, especially to those with refunds and little later WDT.
- **The market price** gets more buyers when it is below the official price, so a discount is likelier to be small.
- **The government** receives a unit where it expected cash. £100 of another tax paid in units is £100 less to spend, and the Treasury becomes a holder, unless the fund buys the unit back (which is a cash call on the long reserve).
- **Retirement** shrinks the use: the taxes it could pay are the ones being retired.

**Known.** Units held outside the state are small in the model: under 2% of supply from year 30 at the 95th percentile (507c), and 0.3 to 0.9% of GDP in years 101 to 300 (510c). How many refunds are taken as units matters a lot for the fund (tier 1 in a: 28% with none, 12% with half, 0% with all).

**Not known.** Whether wider use would raise take-up at all: take-up is an input, not predicted. 514c sets out other levers for it.

**Cheapest way to find out.** It cannot be found from this model. 514c S2 would at least show whether a unit is already worth more than cash to a patient holder; its design figures suggest it may be in the early decades.

**Recommendation.** Leave it at WDT only, and mention wider use in the papers as not designed, if at all.

## 8. How each decile is affected against today

**What it is.** Who pays more or less than now, by wealth. No single figure exists yet: three studies each show a part, on different bases, and they should not be added.

**Choices.** This is a measurement, not a rule. The choice is what to measure: estates at death; the yearly bill against taxes retired once all are gone; or the same along the years of the transition.

**A. Passing wealth on** (515c; single person with a home, one heir, holding doubled, then passed; area rule; tax over holding and passing):

| wealth held at death | WDT | today | difference |
|---|---|---|---|
| D1 to D4 (up to £145,000) | 0 | 0 | none |
| D5 £242,000 | £9,000 | 0 | pays more |
| D7 £490,000 | £47,000 | 0 | pays more |
| D8 £669,000 | £86,000 | £68,000 | £19,000 more |
| D9 £974,000 | £172,000 | £190,000 | £18,000 less |
| D10 £2.05m | £609,000 | £628,000 | £19,000 less |
| top 1% average £4.4m | £1.98m | £1.64m | £340,000 more |
| top 0.1% average £14m | £9.5m | £5.6m | £3.9m more |

A couple leaving to the spouse first pays more than today from D5 up; more heirs means less tax.

**B. A year, once the nine taxes are gone** (434c; scenario a, WDT raising 8% of GDP, households at middle income, saving per year):

| wealth line | D1 to D4 | D5 | D7 | D8 | D9 | D10a | D10b |
|---|---|---|---|---|---|---|---|
| saving (+) or extra (-) | +£16,000 | +£15,600 | +£12,800 | +£10,200 | +£5,500 | +£600 | -£206,000 |

D10a and D10b are the two lines into which the model splits the top tenth; the rich-list lines above them pay far more. 93% of households come out ahead. This **assumes all nine taxes are already retired**, which depends on the fund, and was run before the area rule. Along the way the picture is far weaker: in years 1 to 30 only 10 to 29% of households are ahead at the slower pace tested (21 to 47% at the faster).

**C. WDT paid in life by band** (505c; % of wealth a year, scenario a, years 1 to 30, not against today):

| band | D4-5 | D6-7 | D8-9 | D10 |
|---|---|---|---|---|
| end-point | 0.009 | 0.045 | 0.103 | 0.353 |
| area | 0.005 | 0.043 | 0.098 | 0.355 |

**Your expectation** (small differences low down, growing with wealth) holds for estates in D1 to D4, not evenly above. In the yearly view the lower lines differ a lot from today, in their favour, once the taxes are gone.

**Not known.** One table per decile of everything: tax paid and tax relieved, year by year, on the ruled design; income as well as wealth deciles; the spread inside a decile; who actually gets the benefit of a retired business tax.

**Cheapest way to find out.** After the area question is settled or with both rules: rerun 434c's household study on 508c's design, reporting by decile and by period. It reuses an existing driver.

**Recommendation.** Commission that study before any paper says who gains. Until then quote A and B only with their conditions.

## 9. The corporate levy

Added on your word (26 December): it is not properly modelled. It is not yet in WDT.md section 11.

**What it is.** A levy on the yearly rise in a listed company's market value (WDT.md 9.4). For UK holders it is a payment on account, credited against their own WDT. What the state keeps is the charge on holdings abroad. The fullest description is the legacy paper CORP, which is not a source for the baseline; it is used here only to show what a design would have to cover.

**What the model does.** The recent policy runs (488c, and 505c built on it) use the `tranche` rule with the council's levy top-up on. WDT.md section 12 says "a flat yield unless switched": that is the lever file's default, but these runs switch it. At central settings, on a £100m rise in a company's value:

| holders | share of the company | rate (a judgement unless said) | paid | state keeps |
|---|---|---|---|---|
| UK, credited | 41.2% (measured) | 4% | £1.6m | nil |
| abroad, owner identified | half of the other 58.8% | 15% | £4.4m | £4.4m |
| abroad, owner not identified | the other half | 30% | £8.8m | £8.8m |
| total | | | £14.9m | £13.2m |

That averages about 0.7% of GDP a year before any top-up, and nothing in a year the market falls. With the top-up it reached 1.1 to 1.6% of GDP in years 91 to 100 (505c, the cells inspected, a steeper-curve variant).

**Where it falls short.**

| gap | in the model now | why it matters |
|---|---|---|
| Timing | full from year 1, while corporation tax is still collected | you ruled on 6 December that it is scaled and phased with corporation tax and business rates; a coupling is built (411c) but these runs leave it off |
| Rates abroad and identification | three judged numbers: 15%, twice that, half identified | they set almost the whole receipt; the range for the first alone is 4 to 70% |
| Behaviour | none: no change of domicile, ownership, listing or payout | a 15 to 30% charge on foreign holders invites all four |
| Who bears it | no one: share prices and household wealth are unchanged | the levy and the WDT fall on the same wealth |
| The base | the model's total return on capital, which includes dividends and housing, with market value fixed at 84% of GDP | it overstates the price gain of listed companies |
| UK holders | all identified and credited; no holders in the middle tier (intermediaries) | pensions and funds hold much of the market |
| Not built | share settlement, the timing of credits, buybacks and new issues | cash timing, and ways round |

**Choices.** How to treat it until it is designed: (1) keep it as now and label it; (2) couple it to the retirement of corporation tax, as you ruled; (3) also show results with a much smaller levy, as a bound; (4) design it properly first.

**What changes.** The fund's early receipts, and with them the pace and safety of retiring taxes. It is one of the largest levers in the model: each 1% of GDP of net levy bought about 2 points of retirement pace in a and 4 in b (293c, an older council).

**Known.** Coupled to retirement, the levy averaged 0.12% of GDP over years 1 to 100 against 0.68 from year 1, and paths with a replacement shortfall rose from 17.9 to 22.7% in a (411c, an older council, one seed). Under the tranche rule the levy pays nothing in the years refunds are heaviest, which raised early fund failure in older studies (293c, 301c).

**Not known.** How much the current results (488c, 505c, and 508c to come) depend on the levy starting in full. It has not been measured on the current policy. Company behaviour and incidence have no estimate in the project.

**Cheapest way to find out.** Before 508c runs: add cells on the two central scenarios with the levy coupled to retirement, and one with a small levy. The coupling already exists, so no model change is needed, though whether it runs together with the top-up and current council has to be checked first. Behaviour and rates need research, not runs.

**Recommendation.** Do (2) and (3) in or beside 508c, and treat every figure that rests on the full levy from year 1 as provisional and probably flattering to the fund. Then a design brief for the levy itself: rates abroad, identification, behaviour, incidence.

## 10. One thing noticed on the way

WDT.md 1.3 says there is no one-off levy on existing wealth; 6.3 lists a one-off tax as a possible start-up source (section 4).

## 11. Closing table

"Blocks" means: a paper cannot be written properly until it is settled.

| item | what is needed to settle it | blocks the papers? |
|---|---|---|
| Area or end-point | 508c's results, the end-point qualities written as tests, your ruling | **Yes**: every worked example and figure depends on it |
| Rate ceiling | your judgement; a small study helps | No: state it as a council setting with a labelled illustration |
| Window charges | a ruling on the principle and the rate; levy waits for data | No |
| Start-up source | nothing now; a zero and 2% cell later | No |
| Liquidity facility | design note: lien against loan; demand bound from 508c | No, if described as under design |
| Auction time charge | data; or a ruling to leave it at zero | No |
| Units for other bills | a ruling, or leave as is | No |
| Corporate levy | coupled and small-levy cells beside 508c; research on rates and behaviour; a design | **Yes**, for any fund or pace figure; no if described as under development |
| Effect by decile | a household study on the ruled design | **Yes**, for any claim about who gains; no for the mechanism |

## Sources in the repository

511c (merged while this was written) reran three of 507c's cells after two fixes; the 507c figures quoted here do not change at the precision shown. The other cells, and 510c, were not rerun.

`results/`: 270c, 285c, 293c, 301c, 411c, 412c, 484c, 486c, 488c, 397c, 434c, 446c, 500c, 502c, 505c, 507c, 510c, 511c, 514c, 515c. `project/`: WDT.md, decisions.md, briefs/open/508c; `archive/project/2026-12-26/mechanism-current.md`; `model-specs/corporate-levy.md`; `data/input-register/inputs.json` (I-D7); CORP sections 5 to 7. `project/inbox/from-openai/`: OA-20261208-10, OA-20261225-09, OA-20261226-06. The ceiling table in section 2 is a hand calculation with `model/model_v3/core/schedule.py` and `kernel.assess` (W_min £150,000, k 1); its 90% column equals 505c's hand cases.
