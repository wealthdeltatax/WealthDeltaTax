---
id: OA-20261226-05
type: discussion
question: What corrections would make project/WDT.md faithfully describe the current design and the recent fine-point rulings?
in-reply-to: none
supersedes: none
repo-commit: 6920cfca
sources: project/WDT.md#sections-1-to-12; project/mechanism-current.md#Assessment; project/mechanism-current.md#Self-declared-routes; project/mechanism-current.md#Liens; project/mechanism-current.md#Refunds; project/mechanism-current.md#Fund-units; project/mechanism-current.md#Known-residuals; project/decisions.md#2026-12-26; project/decisions.md#2026-12-25; model-specs/assessment-windows.md; model-specs/corporate-levy.md; project/STATUS.md
verified: read-only
confidence: high
status: new
---

## Answer

WDT.md is a good short-form skeleton, but it is not yet safe to treat as the canonical statement of the design. Several passages are either contradicted by later rulings or omit distinctions that have become central. The most important corrections are: (1) distinguish tax assessment from enforcement and from the accepted residuals; (2) replace the claim that the tax is applied simply "as [wealth changes] happen" with the route-specific timing rules; (3) record the settled area rule and remove it from the open list; (4) explain the Route B lien without claiming nobody can incur a WDT liability; (5) restrict the lower-of refund cap to Route C; (6) explain the dual role and time-dependent redemption support of fund units; and (7) stop describing an unbroken refund promise as a hard success condition.

The document should remain a statement of the author's intended design, with a separate, explicit column or label for what the model currently implements. It should not collapse author rulings, model approximations, candidate council powers and unresolved constitutional questions into the same prose.

## Evidence and recommended corrections

### 1. Purpose and principles (sections 1–2)

**1.1 is too absolute about timing.** "Tax changes in wealth as they happen" obscures the fact that timing depends on the route and assessment window. A–C are assessed on their relevant cycle; Route D carries a basis and does not crystallise a bill until sale, soft/hard reset, flagged auction or death. Multi-year windows settle at their end. Suggested wording: *Tax increases in net worth, with assessment and settlement timing determined by the assessment window and the asset's valuation route.*

**1.3 risks stating an objective the mechanism does not guarantee.** "Spread wealth steadily rather than redistribute sharply" may imply that the WDT is a stock-redistribution programme. The mechanism taxes changes in net worth progressively, refunds eligible falls, and uses the fund to replace specified taxes. It does not impose a one-off levy on existing wealth. State the actual mechanism rather than promise a particular distributional outcome.

**2.1 needs a boundary.** The assessment calculation is mechanical and does not vary according to intent. That is not the same as saying the system has no concept of dishonest behaviour or no enforcement standard. The author's 26 December clarification is narrower: the concern is specific behaviour that makes the taxpayer richer at the state's expense. Mutually beneficial or state-neutral behaviour is not automatically targeted; neither the state nor the taxpayer can know every asset's true value with certainty. Detection has costs and can be strategically used by either side. The later 512c ruling is that there should be no single strategically winning way to declare across holdings and futures, not that every departure from a perfectly true declaration is provable or punishable. Do not retain the earlier <5% investigation band as if it were a settled model rule.

**2.5 overstates universal alignment.** Fund units create a deliberate alignment for holders: they are an investment linked to L and the WDT, and also a refund instrument that can ease cash-liquidity pressure. Not every taxpayer necessarily holds units, and holders' interests do not make every council/fund decision automatically aligned. Say that the design creates partial, instrument-specific alignment.

**2.7 conflicts with the Route B and pension-lien rulings.** "Nobody goes into debt for a WDT bill" cannot sit beside "tax they cannot pay is a lien". The settled rule is that existing debts and unpaid Route B liens reduce net worth; the bill being assessed is not deducted before that assessment; refunds reduce a Route B lien first. A better distinction is between forced borrowing/cash insolvency and a deferred tax liability secured as a lien. The threshold write-off rule also remains: no bill takes net worth below the threshold; the excess is written off.

### 2. Base, rates and assessment windows (section 3)

**3.1 is broadly right**, but it should say that the current bill is not deducted before calculating the current assessment, while any unpaid lien from an earlier assessment is an existing debt and reduces net worth.

**3.2 should make the 26 December ruling explicit.** Gifts and inheritances are a rise for the recipient and a fall for the giver: the recipient is taxed on receipt, and the giver is refunded for the fall, subject to the normal refund rules. This is not a separate prohibition on family transfers. The intended policy distinction is that wealth can still be passed on, but the receipt enters the recipient's taxable wealth position. Avoid wording that suggests the transfer itself is tax-free or that only later appreciation is taxed; the author's latest ruling says "transfers are taxed as received".

