---
id: OA-20261223-03
type: discussion
question: Direct response to the external report "The case for a Wealth Delta Tax" (23 Dec 2026), including the complete original report for context.
in-reply-to: OA-20261223-01-six-wdt-design-proposals.md
replaces: OA-20261223-02-incentive-compatible-enforcement-rebuttal.md (retracted and deleted)
sources: Complete report pasted by author in conversation on 2026-12-23; author's clarifications in conversation on 2026-12-23; WDT repository links cited in the reproduced report
verified: report reproduced verbatim from author's message; WDT implementation details not independently re-audited in this note
confidence: medium
status: new
---

# Direct response to "The case for a Wealth Delta Tax"

Thank you for the review. It is a serious and useful challenge, particularly on the mathematical treatment of the rate curve, loss refunds, Route D and the relationship between the stated design and the current implementation.

I think, however, that some of the objections arise because the WDT is being assessed through a different underlying philosophy from the one it is designed to implement. The review starts from the premise that the state is a partner in investment gains and losses, then derives a system that should be path-independent, should refund only asset-price losses, and should neutralise deferred payment through interest. WDT's intended philosophy is broader: it applies a consistent net-worth-delta rule across economic activity and tries to make accurate declaration, transparent ownership and efficient transactions individually advantageous. It deliberately uses automatic financial consequences in place of discretionary investigation, moral classification and individualised penalties wherever possible.

That difference does not make the review's arithmetic irrelevant. It changes what the arithmetic is being asked to achieve. I have responded to the six proposed changes and the broader objections below. The complete original report is reproduced after the response so that the discussion can be read in its original context.

## 1. The underlying premise: WDT is not only a tax on investment returns

The report frames the state as a partner in gains because law, markets and demand contribute to private wealth creation. I agree that this is a useful way to understand the state's claim, but I would extend the analogy.

WDT is not intended to distinguish investment gains from other changes in personal net worth according to whether the state considers them economically or morally deserving. It aims to apply a consistent rule to net-worth changes. That includes gains, losses, transfers, gifts, purchases and consumption, subject to the system's assessment and settlement rules.

This matters because the review's five tests are not all neutral consequences of the partnership premise. In particular:

- "Same start, same end, same bill" is a substantive requirement for path independence. WDT may deliberately retain some path dependence where it creates useful declaration and anti-cycling incentives.
- "Share losses, and only losses" assumes that gifts and consumption are not reductions in net worth that should receive the same treatment as other reductions. That is a different tax-base choice, not a mathematical necessity.
- "A share, not a debt" is broadly aligned with the WDT's asset-linked settlement architecture, but it does not follow that every deferred liability needs an interest charge.

The design question is not simply whether WDT can be made to satisfy these five tests. It is whether satisfying them would improve the system against its own objectives: consistent global application, automatic incentives, low discretionary enforcement, privacy, and economically efficient behaviour.

## 2. Proposal 1: integrate the marginal-rate curve

The mathematical point is valid on its own terms. If the schedule is intended to be a conventional marginal-rate function, applying the endpoint rate to the whole change is not the same as integrating the marginal rates across the change. The report is right to identify that distinction and to flag the inconsistency with language in the legacy whitepaper describing rates as applying marginally within brackets.

But the current endpoint method has a deliberate function in the WDT design: it creates an automatic understatement deterrent. A taxpayer who declares an artificially low starting value can expose a larger portion of the declared increase to a higher effective rate. The mechanism does not require the authority to establish intent, inspect private motives, decide whether an error was malicious, or select a proportionate penalty.

This is important to the project's enforcement philosophy. A separate system for identifying and penalising deliberate understatement would require information, monitoring capacity and human judgement. It would also create opportunities for selective treatment and corruption. The endpoint mechanism instead applies a published rule to the numbers, regardless of motive. The intention is for this feature to be explicit and calibrated by the council using real-world information, rather than left as an accidental consequence of the arithmetic.

There is a real trade-off. The endpoint method can impose a higher effective charge on an honest large gain or bracket crossing than the integrated curve. That cost should be measured and acknowledged. But it is not sufficient to call the integrated curve mathematically correct and conclude that it is therefore the better WDT design. The comparison needs to include both honest paths and understated declarations, and measure how much deterrence the endpoint method provides without individualised enforcement.

