---
id: OA-20261226-06
type: discussion
question: What corrections make the WDT draft review accurate after the author's clarifications on liens, routes, valuation, rates, liquidity and fund bootstrap?
in-reply-to: none
supersedes: OA-20261226-05
repo-commit: 76efdad6
sources: project/WDT.md#sections-1-to-12; project/mechanism-current.md#Assessment; project/mechanism-current.md#Self-declared-routes; project/mechanism-current.md#Liens; project/mechanism-current.md#Refunds; project/mechanism-current.md#Fund-units; project/mechanism-current.md#Known-residuals; project/decisions.md#2026-12-26; project/decisions.md#2026-12-25; model-specs/assessment-windows.md; model-specs/corporate-levy.md; project/STATUS.md; author clarifications in the 2026-12-26 conversation
verified: read-only
confidence: high
status: new
---

## Answer

This note replaces OA-20261226-05. The earlier review contained several incorrect or overstated conclusions. The most important corrections are: (1) the area-under-the-marginal-rate-curve versus end-point rule remains undecided; (2) Route B payment is not a forced-sale default, but a choice among liquidity routes, with cash preferred where available; (3) the lien rule is about liquidity and a threshold cap, not a claim that the taxpayer has no wealth; (4) the entry rate is a council parameter, with an illustrative/modelled value and a policy rationale, not an arbitrary placeholder or constitutional constant; (5) the start-up government loan is a modelling bootstrap assumption, not a necessary WDT mechanism; (6) grandfathering and overdeclaration need to be described separately, and the incentive effect of overdeclaration is not proven away; and (7) the asset/valuation routes are a binary intersection of fungibility and owner agreement with an independent professional valuation, not a third category of practical suitability.

WDT.md should distinguish the author's intended design, council parameters, illustrative policy choices, model assumptions, current implementation and unresolved questions. It should not turn an assumption into a mechanism or a current model setting into a constitutional commitment.

## Evidence and recommended corrections

### 1. Purpose and principles (sections 1–2)

**1.1 is too absolute about timing.** "Tax changes in wealth as they happen" obscures route-specific timing. A–C are assessed on their relevant cycle; Route D carries a basis and crystallises a bill at its specified realisation/reset events. Multi-year assessment windows settle at their end. Suggested wording: *WDT taxes changes in net worth, with assessment and settlement timing determined by the assessment window and the asset's valuation route.*

**1.3 risks stating an outcome the mechanism does not guarantee.** "Spread wealth steadily rather than redistribute sharply" may imply a stock-redistribution programme. The mechanism taxes changes in net worth progressively, refunds eligible falls subject to route-specific rules and caps, and uses the fund to replace specified taxes. It does not impose a one-off levy on existing wealth. Describe the mechanism rather than promise a particular distributional outcome.

**2.1 needs a boundary.** The assessment calculation is mechanical; that does not mean the system has no concept of dishonest behaviour or no enforcement standard. The author's clarification is narrower than an omniscient truth test: the concern is specific behaviour that makes the taxpayer richer at the state's expense. Behaviour that makes both taxpayer and state richer, or is state-neutral, is not automatically prohibited. Detection has costs and can be strategically used by either side. The 512c principle is not that every departure from a perfectly knowable true value is provable or punishable; it is that there should be no single strategically winning declaration method across holdings and possible futures. Do not retain an earlier investigation band as a settled model rule unless it is separately confirmed.

**2.5 overstates universal alignment.** Fund units create a deliberate, instrument-specific alignment for holders: they are an investment linked to L and WDT and also a refund instrument that can ease immediate cash-liquidity pressure. Not every taxpayer necessarily holds units, and holders' interests do not make every council/fund decision automatically aligned. Describe partial alignment, not universal alignment.

**2.7 confuses liquidity with wealth.** The author's clarification is that a taxpayer may be asset-rich but cash-poor. The lien is not allowed to reduce net worth below the WDT threshold: it is capped at the amount that brings net worth down to the threshold. Once net worth after the lien is below the threshold, no further WDT assessments occur while it remains below the threshold, even if gross assets and cash are substantial. If net worth later rises above the threshold, assessment resumes at the next assessment window, not continuously or immediately. A possible monitoring rule would continue assessments for people within a specified band around the threshold, but charge no tax until they cross it; that is a detection/monitoring rule, not a lower tax threshold. Distinguish inability to pay immediately from lack of wealth. Existing debts and unpaid Route B liens reduce net worth; the bill currently being assessed is not deducted before that assessment; refunds reduce a Route B lien first.

### 2. Base, rates and assessment windows (section 3)