**3.3:** the entry rate and threshold may be described, but the ceiling remains open. Keep the 50/70/90% values labelled as tested model choices, not a chosen ceiling.

**3.4 and 11.1 are out of date.** The author confirmed the area-under-the-marginal-rate-curve rule on 25 December. End-point is a comparison, not an unresolved co-equal choice. Remove "area or end-point" from the open list. The comparison remains useful because the two rules produce different timing and distributional outcomes; it does not mean the author has left the rule undecided.

**3.7 is materially underspecified.** The assessment-window design is not simply "yearly, or over a longer window taken together". The current model specification has one elected window for the household portfolio: 1, 2, 3, 5 or 7 years, with formal assessment and settlement at the window end; annual is the default. The author's 24 December correction to the old whitepaper is that a window changes the amount and the rate is read at its end. The model specification also contains an overlay/timing comparison, a deferral charge and a flexibility levy; the premium is not calibrated, elections are fixed during a run, and the wealth path does not yet feel the deferral. WDT.md should state the intended end-point-of-window rule and label the model's alternatives/approximations rather than hiding them in "taken together". Route D remains separately event-crystallised.

### 3. Routes, liens and refunds (sections 4–5)

The route table is useful, but **Route B should say sale is the default and a lien is the deferred option**. A pension lien is a Route B lien, not a separate net-worth rule. All existing debts and liens count; the current bill does not count until after it has been assessed.

**5.1 is too broad.** Not every observed fall produces an immediate cash refund. Refunds are subject to the cap and floor and to route-specific rules; for example, a corrective auction that lowers a Route D value produces no refund.

**5.3 must separate the general cap from the Route C lower-of rule.** The general lifetime cap is that refunds do not exceed what the fund received from the holder. The lower-of treatment of unsold shares (lower of receipt value and current value) is specifically the Route C anti-manipulation protection. Do not imply that every fund unit held by every route is subject to the lower-of haircut. The cap applies when a refund is calculated at a valuation event; it is not a continuous revaluation of all units.

**5.4 should preserve the actual floor formula**, not just the prose gloss: the fund keeps at least F(current wealth + tax paid and not refunded) minus F(start), where F is the area under the marginal-rate curve and start is the earlier low. This depends on carried totals, but remains consistent with the snapshot principle: the previous assessment carries the totals needed for the next one; there is no per-taxpayer history of marginal rates paid at each wealth level.

### 4. The fund and its units (sections 6–7)

**6.1 gets the hierarchy broadly right:** S is the refund reserve; L is the invested reserve, tops up S when needed, and supports tax replacement. Make clear that S is for refunds and is not diverted to unit redemption; units are claims on L only.

**6.2 should not call the setting "six years of the refund unit" without defining A.** The current ruling is S = 6A (498c); A is the reserve unit used by the fund design, not self-evidently six years of refund claims. Define A and its current basis from the operative fund specification, or state simply "S is currently set at six A" and link the definition. Do not turn the six-A setting into a six-year guarantee.

**6.3:** the 5%-of-GDP start-up loan is owed by the government to the fund and paid in as capital. Top-ups and surplus releases retain the unrepaid amount. State that repayment is a priority in those flows; avoid making it sound like an unconditional grant.

**6.4:** the fund can receive and dispose of shares handed over under Route C, but the sale decision belongs under its mandate and may affect market prices. "Including into a hot market" is a recorded accepted possibility, not a guarantee of execution at a favourable price.

**7.1 needs the NAV timing.** Units claim L only and their official price is L's net assets divided by fixed supply. The price is struck on assessment day after the year's return and before that year's tax, refunds and release. This sequencing matters.

**7.3–7.4 need the recent 509r qualification.** Units can settle WDT at the official unit price immediately. Cash redemption waits for a council vesting period, is paid only from L, and is deferred/countable if L cannot pay. The market price is not the NAV or the tax-settlement value. Tax settlement creates demand when market price is below official value; post-vesting redemption gives eligible holders an alternative exit and puts pressure against a persistent premium. This is a time-dependent support, not a hard peg: unvested units may trade at a discount, and even vested units can be discounted if L cannot meet redemptions. S is not an automatic redemption backstop.

**7.5 should include the dual purpose.** Units are both an investment that exposes holders to L's performance and a refund instrument that reduces the fund's immediate cash burden. They can be used to settle WDT liabilities, not other taxes under the current ruling. The lower-of cap does not remove their general investment value or their use for non-Route-C liabilities; it is a Route C refund-accounting safeguard only. The 514c take-up study is still a question of what might encourage A/B holders to choose units and what it costs the fund; take-up is an input, not predicted by the model.