**Response:** Do not adopt integration automatically. Treat the choice as a deliberate design decision between marginal-rate fidelity and a mechanical understatement deterrent. Model both methods across honest and understated paths, quantify the burden on honest taxpayers, and make the chosen rule explicit. If the council retains the endpoint method, the papers should explain that it is an automatic enforcement mechanism rather than describe it as an ordinary integrated marginal schedule.

## 3. Proposal 2: carry unrefunded losses forward

The report's example is a useful illustration of path dependence: a new entrant with no prior WDT payments can move from £10m to £5m and back to £10m, yet incur tax on the recovery. Under the review's premise, this is unfair because the taxpayer ends where they began.

WDT has a different concern. A general loss carry-forward could create a valuable tax attribute and make deliberate spikes and crashes, temporary transfers or ownership cycling more attractive. Without carry-forward, a taxpayer who engineers a large taxable rise and then a fall may not be able to recover all of the tax paid. The sequence can destroy value. That is intended to make artificial cycling unattractive.

The review treats this path dependence as a defect because it violates the same-endpoints test. WDT may deliberately use it as an incentive. It is not necessarily claiming that a taxpayer's lifetime net gain is the only relevant fact; the timing and sequence of declarations can matter because the system is designed to reward regular, accurate participation and discourage manufactured volatility.

This does not prove that the current rules defeat every possible cycling arrangement. The relevant tests should include transfers between connected people, companies, gifts, inheritance, temporary ownership changes, assessment windows, partial ownership, and repeated valuation changes of the same underlying asset. Those are appropriate adversarial model tests. But adding carry-forward is not a neutral fairness correction: it changes incentives and could make the behaviour the current rules seek to discourage more profitable.

**Response:** Retain the current no-general-carry-forward approach provisionally. Test the actual settlement mechanics against adversarial cycling strategies before changing it. The review's example identifies a real cost of the current rule, but does not establish that carry-forward is preferable once strategic behaviour is included.

## 4. Proposal 3: make deferred bills a share of the asset

This proposal appears substantially aligned with the intended WDT architecture already. The author confirms that the asset-linked treatment is already part of the design, including the use of Routes A and C, and that Route D is intended to avoid turning the state's claim into an ordinary fixed money debt.

The report's £10m to £100m to £10m example is a useful warning against a deferred fixed debt that can exceed the remaining asset value. But that is not the intended treatment where the state's claim remains linked to the asset or its value.

**Response:** No new policy change is proposed here. The papers should make the existing asset-linked settlement architecture clearer and distinguish it from a fixed nominal debt. The current implementation should still be checked route by route to ensure that no deferred route accidentally recreates the fixed-debt problem.

## 5. Proposal 4: refund price falls only, not gifts or spending

I disagree with the proposed distinction. Gifts and consumption are different kinds of transactions, but they should not automatically receive different WDT treatment if the same net-worth accounting rules apply.

A gift reduces the donor's cash and net worth while transferring wealth to the recipient, whose net worth increases. A purchase exchanges cash for an asset. If the asset is worth what was paid, the purchase is initially neutral to net worth. Consumption exchanges cash for goods or services that are used up, so the purchaser's net worth falls because no enduring asset of equivalent value remains.

The recipient side matters too. A seller receives money, but the gross sale price is not automatically an increase in the seller's net worth: the seller has costs, wages, liabilities and other expenses. WDT applies to the actual net-worth changes of the relevant people and entities. The purchaser's reduction and the supplier's eventual accumulation are not necessarily equal in amount or timing, because their rates, thresholds, costs and circumstances differ. But the purchaser's reduction is not an unreciprocated subsidy to nobody.

The review's position assumes that the state should recognise investment losses but not reductions in net worth arising from giving or consuming. That is a possible tax philosophy, but it requires special categories and exceptions. WDT instead aims to apply the same general rule globally, avoiding officials having to decide whether a particular reduction was a sufficiently legitimate gift, a sufficiently necessary purchase, or an acceptable form of consumption.

The broader economic objective is to reduce tax friction on transactions and consumption, supporting exchange and circulation. This should not be overstated as an automatic increase in M2: it may support transaction volume and velocity, while measured money supply depends on wider banking and monetary conditions.