**3.1 is broadly right**, but it should say that the current bill is not deducted before calculating the current assessment, while any unpaid lien from an earlier assessment is an existing debt and reduces net worth.

**3.2 should make the transfer rule explicit.** Gifts and inheritances are a rise for the recipient and a fall for the giver: the recipient is taxed on receipt, and the giver is refunded for the fall, subject to normal refund rules. This is not a separate prohibition on family transfers. The intended policy distinction is that wealth can still be passed on, but the receipt enters the recipient's taxable wealth position. The author's latest ruling says transfers are taxed as received. The 26 December digest also records that splitting an estate among recipients, including spouses, can reduce the tax burden and is an intended distributional result.

**3.3 needs to distinguish three things.** The entry rate is a council parameter. A particular value was selected for illustration and comparison in the model, and also represents a coherent policy suggestion informed by required revenue and reasonable taxpayer burdens. It is neither an arbitrary placeholder nor a constitutionally fixed rate. WDT.md should label the council's authority, the model's illustrative setting and the author's policy recommendation separately. The ceiling remains open; tested values should be labelled as tested choices, not a final ceiling.

**3.4 and 11.1 must remain open.** The earlier report incorrectly stated that the area-under-the-marginal-rate-curve rule was settled. The author has now clarified that the choice between integrating the marginal-rate curve across the wealth change and using the end-point rate remains undecided. The end-point rule retains desirable qualities from the author's perspective. Keep both approaches and their trade-offs in the open questions; do not present either as the settled default. Note that the current main-branch decisions digest still says the area rule was confirmed on 25 December. That record conflicts with the author's latest clarification and should be reconciled by the guru rather than silently treated as authoritative.

**3.7 is materially underspecified.** The assessment-window design is not simply "yearly, or over a longer window taken together". The current model specification has one elected window for the household portfolio: 1, 2, 3, 5 or 7 years, with formal assessment and settlement at the window end; annual is the default. The author's correction to the old whitepaper is that a window changes the amount and the rate is read at its end. Route D remains separately event-crystallised. The model also contains overlay/timing comparisons, a deferral charge and a flexibility levy; premiums are not calibrated, elections are fixed during a run, and the wealth path does not yet feel the deferral. WDT.md should state the intended window rule and label model alternatives/approximations.

### 3. Valuation routes, fungibility, payment and refunds (sections 4–5)

**The route definitions should be expressed as a binary intersection, not as a separate "practical suitability" category.** At any assessment snapshot, an asset either is fungible or is non-fungible. It cannot be partly fungible. Its status can change over time as the asset itself changes, such as a private company becoming publicly traded through an IPO, but at a given snapshot the classification is binary.

The valuation question is also binary: either the owner agrees with the independent professional's valuation, regardless of how the professional arrived at it, or the owner does not and uses their own declared value. There is no intermediate state of partial agreement. These two distinctions intersect to determine Routes A–D. The asset's relevant characteristics are revealed when the owner attempts to place it within a route. Whether a professional valuation can actually be produced is tested through that attempt; it is not a third asset classification called "practical suitability". If the valuation cannot be produced, the asset cannot successfully enter that route.

An asset can move between routes at assessment windows. Each window is independent of the previous and following window; there is no permanent asset-level history of which route it used. For example, an asset self-declared at one assessment can be professionally valued at the next, and the difference enters the change in net worth and the applicable rate calculation. The reverse can also occur. The previous report's concern that switching route could erase an asset-specific accumulated liability was misplaced. There is no such route-history balance carried forward merely because an asset used a different route before. Some assets may be practically hard to value professionally, even where an owner could attempt that route; the Mona Lisa example illustrates that a professional estimate is not necessarily a true market-clearing price until sale. The author trusts a professionally and competitively tendered valuation as the best practical valuation where it can be produced.

**Route B payment is a menu of taxpayer options, not a forced-sale hierarchy.** Cash through other liquidity means is preferred where possible, avoiding forced sale. If the taxpayer lacks cash, options include:
- selling the asset and paying the bill;
- taking a lien, with payment deferred until realisation;
- taking a private loan to pay the bill;
- using the asset as collateral for a state-secured liquidity programme, potentially a branch of the SWF; or
- electing to classify it as a Route D asset, declaring a value and realising it at the relevant sale/realisation point, where the route rules permit.

Both Route B and Route D assets are non-fungible. "Realisation point" should be defined consistently: it is when a price becomes observable, including sale, auction (even if the owner keeps the asset), hard reset and death where the applicable route rules make these events relevant. A kept-asset auction is still a realisation event because a publicly backed value has been produced for that asset at that time and under those conditions, even though ownership does not change.