### 5. Council, tax replacement and success (sections 8–9)

**8.2 should say "selected", not "recommended".** The current selected policy is Fast with T2 and the 40–80-year runway band; council stepping is on. Keep the broader constitutional authority question separate from the modelled policy. Section 8.1 currently reads as if every listed lever is an unrestricted council power. Distinguish settings already delegated in the policy from powers still needing constitutional/governance decisions. Section 8.3 should describe candidate strain responses unless each is explicitly authorised as an automatic rule.

**9.3 is materially wrong about the refund promise.** The author dropped the requirement that the refund promise can never fail as a hard constraint. Refund shortfalls and the government borrowing/backstop needed to cover them are measured and minimised; an unpaid refund remains a secondary outcome. Distinguish fund failure, government backstop borrowing/claim, and political failure to replace retired revenue. Do not define a broken refund promise as the single binary definition of WDT failure. The success concept is the beneficiary envelope and the trade-off among household outcomes, replacement progress and fund/backstop risk.

**9.4 oversimplifies the corporate levy.** The current model specification contains a tranche design for listed-company market-cap gains, with native holders credited and foreign holdings split between attributed and unattributed treatment. The model's return proxy is a capital total-return series, not a clean listed-equity price-gain series. The corporate-levy specification still says the constant rule is the default and the author has not made the replacement choice in that document. WDT.md should label the levy as a proposed/under-study collection mechanism, not present the simple "UK holders credit it; foreign holders pay" summary as the complete settled rule.

### 6. Residuals, open questions and model status (sections 10–12)

**10.1 and 10.2 are genuine accepted residuals.** Keep both, with the reason: delayed declaration is accepted because the state cannot distinguish concealed growth from genuine non-growth without harming legitimate holders; the full nominal tax is collected at sale/reset/death, without a late charge. A high grandfathered opening value is accepted as a bootstrapping concession to existing wealth.

**10.3 should not be listed as a residual.** The 26 December ruling says the Route D soft-reset trap is not a fault: the owner has other choices first, including hard reset and gifting. It is a design trade-off/choice, not a known evasion residual.

**10.4 is a policy choice, not a residual.** Keep the fact that inheritance is taxed more heavily than today if useful, but explain it as the intended result of taxing the recipient's receipt and refunding the donor's fall, not as a separate inheritance surcharge.

**11.1 should be removed** because area is settled. **11.2 should not imply units may currently pay other government bills:** the current ruling is WDT bills only; wider use is an unmodelled future extension, not an open current permission. Keep the optional corrective-auction time charge as an uncalibrated choice. The lower-decile burden is under study (515c). Leaving the country, trusts/charities, council constitution, valuation-profession rules, pilot and launch remain outside the recent rulings.

**12 needs a more precise model-status table.** The 508c confirmation rerun is still gated by 511c; STATUS says the new design is built behind switches/off by default pending that rerun and subsequent author defaults. State exactly which parts are built, which are off by default, which are represented only as assumptions, and which are not modelled. In particular:
- Route C auction is not in the population runs.
- Assessment windows settle cash only; the household balance sheet does not feel the deferral.
- Unit take-up is assumed, not predicted.
- Secondary-market price formation and redemption queues are not modelled; 509r's discounts are sensitivities, not a market-clearing model.
- The corporate levy is a flat/constant baseline unless the tranche setting is selected.
- Household results use representative lines/groups, not individual people.

## What I could not check

- I did not inspect or run the model code. This is a read-only comparison of WDT.md, the current mechanism specification, decision digest, model specifications and STATUS.
- The exact definition of A for the current S = 6A reserve setting should be checked against the operative fund calibration before WDT.md gives it a plain-English label.
- The exact redemption price wording and operational queue rules should be confirmed in the operative unit specification; 509r's market-price implications are conditional on the council vesting and L liquidity rules.
- The author may intend a broader account of the WDT's distributive philosophy than the mechanism documents establish. I recommend avoiding claims about steady redistribution unless that objective is separately stated and evidenced.
- The tranche corporate levy is specified in model documentation, but its final policy status should be confirmed before WDT.md describes it as a settled WDT component.

## Suggested next step

The guru should revise WDT.md in place as a consolidated author-facing design statement, using the corrections above and retaining point numbering where possible. In particular, resolve the lien/debt wording, the window rule, the exact S = 6A definition, the status of the corporate levy, and the separation between a refund liability and government backstop borrowing. Then ask the author to correct the resulting draft by point number. Do not change model defaults or treat this note as a new ruling.