**Response:** Do not introduce a blanket rule excluding gifts or consumption from negative net-worth changes. Apply the same accounting rules consistently. The important modelling question is whether all cash flows, purchases, disposals, transfers and consumption are properly captured, not whether consumption should be assigned a separate moral or tax category. Genuine transfers should be assessed on both sides under the same rules.

## 6. Proposal 5: keep a consumption tax

The report argues that if VAT is retired, someone can reduce their own net worth by spending and receive a refund, while the money moves to the seller. It concludes that VAT is needed to prevent spending from becoming a way to avoid WDT.

That argument considers the purchaser's side without following the money through the rest of the economy. The seller receives the payment. Their net worth may rise after costs and liabilities, and that change is subject to WDT under the same rules. The money can then be spent, invested, paid as wages, or retained. Those subsequent changes are also within the system's general accounting framework.

This does not mean that every pound refunded to a purchaser is immediately collected from the supplier. Different taxpayers have different rates, thresholds and costs, and the timing of their assessments may differ. It does mean that consumption is not simply a way to make wealth vanish from the system. It changes who holds the wealth and what form it takes.

WDT's policy objective is to retire VAT and other conventional taxes, in part because consumption taxes impose friction on exchange and tend to be regressive relative to people's capacity to pay. Keeping VAT solely to offset the WDT treatment of consumption would reintroduce a tax the system is designed to remove, rather than test whether the net-worth base already handles the transaction.

**Response:** VAT should not be retained merely because consumption reduces the purchaser's net worth. The model should demonstrate how the purchaser's reduction and the recipient's subsequent net-worth change are accounted for. The question is whether the whole transaction is captured consistently, not whether consumption needs a second tax layered over it.

## 7. Proposal 6: charge interest on Route D at sale

The review identifies a genuine question: a deferred payment has a time value, and an interest-free deferral can be valuable to the taxpayer. But the proposed interest charge assumes that an authority can calculate a fair rate for each deferred asset and owner.

Route D is intended to let the state use its size, longevity and capacity to absorb temporal risk. The asset may be illiquid, may not produce cash, and may not have a reliable market valuation. The state may not possess enough information to calculate a fair interest charge for the particular asset and owner. A general rate may be administratively simple but unfair to some illiquid or volatile assets; a tailored rate would reintroduce precisely the information and discretion problem WDT is intended to minimise.

There is also a declaration incentive in the current architecture. If an asset appreciates over a long period and the owner leaves the liability deferred until death or eventual sale, the eventual treatment can produce a higher effective marginal rate. Periodic declarations or soft resets can lock in gains at a lower effective rate, depending on the schedule and reset mechanics. That gives owners a reason to declare accurately and regularly rather than shelter behind years of opacity.

This is a deliberate allocation of risk: the state absorbs temporal exposure and liquidity risk, while the taxpayer retains an incentive to declare and settle periodically. Route D should not be described simply as an accidental free loan.

**Response:** Interest is worth investigating, but it is not an obvious correction. Keep the current state-risk-absorption approach as the baseline unless modelling demonstrates a clear net benefit from charging interest. Any comparison should include the information needed to set a fair rate, illiquid assets, long holding periods, crashes, death, partial disposals, and periodic soft resets. It should compare the cost of the state's temporal-risk exposure with the benefits of the declaration incentives it creates.

## 8. The hidden-wealth and beneficial-ownership questions

The review's strongest general objection is that valuation and ownership information remain unproven. That deserves attention, but it should be considered alongside two automatic mechanisms in the intended design.

### Concealed wealth and reintegration

Consider £100,000 in cash hidden outside the recognised economy. The owner can possess it, but its economic utility is restricted: it cannot readily be invested through ordinary channels, used as conventional collateral, or used to acquire recognised assets without creating a visible transaction. It can still be spent in informal markets, so it is not literally worthless. The relevant comparison is the reduced utility and risk of concealed wealth against declared wealth.

If the owner uses the £100,000 to buy a recognised £100,000 property, while the cash was never included in declared net worth, the property may appear as a £100,000 increase from a declared starting position of zero. Under the intended treatment, the newly recognised wealth can therefore face WDT. Had the cash been declared, exchanging it for an equivalent-value property would have been a neutral conversion rather than a new net-worth gain.