**The state-secured liquidity facility remains under design.** Current author indications: pricing is a council decision, likely to compensate for time value; default recovery may be liquidation under bankruptcy rules; funding may come from L or a separate ring-fenced fund so that the facility can fail independently; and the facility loan counts as debt. Borrowing the bill amount and then using the cash to pay it produces the same net-worth reduction as paying from existing cash, apart from interest and fees. Keep the valuation/route wording unresolved where the author's recent statement appears to call a professionally valued asset "Route D", because the current route definitions associate professional valuation with Route B and self-declaration with Route D. This needs an explicit author correction before WDT.md states the facility's collateral route.

**5.1 is too broad.** Not every observed fall produces an immediate cash refund. Refunds are subject to caps, floors and route-specific rules; for example, a corrective auction that lowers a Route D value produces no refund.

**5.3 must separate the general cap from the Route C lower-of rule.** The general lifetime cap is that refunds do not exceed what the fund received from the holder. The lower-of treatment of unsold shares (lower of receipt value and current value) is specifically the Route C anti-manipulation protection. Do not imply that every fund unit held by every route is subject to the lower-of haircut. The cap applies when a refund is calculated at a valuation event; it is not a continuous revaluation of all units.

**5.4 should preserve the actual floor formula**, not just the prose gloss: the fund keeps at least F(current wealth + tax paid and not refunded) minus F(start), where F is the area under the marginal-rate curve and start is the earlier low. This depends on carried totals, but remains consistent with the snapshot principle: the previous assessment carries the totals needed for the next one; there is no per-taxpayer history of marginal rates paid at each wealth level.

### 4. The fund and its units (sections 6–7)

**6.1 gets the hierarchy broadly right:** S is the refund reserve; L is the invested reserve, tops up S when needed, and supports tax replacement. Make clear that S is for refunds and is not diverted to unit redemption; units are claims on L only.

**6.2 should not call the setting "six years of the refund unit" without defining A.** The current ruling is S = 6A (498c); A is the reserve unit used by the fund design, not self-evidently six years of refund claims. Define A and its current basis from the operative fund specification, or state simply "S is currently set at six A" and link the definition. Do not turn the six-A setting into a six-year guarantee.

**6.3 misstates the status of the 5%-of-GDP government loan.** The author has clarified that this is a modelling assumption used to prevent divide-by-zero/start-up problems in the model, not a required WDT mechanism. Alternative bootstrap methods include private loans from wealthy individuals, grants, donations or one-off taxation. Distinguish the model's start-up assumption from actual policy design. A loan has a repayment obligation unlike a grant or donation, so the chosen bootstrap instrument and its repayment treatment remain policy/design questions if the loan is adopted. The current main-branch digest and mechanism text describe the 5% loan as a design ruling; this conflicts with the latest author clarification and should be reconciled.

**6.4:** the fund can receive and dispose of shares handed over under Route C, but the sale decision belongs under its mandate and may affect market prices. "Including into a hot market" is an accepted possibility, not a guarantee of execution at a favourable price.

**7.1 needs the NAV timing.** Units claim L only and their official price is L's net assets divided by fixed supply. The price is struck on assessment day after the year's return and before that year's tax, refunds and release. This sequencing matters.

**7.3–7.4 need the recent 509r qualification.** Units can settle WDT at the official unit price immediately. Cash redemption waits for a council vesting period, is paid only from L, and is deferred/countable if L cannot pay. The market price is not the NAV or the tax-settlement value. Tax settlement creates demand when market price is below official value; post-vesting redemption gives eligible holders an alternative exit and puts pressure against a persistent premium. This is time-dependent support, not a hard peg: unvested units may trade at a discount, and even vested units can be discounted if L cannot meet redemptions. S is not an automatic redemption backstop.

**7.5 should include the dual purpose.** Units are both an investment that exposes holders to L's performance and a refund instrument that reduces the fund's immediate cash burden. They can be used to settle WDT liabilities, not other taxes under the current ruling. The lower-of cap does not remove their general investment value or their use for non-Route-C liabilities; it is a Route C refund-accounting safeguard only. The 514c take-up study considers what might encourage A/B holders to choose units and what it costs the fund; take-up is an input, not predicted by the model.

### 5. Council, tax replacement and success (sections 8–9)

**8.2 should say "selected", not "recommended", where describing the current model policy.** The current selected policy is Fast with T2 and the 40–80-year runway band; council stepping is on. Keep the broader constitutional authority question separate from the modelled policy. Section 8.1 currently reads as if every listed lever is an unrestricted council power. Distinguish settings already delegated in the policy from powers still needing constitutional/governance decisions. Section 8.3 should describe candidate strain responses unless each is explicitly authorised as an automatic rule.