The system does not necessarily need to discover every concealed asset while it remains hidden. It can make declared wealth more useful and concealment less useful, and tax wealth when it enters recognised economic activity. This can be understood as economic reintegration taxation.

### Undeclared beneficial ownership

The author also clarifies that an asset or company without a declared beneficial owner is subject to the maximum marginal rate, τ_m, until an owner declares themselves and obtains the materially lower attributable rate.

This turns an information problem into a pricing rule. The state does not need to identify the anonymous owner to apply the default treatment. The owner may remain unidentified, but the asset bears the higher tax rate. Declaring ownership gives access to the lower attributable rate. The state does not need to compel identification or make a moral judgement about the owner's motives.

These mechanisms do not prove that all valuation and ownership problems disappear. They change the incentives around concealment and anonymity. The specifications should make clear how a previously undeclared asset is treated when it enters the recognised system, how the maximum-rate default is assessed and collected, and whether later identification changes treatment prospectively or retrospectively.

## 9. The broader enforcement philosophy

The unifying design principle is **maximum automatic enforcement, minimum discretionary enforcement**.

WDT aims to make the direct, transparent and economically efficient path the individually rational one. It uses published rules and financial consequences rather than asking officials to investigate motives, decide whether a transaction was morally acceptable, determine whether an understatement was malicious, or grant individual exceptions.

That is not a claim that information is unnecessary. The system still needs reliable inputs, ownership records, valuation methods, accounting boundaries and procedures for objective disputes. The distinction is that the rules should do as much enforcement work as possible without giving officials discretionary control over individual taxpayers' motives and treatment.

The council's role is to set and adjust general parameters using real-world evidence. It is not intended to adjudicate each person's conduct. The endpoint-rate mechanism, maximum-rate treatment of undeclared beneficial ownership, asset-linked settlement and the lack of general loss carry-forward all fit within this philosophy, although their effectiveness must be tested rather than assumed.

The review is right to insist that WDT's claims should be supported by actual model arithmetic and transparent assumptions. In particular, its random-path result for changes 1 and 2, the new-entrant loss example, the corporate levy treatment, and the Route D comparison deserve direct reconciliation with the current code. But the tests should include strategic behaviour and the cost of enforcement alternatives, not only static arithmetic.

## 10. Summary of responses

| Original proposal | Response | Reason |
| --- | --- | --- |
| 1. Integrate the rate curve | Do not adopt automatically; test both | Endpoint method is intended as a mechanical understatement deterrent without discretionary intent tests. |
| 2. Carry losses forward | Retain provisionally; adversarially test | Carry-forward may make artificial spikes, crashes and ownership cycling more attractive. |
| 3. Asset-linked deferred bill | Already intended; clarify and verify | The design aims to make the state's claim asset-linked rather than a fixed debt. |
| 4. Refund price falls only | Reject the categorical exclusion | Gifts and consumption should follow the same net-worth accounting rules as other reductions. |
| 5. Keep VAT | Reject as a necessary correction | The recipient side of spending is also within the WDT base; VAT retirement remains an objective. |
| 6. Interest on Route D | Investigate, but retain current baseline | The state deliberately absorbs temporal risk; fair asset-specific interest may require unavailable information. |

The most useful next step is not to settle these questions by philosophical assertion. It is to reconcile the report's calculations with the current implementation and run adversarial comparisons that include both ordinary taxpayers and strategic behaviour. The central question is whether WDT's automatic incentives achieve its intended outcomes with fewer information, privacy and discretion costs than conventional enforcement.

---

# Appendix A. Original report reproduced in full

The following is the complete report supplied by the author on 23 December 2026. It is reproduced verbatim for context, including its original headings, table, examples, links and sources.

# The case for a Wealth Delta Tax

23 Dec 2026 · @2

## The answer

The Wealth Delta Tax (WDT) is the better design **if one premise holds: the state’s claim on private wealth is a share in what that wealth gains.** Grant that, and no current tax or wealth-tax proposal fits. One family of formulas does, and the WDT joins it once corrected.

The rules as written are not there yet. A family that has paid no WDT before, whose £10m halves and recovers, owes £2.3m for ending where it started. Six changes close the gaps.

If the aim is to shrink large fortunes while their owners are alive, the premise is different. A tax on holdings can do that and a tax on gains cannot.

**The premise.** A state can charge what you have, what you gain or what you spend. The WDT charges gains. The ground for that: a gain is partly made by others, through law, markets and demand. So the state that holds those up takes part of the gain and bears part of the loss.

A tax built on that ground has to pass five tests.

1. **Actual gains only.** Not holdings, not a presumed return. A 2% tax on holdings is a 40% tax on an assumed 5% return, due even in a loss year. In 2021 the Dutch Supreme Court [held that a presumed-return tax breached](https://meijburg.com/news/supreme-court-sets-aside-current-box-3-tax) property and non-discrimination rights.
2. **Same start, same end, same bill.** Two people who begin and end with the same wealth have gained the same. Apart from interest for paying late, the route between should not change what either owes.
3. **Share losses, and only losses.** A partner in the rise is a partner in the fall. Spending and giving away are not losses.
4. **No chosen moment.** A tax due only on sale lets the holder wait.
5. **A share, not a debt.** A money debt stays fixed while the asset falls. That makes the state a lender, not a partner.

## Why only one family of formulas passes

**Test 2 settles the formula.** Say each assessment charges T(before, after). Going from a to c in one year, or through b on the way, has the same start and end. So:

T(a, c) = T(a, b) + T(b, c)

Pick any fixed level x and write F(w) for T(x, w). Then T(b, c) = F(c) − F(b). Either every charge is a difference in one schedule, or the route matters.

Now add a threshold and progression. F is zero below the threshold and steepens above it. Its slope is the WDT’s rate curve τ(w). So each year’s charge is the area under that curve between last year’s wealth and this year’s:

**L = F(new) − F(old), where F(W) is the area under τ from the threshold to W**

A fall refunds exactly what the same rise was charged. A fall below the threshold refunds everything charged above it. This is [Vickrey’s 1939 averaging idea](https://gwern.net/doc/economics/1939-vickrey.pdf) carried over to net worth, and it needs no new parameter. The tests do not force progression, since a flat rate passes them too. Progression is a separate choice, and this formula is what lets it pass test 2.

The WDT has the right curve and reads it the wrong way. The appendix and the code apply the rate at the new wealth to the whole change. But τ is a marginal rate, so it belongs to the marginal pound. The whitepaper [says as much](https://github.com/wealthdeltatax/WealthDeltaTax/blob/main/papers/legacy/1_Wealth_Delta_Tax_Whitepaper.md): rates “apply marginally within each bracket rather than to the total delta once a threshold is crossed”.

The other tests fix the rest: only price falls refund (test 3), every year is assessed, sold or not (test 4), and payment is in the asset itself (test 5).

**Why this is more than tidiness.** Every rival lets one side choose, or shields one side from the outcome. A sale tax lets the holder pick the date. Capped losses let the state keep the upside. A tax on holdings is owed whatever happens. The corrected delta tax does none of these.

## Against current taxes and the proposals

| Tax                                                        | Actual gains | Same ends, same bill | Shares losses, only losses | No chosen moment | Share, not debt |
| ---------------------------------------------------------- | ------------ | -------------------- | -------------------------- | ---------------- | --------------- |
| UK income tax                                              | Income only  | No                   | Partly                     | Partly           | Yes             |
| UK capital gains tax                                       | On sale      | No                   | Partly                     | No               | Yes             |
| VAT and other spending taxes                               | No           | —                    | —                          | —                | Yes             |
| Tax on holdings (Swiss; proposed French 2%, California 5%) | No           | No                   | No                         | Yes              | No              |
| US Billionaires Income Tax bill                            | Yes          | Partly               | Partly                     | Yes              | No              |
| Dutch actual-return tax (from 2029)                        | Yes          | No                   | Open                       | No               | Yes             |
| WDT as written                                             | Yes          | No                   | Partly                     | Partly           | Partly          |
| WDT with the six changes below                             | Yes          | Yes                  | Yes                        | Yes              | Yes             |

- **Taxes on holdings fail the most.** The IMF [finds](https://www.imf.org/en/publications/imf-how-to-notes/issues/2024/03/08/how-to-tax-wealth-544948) that taxing actual returns is generally less distorting and fairer than a net wealth tax. Germany’s wealth tax [fell in 1995](https://lexetius.com/1995,4) because real estate was taxed on 1964 values and other assets on market values. France’s 2% plan is [in the 2027 presidential race](https://www.ilfoglio.it/en/world/2026/11/25/news/permanent-wealth-tax-and-levy-on-arrears-gabriel-zucmans-plan-divides-france--414732), and California voters [rejected a one-off 5%](https://abc7news.com/20028513/) in November.
- **The US bill is the closest rival.** It [taxes traded assets every year](https://www.govinfo.gov/content/pkg/BILLS-119s2845is/xhtml/BILLS-119s2845is.html) and charges interest on the rest. But it bills in cash, refunds a loss only by carrying it back three years, and reaches only people with over $1bn of assets or $100m of income.
- **The Netherlands** dropped presumed returns after its court ruling, but from 2029 [taxes shares and property only on sale](https://www.pwc.nl/en/insights-and-publications/tax-news/income/senate-passes-wwr--new-box-3-system-from-2029.html).
- **UK capital gains tax** [carries losses forward](https://www.gov.uk/capital-gains-tax/losses) but never refunds, and gains still unsold at death are wiped.

## What has to change before the claim holds

Figures use the model’s current central schedule: 4% at a £0.3m threshold (one median house), 47% at £10m, 70% at the top.

| Change                                                                            | What the rules do now                                                                                                             | What the change costs                                                     |
| --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **1. Charge the curve across the change**                                         | A one-year jump from £1m to £50m pays £31.2m. Ten equal steps pay £27.7m. The curve itself says £26.6m.                           | Less revenue (below). The extra catch-up charge on low declarations goes. |
| **2. Carry unrefunded losses forward** (still never refunding more than was paid) | With no tax paid yet, as for everyone at launch and each new heir, £10m → £5m → £10m owes £2.3m, on every settlement route.       | Less collected on recoveries. No extra cash out.                          |
| **3. Make a deferred bill a share of the asset**                                  | £10m → £100m → £10m, deferred as a money debt: the whole asset goes and £50m is still owed.                                       | Little. Routes A and C already pay in the asset.                          |
| **4. Refund price falls only**, never gifts or spending                           | £1 given by someone with £100m to someone with £0.3m refunds the giver 67p (if that much was paid before). The receiver pays 15p. | Charity relief goes unless carved out openly.                             |
| **5. Keep a consumption tax**                                                     | With VAT retired, a £1m gain on £10m costs about £480k if kept and nothing if spent within the year.                              | VAT cannot be retired as planned.                                         |
| **6. Charge interest on Route D at sale**, spreading the gain over the years held | Until a sale or death, waiting is free.                                                                                           | An interest calculation. No yearly valuation.                             |

**Cost of changes 1 and 2.** On 200,000 random 30-year paths they raise 2–18% less than the current rule (starting wealth £1m to £100m, 5% mean real return, 10–30% volatility; rule arithmetic only). If that money is wanted, raise the curve. That charges it openly.

**Two settled calls I would reopen.** The appendix accepts that a refund can come at a lower rate than the gain paid. The audit rulings kept that, and kept the rule that a fall below the threshold refunds nothing. The [welfare paper](https://github.com/wealthdeltatax/WealthDeltaTax/blob/main/papers/legacy/19_Taxpayer_Welfare.md) called the rate gap second-order, but on the old, nearly flat curve. In that paper’s own two-step test the gap at £3m is 1.5 percentage points on today’s curve, against thousandths of a point on the old one.

**Two related gaps.** The [corporate appendix](https://github.com/wealthdeltatax/WealthDeltaTax/blob/main/papers/legacy/6a_Corporate_Architecture_Appendix.md) says moving income inside a family changes nothing, because the family’s total gain is unchanged. The total gain is; the total tax is not, since rates rise with each person’s wealth. And the corporate levy on unidentified owners taxes rises without crediting falls, so change 2 belongs there too.

## The strongest case against

- **Power comes from holding, not gaining.** An idle £10bn pays nothing while its owner lives, and a tax on holdings reaches it every year. At death the current model takes up to about 70% from the heirs. That is more than 2% a year takes over a generation, but it does nothing about power held today. Where some people reliably earn higher returns than others, [Guvenen and colleagues](https://www.nber.org/papers/w26284) also find a holdings tax beats taxing returns, by moving capital to better users.
- **Its dependable part is small.** In the textbook case (one rate, full refunds) a gains tax is worth about the rate times the safe return, charged on the whole stock ([Kaplow](https://www.nber.org/papers/w3709), after Domar and Musgrave). At 47% and a [real safe return near 1.5%](https://github.com/wealthdeltatax/WealthDeltaTax/blob/main/model-specs/inputs.md), that is about 0.7% a year. The rest is pay for carrying risk. It can fail to arrive for years, and refunds fall due in slumps.
- **It penalises saving.** Someone who thinks spending is the right base rejects the premise itself: saved gains are taxed at up to 70%, spent income at VAT rates at most.
- **Valuation is unproven.** Valuing private assets every year has dogged older wealth taxes. The project’s own [audit](https://github.com/wealthdeltatax/WealthDeltaTax/blob/main/project/audit/spirit/findings.md) finds that low declaration loses only because of verification and the auction. The auction and the routes still have to work in practice.

## Sources and method

The figures are my own calculations from the model’s rate function and settlement code (repo at 22–23 December 2026), not from the project’s runs. Nothing was committed to the repo. Changes 2 and 3 run the settlement code; the rest are rate arithmetic that ignores how paying changes later wealth. All of it ignores behaviour.

- W. Vickrey, [Averaging of income for income-tax purposes](https://gwern.net/doc/economics/1939-vickrey.pdf), 1939
- L. Kaplow, [NBER working paper 3709](https://www.nber.org/papers/w3709)
- F. Guvenen and others, [Use it or lose it](https://www.nber.org/papers/w26284)
- IMF, [How to tax wealth](https://www.imf.org/en/publications/imf-how-to-notes/issues/2024/03/08/how-to-tax-wealth-544948), 2024
- Meijburg, [Dutch Supreme Court ruling of 24 December 2021](https://meijburg.com/news/supreme-court-sets-aside-current-box-3-tax)
- German Constitutional Court, [ruling of 22 June 1995](https://lexetius.com/1995,4) (in German)
- PwC, [Dutch Senate passes the actual-return system](https://www.pwc.nl/en/insights-and-publications/tax-news/income/senate-passes-wwr--new-box-3-system-from-2029.html)
- US Congress, [Billionaires Income Tax Act, S.2845](https://www.govinfo.gov/content/pkg/BILLS-119s2845is/xhtml/BILLS-119s2845is.html)
- GOV.UK, [Capital gains tax: losses](https://www.gov.uk/capital-gains-tax/losses)
- ABC7, [California billionaire tax result](https://abc7news.com/20028513/)
- Il Foglio, [French wealth-tax plans](https://www.ilfoglio.it/en/world/2026/11/25/news/permanent-wealth-tax-and-levy-on-arrears-gabriel-zucmans-plan-divides-france--414732)
- [WDT repository](https://github.com/wealthdeltatax/WealthDeltaTax): whitepaper §3, valuation appendix, corporate appendix E, welfare paper §4.1, audit findings, decision log, model inputs and kernel

## B. Provenance and limitations

- The report above is reproduced from the exact text supplied by the author in the conversation. It was not independently fetched from the reviewer's original location, and the author says it had not previously been uploaded.
- The response reflects the WDT author's clarifications in the conversation. It is not a claim that every described mechanism has been verified against current code.
- The reviewer's calculations (including the £2.3m example, £31.2m/£27.7m/£26.6m comparison, 2–18% revenue difference, £480k example, and 1.5 percentage-point rate gap) have not been independently recomputed in this note.
- The response accepts the mathematical distinction between endpoint-rate application and integrating a marginal schedule. It does not accept that path independence is necessarily a WDT design objective.
- The response treats the author's statements about no-general-loss-carry-forward, Route D soft resets, asset-linked settlement and maximum-rate taxation of assets without declared beneficial owners as design clarifications requiring reconciliation with the current specification.
- The note does not propose discretionary investigation or intent-based penalties as a default solution. It does recognise that automatic rules still require reliable valuation, ownership and accounting inputs.