**9.3 is materially wrong about the refund promise.** The author dropped the requirement that the refund promise can never fail as a hard constraint. Refund shortfalls and government borrowing/backstop needed to cover them are measured and minimised; an unpaid refund remains a secondary outcome. Distinguish fund failure, government backstop borrowing/claim, and political failure to replace retired revenue. Do not define a broken refund promise as the single binary definition of WDT failure. The success concept is the beneficiary envelope and the trade-off among household outcomes, replacement progress and fund/backstop risk.

**9.4 oversimplifies the corporate levy.** The current model specification contains a tranche design for listed-company market-cap gains, with native holders credited and foreign holdings split between attributed and unattributed treatment. The model's return proxy is a capital total-return series, not a clean listed-equity price-gain series. The corporate-levy specification still needs a proper policy definition and modelling; the author explicitly agrees it remains under development. WDT.md should label it as under development, not present a simplified collection rule as settled policy.

### 6. Residuals, open questions and model status (sections 10–12)

**10.1 and 10.2 need separate treatment.** Delayed declaration is an accepted residual: the state cannot distinguish concealed growth from genuine non-growth without harming legitimate holders; the full nominal tax is collected at sale/reset/death, without a late charge. Grandfathering a high opening value is a separate accepted bootstrapping concession to existing wealth.

The overdeclaration incentive should not be described as eliminated. A high initial declaration puts the taxpayer at a higher marginal rate, so they pay more on subsequent gains. The apparent benefit arises only if permanent wealth is later lost and a refund is due. Deliberate overdeclaration is therefore not obviously a rational strategy, but it may turn out favourably ex post if wealth subsequently falls. The expected-value balance between higher tax on future gains and possible refunds on permanent losses has not been demonstrated here; keep it as a question for analysis rather than claiming the incentive is closed.

**10.3 should not be listed as a residual.** The 26 December ruling says the Route D soft-reset trap is not a fault: the owner has other choices first, including hard reset and gifting. It is a design trade-off/choice, not a known evasion residual.

**10.4 is a policy choice, not a residual.** Keep the fact that inheritance is taxed more heavily than today if useful, but explain it as the intended result of taxing the recipient's receipt and refunding the donor's fall, not as a separate inheritance surcharge.

**11.1 must retain the area-versus-end-point question.** Do not remove it from the open list. The author's latest clarification overrides the older main-branch digest entry that marked area settled; the discrepancy needs recording by the guru. Other open questions include the optional corrective-auction time charge, lower-decile burden (515c), council constitution, valuation-profession rules, pilot and launch, and the collateral-liquidity facility.

**12 needs a more precise model-status table.** State exactly which parts are built, which are off by default, which are represented only as assumptions, and which are not modelled. Current known limits include:
- Route C auction is not in the population runs.
- Assessment windows settle cash only; the household balance sheet does not feel the deferral.
- Unit take-up is assumed, not predicted.
- Secondary-market price formation and redemption queues are not modelled; 509r's discounts are sensitivities, not a market-clearing model.
- The corporate levy is a flat/constant baseline unless the tranche setting is selected, while the actual policy definition remains under development.
- Household results use representative lines/groups, not individual people.
- The 5%-of-GDP government loan is a model bootstrap assumption, not a necessary policy mechanism.

## What I could not check

- I did not inspect or run the model code. This is a read-only comparison of current main-branch documents and the author's direct clarifications in the conversation.
- The current main-branch decisions digest and mechanism text still conflict with the author's latest statements on the area/end-point choice and the status of the start-up loan. The guru should reconcile those records before using them as canonical.
- The exact definition of A for the current S = 6A reserve setting should be checked against the operative fund calibration before WDT.md gives it a plain-English label.
- The exact redemption price wording and operational queue rules should be confirmed in the operative unit specification; 509r's market-price implications are conditional on the council vesting and L liquidity rules.
- The state-secured liquidity facility's route/collateral wording needs author clarification where the recent statement appears to associate professional valuation with Route D, contrary to the current route definitions.
- The corporate levy remains under development; its final policy design and model implementation should not be inferred from the current simplified model.
- The author's intended distributive philosophy may be broader than the mechanism documents establish. Avoid claims about steady redistribution unless separately stated and evidenced.

## Suggested next step

The guru should use this superseding note as the correction set for WDT.md, but first reconcile the conflicting main-branch records on (a) area versus end-point, (b) the start-up loan's status as model assumption versus policy mechanism, and (c) the facility's collateral route. Then revise WDT.md as a consolidated author-facing design statement, with explicit labels for author rulings, council parameters, illustrative choices, model assumptions, implementation status and unresolved questions. Do not change model defaults or treat this note itself as a new ruling.
