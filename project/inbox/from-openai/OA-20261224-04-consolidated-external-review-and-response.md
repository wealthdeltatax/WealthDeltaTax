---
id: OA-20261224-04
type: consolidated-review
question: Consolidate the external review of WDT, the author's responses, and OpenAI's assessment into one standalone document for the WDT Guru to use when commissioning follow-up briefs.
in-reply-to: OA-20261224-03-external-review-author-clarifications.md
supersedes: OA-20261224-03-external-review-author-clarifications.md as the working consolidated account; retains it as the earlier discussion record
repo-commit: 79bb0aa
sources: External report pasted by author on 2026-12-24; author's follow-up clarifications in conversation on 2026-12-24; prior OpenAI assessment OA-20261224-03; repository papers and model/code as referenced by the external report
verified: unverified
confidence: medium
status: new
---

# Consolidated external review, author response and follow-up assessment

**Prepared for:** WDT Guru  
**Purpose:** Provide one self-contained account of the external critique, the author's policy responses, OpenAI's assessment, and the research questions that may warrant new briefs.

## 1. Executive summary

An external reviewer examined the Wealth Delta Tax (WDT) as it stood in the repository on 24 December 2026. The review is broadly favourable towards the underlying principle: taxing changes in net worth rather than relying on separate taxes on income, capital gains and lifetime gifts. It argues that this can tax actual gains, share losses, reduce the importance of choosing when to sell, and avoid taxing a presumed return.

The reviewer nevertheless argues that the current rules do not yet fully deliver that principle. The most serious alleged defect concerns share settlement and refunds: on the self-declared route, an owner may be able to overstate a private company's value for one period, surrender shares at the inflated value, then receive a refund in money or shares at a lower value when the declaration is corrected. The review supplies numerical examples in which this can reduce or eliminate the tax actually borne. The reviewer also identifies issues involving loss history at launch or inheritance, deferred liabilities, assets taxed only on sale, inflation, the endpoint-rate method, assessment windows, smoothing, audit probability, spending, gifts, wealth concentration and the fiscal reliability of a tax on gains.

The author has now clarified which points are policy choices and which require investigation:

- **Refunds/share settlement:** genuine risk is accepted as part of the system, but the compulsory-auction mechanism was omitted from the reviewer's analysis. The author expects extreme manipulation to be obvious and difficult to hide. A cap should nevertheless be investigated so that a refund cannot exceed the current value of the shares originally handed over.
- **Lifetime gifts:** donor refunds are accepted. The recipient is assessed on wealth received, including wealth that might previously have escaped tax. The author considers this desirable even if some transfers are strategically arranged.
- **Inflation:** the author accepts the nominal inflation burden as a fair and expected consequence of the chosen policy. The rates and resulting burden are matters for political debate and council decisions.
- **Endpoint-rate method:** accepted as an intentional feature. The author considers rapid or concentrated gains potentially deserving of a greater contribution, for reasons including shared windfalls, lower lifestyle disruption from new wealth, and limiting extreme compounding.
- **Loss carry-forward:** no general carry-forward is required by the author's chosen design.
- **Deferred debt:** the author accepts the asset-linked principle, but believes the current rules may do the opposite. This needs a direct specification and implementation audit.
- **Assessment windows:** the policy is settled. Taxpayers may choose a window; this is a real trade-off affecting liability, not merely payment timing.
- **Smoothing, checks, power and spending:** the author accepts that these deserve analysis, while regarding the underlying effects on power and spending as deliberate features rather than automatic design defects.

The central conclusion is that the external report should not be treated as a mandate to replace WDT with its proposed integrated rate-curve formula. That formula is a coherent alternative under the reviewer's chosen criterion of same start, same end, same bill, but it reverses policy decisions the author has deliberately made. The Guru should commission work to establish whether the current chosen design is internally coherent, correctly implemented, and robust against manipulation, not assume that every departure from the reviewer's five tests is a flaw.

**Highest-priority follow-up areas:**

1. Refund/share conversion tested together with compulsory auction, including genuine crashes and corporate actions.
2. Deferred liabilities tested against the intended asset-linked claim principle.
3. Accurate specification of endpoint charging and taxpayer-selected assessment windows.
4. Declaration-route smoothing, audit probability and detection incentives.
5. Fiscal/distributional modelling of gifts, family splitting and high-wealth consumption.
6. Explicit documentation of nominal treatment and its implications.
7. A broader assessment of the reviewer's challenge about revenue reliability, fund resilience and concentration of present-day power.

No new brief should assume the external review's numerical claims are correct until independently reproduced. The reviewer's calculations are explicitly described as their own calculations and exploratory runs, not project runs.

## 2. What the external reviewer argued

### 2.1 The case for WDT

The reviewer starts from the premise that the state takes a share of what people keep. On that premise, a tax on changes in net worth may be a better design than separate taxes on income, capital gains and lifetime gifts.

The review describes the WDT base as covering all changes in an individual's net worth, regardless of cause: income saved, asset appreciation, gifts received, losses, gifts made and money spent. It argues that this removes the incentive to reclassify pay as capital gains, taxes gains without waiting for a sale, charges nothing where there is no increase, and returns value when wealth falls.

The reviewer invokes the familiar Hobbesian question of why a person who saves should pay more than someone who spends everything, given that the state protects both. The review's answer is that retained wealth continues to benefit from state protection and can accumulate into power, whereas consumed wealth is no longer held.

It acknowledges that this argument could also support a tax on holdings. It favours a tax on changes because it taxes additions rather than the whole stock, shares falls as well as rises, and does not rely on a presumed return. It cites the Dutch Supreme Court's rejection of a tax based on a presumed return as relevant context.

The reviewer is less persuaded by the claim that WDT necessarily keeps money moving. It accepts that tax due without a sale removes one reason to retain a poor investment, but points out that static wealth pays nothing and that invested money is also economically active. In its view, the design leans towards spending rather than saving and reinvestment.

### 2.2 The reviewer's five tests

The reviewer proposes five tests for a tax on changes in net worth:

1. **Only actual change:** no presumed return and no charge without an increase.
2. **Same start, same end, same bill:** ignoring interest for late payment, the path between the two endpoints should not change the liability.
3. **Falls shared as rises are:** reductions in wealth should be recognised, up to tax already paid.
4. **No chosen moment:** the holder should not be able to choose when the tax falls due.
5. **A share, not a debt:** a money debt should not remain fixed while the underlying asset falls.

It argues that test 2 implies an integrated rate-curve formula, expressed as L = F(new wealth) − F(old wealth), where F(W) is the area under the rate curve from the threshold to W. The reviewer calls this “charging on the curve” and relates it to Vickrey's 1939 income-averaging idea.

This is the reviewer's proposed alternative, not the author's settled WDT formula. The reviewer itself notes that moving to the curve would reverse two existing WDT choices: allowing a refund at a lower rate than the rate applied to the gain, and not refunding a fall below the threshold.

### 2.3 The endpoint-rate or “speed” charge

The reviewer argues that the current endpoint method makes a rapid or concentrated increase pay more than the same overall increase spread across several assessments. It regards this as inconsistent with the “same start, same end, same bill” test.

The review gives the following estimates of the extra charge over the curve when wealth doubles in one assessment:

| Wealth doubles from | Extra charge as % of the gain |
|---|---:|
| £0.5m to £1m | 2.6% |
| £2m to £4m | 5.1% |
| £5m to £10m | 5.0% |
| £50m to £100m | 1.2% |
| £500m to £1bn | 0.1% |

It argues that the extra is concentrated around the rising part of the rate curve and contributes almost nothing at the flat top. It compares switching a £1bn holder to the curve after 30 years of 10% growth, which it says would leave the holder 0.03% richer, with increasing the top rate from 70% to 75%, which it says would leave them 13.5% poorer.

The review considers three arguments for charging speed:

- **Windfalls:** it accepts that larger gains should not pay a lower share than smaller gains, but says progression on the curve already does this and does not require a speed premium. It notes that unearned gains, such as rising land values, may accrue slowly.
- **New money is felt less:** it accepts that newly acquired wealth may be less disruptive to tax than existing wealth, but says a founder's rapid gain may represent years of work. It also argues that sudden losses are where a lower refund can be most painful.
- **Fast wealth compounds faster:** it says the proposed speed premium does little to reach the largest fortunes.

The reviewer further argues that a taxpayer-selected window does not solve the issue. A sale or sudden jump may occur within a single year; short windows may be cheaper for listed shares than private businesses; and longer windows may increase liability under the current endpoint method. It gives an example in which £1m growing at 8% annually pays 11.5% more over one five-year window than when assessed yearly, assuming the rate is read once at the window's end. It notes that the whitepaper does not specify where the rate is read.

Other effects identified by the reviewer include:
- Greater tax on risk: at £10m, a fair bet of £5m either way is said to create £436,000 of expected tax, compared with £206,000 on the curve.
- An incentive for owners who self-value assets to smooth a jump: a move from £1m to £10m is said to owe £4.21m in one year, £3.40m spread over five years, and £3.11m on the curve.
- Limited deterrence from the endpoint method itself: with a 5% annual chance of a check, declaring half the true value is said to leave a £10m holder about 10% behind under either rule; without checks, about 40% ahead under either rule.

The reviewer says the curve with losses carried forward collected 2–18% less on its test paths, while refunding more in a crash. It suggests that if speed is to be charged, the curve could be combined with a separate charge on large one-year gains. Its overall view is that the current speed charge is not desirable as it stands.

### 2.4 Five alleged defects or unresolved mechanics

**A. Shares can be bought back cheaply**

This is the reviewer's most urgent allegation. On the self-declared route, it says tax is paid in shares priced at the declared value. A later refund is converted back into shares at the declared value in the refund year, while the lifetime refund cap is counted in pounds. An owner may therefore declare an inflated value for one year, surrender shares at that inflated price, then correct the valuation and buy back more shares at the lower price. The review says the refund can also buy back shares surrendered earlier for genuine gains.

The review supplies these examples for a £5m business growing to £8m, assuming a 5% annual chance of a check:

| Owner's declaration | Tax said to be actually borne |
|---|---:|
| Truth | £1.30m |
| Three times value for one year | £1.00m |
| Ten times value for one year | £0.05m |
| Thirty times value for one year | Nothing |

For a £100m business growing to £160m, the reviewer says the honest bill is £40.7m; after a three-times spike it is £14.2m; after a ten-times spike it is nothing.

The reviewer acknowledges that the fund may hold a large part of the business for the year, about two thirds after a tenfold spike, and says associated share rights may be the remaining deterrent. It argues that the valuation appendix's over-declaration tests cover constant over-declaration or small swings, not the spike-and-reversal scenario. It says the appendix's equations cap refunds in pounds, potentially returning more shares than were taken, while the code stops at the amount the fund holds.

The reviewer also gives a genuine price-path example: a business worth £5m rises to £10m, £20m, £40m and then falls to £8m. Under the curve, it says the owner would owe nothing despite being £3m up overall, where it calculates £1.19m should be due. Its suggested fix is to calculate the fund's share from the current value of the whole holding rather than converting each year's bill in pounds at that year's price. It says a spike and reversal would then cancel, but explicitly says it has not modelled this proposal.

**B. Losses before any tax are forgotten**

The reviewer says that at launch, or for a new heir, there may be no previous tax paid against which to refund a loss. Its example is wealth falling from £10m to £5m and then recovering to £10m, yet incurring £2.3m because the initial loss was not carried forward. It recommends carrying unused losses forward, including for the corporate levy on unidentified owners.

**C. A deferred bill becomes a money debt**

The reviewer says the deferred route can leave a fixed money debt after the underlying asset has fallen. Its example is an asset rising from £10m to £100m and falling back to £10m, while leaving £50m owed. It recommends making the deferred bill a share of the asset instead.

**D. Waiting pays on assets taxed only at sale**

The reviewer says that after 30 years at 5%, a £100m holder who waits to sell ends 25% richer than someone settling yearly; at £10m, 10% richer. It recommends charging interest at sale, referring to Auerbach's retrospective capital gains tax approach. It says the flat-rate case can be calculated from sale price, years held, tax rate and a safe interest rate, but the progressive-rate case requires further work.

**E. Inflation**

The reviewer says the appendix and model work in real terms but it could not find a whitepaper rule that raises starting values with prices. Without indexation, inflation is taxed as a gain. With indexation, cash losing value relative to inflation becomes a fall and may receive a refund, which the reviewer argues does not help keep money moving.

### 2.5 Comparison with other tax approaches

The review includes a qualitative comparison:

| Tax | Actual gains? | Same ends, same bill? | Falls shared? | No chosen moment? | Share, not debt? |
|---|---|---|---|---|---|
| UK income tax | Income only | No | Partly | Partly | Yes |
| UK capital gains tax | On sale | No | Partly | No | Yes |
| VAT and other spending taxes | No | — | — | — | Yes |
| Taxes on holdings (Swiss; proposed French 2%, California 5%) | No | No | No | Yes | No |
| US Billionaires Income Tax bill | Yes | Partly | Partly | Yes | No |
| Dutch actual-return tax (from 2029) | Yes | No | Open | No | Yes |
| WDT as written | Yes | No | Partly | Partly | Partly |
| WDT on the curve with the reviewer's fixes (not modelled together) | Yes | Yes | Yes | Yes | Yes |

The reviewer says taxes on holdings fare worst, citing the IMF's assessment that taxing actual returns is generally less distortive and fairer than a net wealth tax, and Germany's 1995 wealth-tax ruling over unequal valuation. It refers to French and Californian wealth-tax proposals.

It calls the US Billionaires Income Tax bill the closest rival: traded assets would be taxed annually and other assets would attract interest, but it bills in cash, refunds losses only through a three-year carry-back, and applies only above very high wealth or income thresholds.

It also refers to the Dutch actual-return system, UK capital gains loss rules, and the treatment of unrealised gains at death. These are claims in the external report and should be source-checked before being repeated in WDT papers.

### 2.6 Spending, gifts and circulation

The reviewer says that spending and gifts reduce the donor's net worth and are therefore refunded like losses. It gives three claims:

- A £1m gain on £10m costs about £480,000 if retained but nothing if spent within the year.
- Someone with £100m who spends the whole return may pay nothing for life.
- A £1m gift from a £100m holder to someone with £0.3m is said to refund the giver about £670,000, if that much had been paid, while the recipient pays about £100,000 on the curve. The reviewer says families can split wealth down to lower rates.

It adds that money leaving a declaration is refunded whether it was lost, spent or hidden, and that only checks distinguish these cases. It recommends modelling the revenue left when top holders spend and families split wealth.

### 2.7 The reviewer's strongest objections

The reviewer identifies four broad challenges:

1. **Power comes from holding, not gaining.** An idle £10bn fortune may pay nothing while its owner lives if it does not appreciate. A tax at death may limit intergenerational concentration but does not address power held by the current owner. The review cites Guvenen and colleagues for the proposition that a holdings tax can move capital to better users where some people reliably earn higher returns.
2. **The reliable revenue component may be small.** Using a one-rate, full-refund argument associated with Kaplow, Domar and Musgrave, the reviewer says the value of a gains tax on the whole stock is approximately the tax rate multiplied by the safe return. At 47% and a real safe return near 1.5%, it estimates about 0.7% annually. The rest is compensation for bearing risk and may be volatile, with refunds due in downturns.
3. **It penalises saving.** The review says saved gains can face rates up to 70%, while spending is subject only to VAT rates or no VAT if VAT is abolished.
4. **Valuation is unproven.** It says WDT's audit finds that under-declaration loses only because of checks and auction, while the share-conversion issue means over-declaration can also pay.

### 2.8 The reviewer's proposed research agenda

The original report ends by recommending:

1. A share rule that survives both a retracted valuation spike and a genuine crash.
2. Whether to charge speed, and how; and whether the fund survives under the curve.
3. Carrying losses forward.
4. Interest at sale under a progressive rate.
5. Checks below and above 5%, accounting for taxpayer choice over sale timing.
6. Revenue remaining when top holders spend and families split wealth.

### 2.9 Method and limitations stated by the reviewer

The reviewer says its figures are its own arithmetic on the rate schedule and exploratory runs of the model's settlement code and appendix equations, using the repository as of 24 December 2026. They are **not project runs**, and nothing was committed. The examples use a central schedule of 4% at a £0.3m threshold, 47% at £10m and 70% at the top. The reviewer says its arithmetic ignores how tax payments change later wealth and does not allow for behavioural responses.

The reviewer lists these references:
- W. Vickrey, “Averaging of income for income-tax purposes” (1939).
- A. Auerbach, “Retrospective capital gains taxation”.
- Progress.org, Hobbes and Kaldor on taxing expenditure.
- L. Kaplow, NBER Working Paper 3709.
- F. Guvenen and others, “Use it or lose it”.
- IMF, “How to tax wealth” (2024).
- Meijburg, Dutch Supreme Court ruling of 24 December 2021.
- German Constitutional Court, ruling of 22 June 1995.
- PwC, Dutch Senate passes the actual-return system.
- US Congress, Billionaires Income Tax Act, S.2845.
- GOV.UK, Capital gains tax: losses.
- ABC7, California billionaire tax result.
- Il Foglio, French wealth-tax plans.
- WDT repository: whitepaper, valuation and corporate appendices, audit findings, model inputs and settlement code.

## 3. The author's replies and settled policy positions

The following records the author's response, not an independent verification of the mechanics.

### 3.1 Refunds and compulsory auction

The author accepts that genuine losses can lead to refunds and that this creates a risk worth examining. The author points out that the external reviewer omitted the compulsory-auction theory. The expectation is that extreme manipulation would become obvious and difficult to conceal under that mechanism.

The author nevertheless wants a cap investigated: a refund should not exceed the current value of the shares originally handed over. This is a research question, not an instruction to adopt the cap.

The Guru should preserve the distinction between:
- the external review's allegation about share-price conversion and a spike followed by correction;
- the author's view that compulsory auction changes the incentives and observability;
- the author's request to investigate a cap;
- the still-unverified question of what the current code and specification actually do.

### 3.2 Lifetime gifts

The author accepts donor refunds on genuine gifts. The recipient pays WDT on the wealth received, including wealth that might previously have escaped tax. The author regards this as desirable even if people strategically arrange gifts.

This is a deliberate policy choice, not an instruction to assume every transfer is genuine. Sham transfers, retained beneficial ownership, circular transfers and transfers with continuing control remain questions of ownership definition and enforcement.

The external report's examples should not be collapsed into one conclusion. It gives:
- a £10m-to-nine-heirs example in which it says recipient liabilities and donor refund offset at £42m each; and
- a separate £1m gift example in which the donor refund is about £670,000 while the recipient pays about £100,000 on the curve, creating a net family refund of about £570,000 under the stated assumptions.

Progressive rates and individual thresholds can mean that splitting wealth changes the family's aggregate liability. The author accepts the direction as policy, but the fiscal and distributional scale remains to be measured.

### 3.3 Inflation

The author accepts the nominal inflation burden as fair or expected under the chosen policy. Actual parameters and the resulting burden are matters for debate and voting.

This settles the author's policy preference, but not the need for clear accounting rules. The whitepaper and model must state whether values are nominal or real, how inflation enters the base, and how model outputs relate to the policy. A nominal base can affect cash, property, equities and other assets differently; changing the rate schedule does not necessarily remove those relative effects.

### 3.4 Endpoint-rate method and charging speed

The author accepts the endpoint-rate approach. This is intentional, not an accidental departure from a principle that every identical pair of endpoints must always produce the same liability.

The author's rationale, as discussed in the surrounding WDT conversation, includes:
- a larger or unexpected windfall can reasonably contribute more to the community;
- new wealth may be less disruptive to lifestyle than taxing wealth already embedded in someone's standard of living;
- rapid accumulation can compound into extreme fortunes, so earlier taxation can limit that process;
- spending a return and circulating it is viewed differently from reinvesting it so that it compounds away from workers and the wider economy.

The author has previously asked that the arguments for and against charging speed be researched, including philosophical, sociological and financial/compounding considerations. The author does not accept that the reviewer’s curve should replace the endpoint method merely because it satisfies the reviewer's path-independence test.

The endpoint method should nevertheless be explained accurately. Its speed premium is not a universal or top-targeted surcharge; the reviewer's own figures suggest it is concentrated around the rising part of the rate schedule and small at the top. The council's headline/top rates, rather than the speed effect alone, do more of the work against extreme accumulation.

### 3.5 Loss carry-forward

The author does not require general loss carry-forward. The reviewer’s launch/new-heir example identifies a consequence of the chosen rule, but the author has not accepted the proposed redesign.

The consequence should be documented: a person entering the system, or inheriting wealth, may not be able to use a loss incurred before their own assessment history to offset a later recovery. This is a trade-off, not proof of an implementation error.

### 3.6 Deferred debt

The author accepts the principle that a deferred claim should remain linked to the asset rather than becoming an unbounded fixed money debt. However, the author believes the current rules may do the opposite.

This is a priority audit. If the external example is reproducible, it would indicate a specification or implementation discrepancy, not merely a disagreement about policy.

### 3.7 Assessment windows

The author regards the window policy as settled. The taxpayer may choose among assessment windows (the wider WDT design has discussed 1, 2, 3, 5 and 7-year choices). Longer windows allow larger start-to-end changes and can encounter higher endpoint rates; shorter windows may more closely approximate marginal treatment but can bring more scrutiny, valuation fees and operational disruption. The choice is a deliberate trade-off.

The 5-year example in the external report should be tested against the actual settled rule and the whitepaper. The author has previously emphasised that windows change liability as well as timing. The paper's claim that longer windows only alter timing must therefore be reconciled with the actual design.

### 3.8 Smoothing and checks

The author accepts investigation of the possibility that self-declarers can smooth a jump in ways unavailable to holders of listed or externally priced assets. The compulsory auction may change this picture, but should not simply be assumed to eliminate the asymmetry.

The author also agrees that check rates should be investigated. The existing 5% annual probability was selected as a conservative working assumption in part because private-company sale or liquidity events may occur roughly once every 20 years, with death checks considered inevitable. That assumption needs to be distinguished from the probability of detecting a particular misstatement.

At an independent 5% annual probability, the chance of at least one check over 20 years is 1 − 0.95^20, approximately 64.2%; the chance of no check is approximately 35.8%. This calculation is not a detection probability and does not establish that checks are independent in practice.

### 3.9 Power and spending

The author accepts the reviewer's points about the relationship between wealth, power and spending as deliberate consequences of the WDT's chosen base, not automatic reasons to abandon it.

The author has previously accepted the premise that accumulated capital can concentrate power and argued that moving capital towards productive investment is preferable to stagnant or locked-up holdings. The author also considers spending a return and circulating it a potentially desirable outcome. For example, spending a 5% return without net accumulation may be a WDT success under the policy's circulation objective.

These positions do not remove the need to quantify the fiscal implications. A static fortune may confer present-day power while generating little annual liability if it does not appreciate. Spending can reduce the tax base and produce refunds. Gifts differ from consumption because a gift creates another wealth holder whose receipt can be assessed, whereas consumption does not necessarily create a corresponding taxable gain for another individual.

## 4. OpenAI assessment: what is a defect, what is a policy choice?

The main analytical distinction is between **mechanism integrity**, **specification/documentation**, and **accepted policy consequences**.

### 4.1 Mechanism-integrity questions

**Refund conversion and compulsory auction**

The reviewer's allegation is serious enough to investigate. The author's compulsory-auction point is material, because an auction can change the cost, visibility and control consequences of an extreme declaration. But the auction cannot be assumed to close the exploit without testing.

The refund cap should be modelled jointly with the auction and against genuine losses. A cap that prevents an abusive buyback but also prevents legitimate refunds after a genuine crash may solve one problem by breaking loss sharing.

Test at least:
- current conversion rules with auction represented;
- proposed cap alone;
- cap plus auction;
- honest growth followed by a sudden or multi-year crash;
- a spike followed by correction;
- partial losses and recoveries;
- the value and rights attached to shares held by the fund.

Corporate actions matter: dilution, share splits, mergers, recapitalisations, partial disposals, transfers and changes in share class can all make a simplistic “same number of shares” or nominal-pound cap misleading. The relevant object may need to be the economic interest originally surrendered, adjusted for legitimate changes.

**Deferred debt**

This is the clearest apparent mismatch between an accepted design principle and the current rules. Trace the claim through settlement, asset decline, partial sale, insolvency, death and write-off. Establish whether the claim is a proportionate interest in the asset, a capped claim, or a fixed money debt at each stage. The intended claim should not exceed the value of the relevant asset interest unless the policy explicitly creates another liability.

Neither the report's £50m residual-debt example nor the author's belief about the current rule has been independently verified here. Reproduce the path from the current code and paper before concluding.

### 4.2 Specification and documentation questions

**Endpoint charging**

The paper should say clearly that the rate at the endpoint applies to the whole change, and that equal start and end values can produce different liabilities depending on the assessment path. The path-dependence is accepted policy, not an error to be silently corrected.

The paper should also avoid implying that the speed premium targets the very largest fortunes. On the reviewer's own calculations it contributes little at the flat top. The author’s philosophical rationale should be documented separately from claims about the quantitative effectiveness of the speed premium.

**Assessment windows**

The window rule needs a definitive formula and worked examples. It should specify where the rate is read, how start and end values are selected, how overlapping or consecutive windows work, and how taxpayer choice changes total liability. The whitepaper's timing-only description appears inconsistent with the author's settled understanding.

**Nominal versus real values**

The author has chosen to accept nominal inflation effects. The policy papers and model therefore need a clear statement of the accounting convention. If model results are in real terms, the translation to nominal policy must be explicit. The fact that the council can adjust rates does not make the distributional effects across asset classes disappear.

**No carry-forward**

The no-carry-forward rule should be described as a deliberate limitation on recognition of pre-entry or pre-inheritance losses. Do not treat the reviewer's preference for carry-forward as an accepted instruction.

### 4.3 Modelling questions, not automatic redesign instructions

**Gifts and family splitting**

The policy principle is accepted. Research should quantify the aggregate family liability, revenue and distribution under realistic patterns of lifetime gifts, repeated transfers and splitting across recipients with different wealth levels. Separate genuine transfer of beneficial ownership from sham or circular transfers.

**Spending and consumption**

The author accepts the circulation preference, but the fiscal consequences should be quantified. Stress-test high-wealth households spending all or most annual returns, spending down capital, and varying between consumption and reinvestment. Do not assume that consumption is a loophole the policy must close; establish what the chosen objective implies for revenue and distribution.

**Audit probability and declaration-route asymmetry**

Test the 5% working assumption and alternatives below and above it. Distinguish random checks from targeted checks, compulsory auctions, death checks and detection conditional on an actual check. Include strategic timing around sales and liquidity events. Compare listed and private assets and self-declared versus externally priced routes.

**Present-day concentration of power**

Acknowledge that an annual tax on changes in wealth is not an annual tax on the stock of idle wealth. Test how transfer/death taxation affects intergenerational concentration, but do not claim that it directly removes power exercised by the current holder. This is a political and normative limitation to be addressed by governance and other institutions as well as tax design.

### 4.4 The reviewer's curve is an alternative policy architecture

The reviewer's integrated curve is not simply a technical patch. It changes the treatment of path dependence, refunds, threshold crossings and losses. It would reverse choices the author has explicitly accepted.

It may still be useful as a comparator in modelling, especially to quantify the cost of the endpoint premium, the consequences of losses carried forward and fund resilience. But any brief should label it as an alternative scenario, not the default correction to WDT.

The reviewer also suggests adding a separate one-year-gain charge to the curve. That is a further alternative and should not be merged into the current design without an explicit decision.

## 5. Recommended commissioning plan for the Guru

The following are proposed brief topics, not a claim that the work has already been commissioned. The Guru can split or combine them according to the existing brief system.

### Brief A: Share settlement, refund conversion and compulsory auction

**Priority: Critical**

Reproduce the external reviewer's spike-and-reversal examples from the current code and specification. Then incorporate the compulsory-auction mechanism that the reviewer omitted.

Compare:
1. Current settlement and auction rules.
2. A cap limiting refunds to the current value of the economic interest originally surrendered.
3. Alternative share-accounting/conversion rules.
4. Genuine losses and crashes, including multi-year falls.
5. The interaction with the lifetime refund cap.

Include corporate actions: dilution, share splits, mergers, recapitalisations, partial disposals, transfers and changes in share class. Identify whether the current implementation can return more economic value than was surrendered, and whether a proposed cap would wrongly suppress legitimate refunds.

**Required output:** reproduced calculations, clear statement of current code behaviour, candidate rule options, failure cases and recommendation. Do not assume the cap is correct before testing.

### Brief B: Deferred settlement and asset-linked claims audit

**Priority: Critical**

Audit the deferred route in the whitepaper, appendices and code. Reproduce the £10m → £100m → £10m example and determine whether a £50m fixed debt remains. Trace partial decline, partial sale, insolvency, death, transfer and write-off.

**Required output:** state machine or lifecycle account of the claim; exact point at which it becomes money debt or remains asset-linked; proposed correction if current behaviour contradicts the intended principle; regression tests.

### Brief C: Endpoint-rate method and assessment-window specification

**Priority: High**

Document the accepted endpoint rule and the 1/2/3/5/7-year taxpayer-selected window policy. Reconcile the whitepaper's statements about timing versus liability. Reproduce the reviewer's 11.5% five-year example and test whether it matches the actual implementation.

Compare smooth growth, a single jump, a fall and recovery, volatile paths, listed assets and private assets. Explain the speed premium by wealth band and distinguish it from any separate windfall or one-year-gain charge.

**Required output:** definitive equations, worked examples, policy consequences and precise corrections needed in the papers. Do not replace endpoint charging with the curve unless presenting it explicitly as an alternative scenario.

### Brief D: Self-declaration, smoothing, audit and detection

**Priority: High**

Investigate whether self-declared private assets can be smoothed across windows in ways unavailable to listed or externally priced assets. Model honest declarations, strategic understatement, strategic overstatement, compulsory auction, random checks, targeted checks, death checks and sale-triggered checks.

Test annual check probabilities below and above 5%. Separate:
- probability of a check;
- probability that a check detects a particular misstatement;
- expected penalty or economic loss if detected;
- probability and consequences of an auction or liquidity event.

**Required output:** comparative incentives by asset type and declaration route, including the interaction with windows and compulsory auction.

### Brief E: Lifetime gifts, family splitting and beneficial ownership

**Priority: Medium-high**

Accept the policy premise that a genuine donor reduction may generate a refund and the recipient is assessed on receipt. Quantify the resulting aggregate family liability and revenue across wealth levels, recipient counts and repeated gifts.

Include the report's £10m-to-nine-heirs and £1m gift examples, reproduce them, and explain why they differ. Test gifts to low-wealth and high-wealth recipients, retained control, circular transfers, trusts or equivalent arrangements where relevant, and the boundary between legal transfer and beneficial ownership.

**Required output:** fiscal/distributional estimates and an ownership/enforcement taxonomy. Do not presume that donor refunds should be prohibited.

### Brief F: Consumption, saving, reinvestment and fiscal resilience

**Priority: Medium-high**

Model high-wealth consumption and reinvestment patterns under the accepted WDT design. Include households spending all annual returns, spending part of returns, spending capital, retaining wealth in static assets and reinvesting gains. Distinguish gifts from consumption.

Assess the reviewer's argument that the reliable revenue component is only the rate multiplied by the safe return, using the WDT's actual progressive schedule, refund mechanics, levy, fund income and transition assumptions. Examine volatility, correlated losses, refund calls and fund resilience. Do not rely solely on a one-rate theoretical result if the actual design differs.

**Required output:** revenue distributions and stress cases, with assumptions explicit. Identify which outcomes are deliberate consequences of prioritising circulation and which threaten fiscal viability.

### Brief G: Nominal inflation treatment and asset-class incidence

**Priority: Medium**

Document the author's accepted nominal treatment. Quantify how inflation affects cash, deposits, property, equities, private businesses, debt and other relevant asset classes under the WDT base. Explain how the council's rate-setting power interacts with, but does not necessarily eliminate, relative asset-class effects.

**Required output:** clear accounting convention, illustrative scenarios and recommended paper/model clarifications. Do not reopen the nominal-versus-real choice as if the author had not expressed a preference; investigate its consequences.

### Brief H: Wealth concentration, current power and governance

**Priority: Medium**

Assess the reviewer's argument that idle wealth can confer present-day power without generating annual WDT liability. Separate current-owner power from intergenerational concentration at transfer or death. Examine the extent to which the WDT's governance arrangements and representation structure address this concern, and what remains outside the tax's remit.

**Required output:** evidence-based assessment and clear boundary between tax design, governance and wider institutional policy. Avoid treating a holdings tax as the default answer.

### Brief I: Comparative review and source verification

**Priority: Supporting / cross-cutting**

Verify the external report's comparative claims about the IMF, German wealth-tax ruling, Dutch actual-return system, US Billionaires Income Tax bill, UK capital gains loss rules, French and Californian proposals, and Guvenen et al. Separate legal facts, empirical findings, normative arguments and the reviewer's interpretation.

**Required output:** source register with dates and jurisdictional scope; corrections to any inaccurate claims; concise implications for WDT. The external report's source list is a starting point, not verified evidence.

## 6. Important cautions for all follow-up briefs

1. **Do not treat the reviewer's proposed curve as the agreed WDT design.** It is an alternative that satisfies the reviewer's path-independence criterion but reverses accepted policy choices.
2. **Do not assume every accepted consequence is a defect.** Gifts, nominal inflation, endpoint charging, no general carry-forward, spending incentives and the limits of annual taxation of idle wealth are policy positions to analyse, not silently redesign.
3. **Do not assume the author's expectations prove the mechanism works.** Compulsory auction may deter or expose manipulation, but that needs to be represented and tested.
4. **Do not treat reviewer calculations as project model results.** Reproduce them against the exact repository revision and state every assumption.
5. **Separate theory from implementation.** First establish what the rule is supposed to do, then whether the paper specifies it, then whether the code implements it, and finally whether the result is empirically and fiscally viable.
6. **Preserve uncertainty.** The external report says it has not modelled its proposed share rule and the curve's fixes together. Its comparisons and estimates should not be presented as settled findings.
7. **Correct legacy papers where they misdescribe accepted rules.** In particular, endpoint charging and the effect of longer assessment windows need accurate descriptions.
8. **Do not confuse an audit with an auction.** A random or targeted check, compulsory auction, valuation route and death check are different mechanisms with different deterrence and detection properties.

## 7. Overall conclusion

The external review is useful because it attacks the WDT at the level of its mechanisms rather than merely objecting to the principle of taxing changes in net worth. It raises a potentially serious share-conversion/refund issue, identifies a possible deferred-debt contradiction, and exposes places where the written explanation may not match the author's settled design.

The author's replies also materially narrow the disagreement. The reviewer wants path independence, loss carry-forward and a more neutral treatment of spending and gifts. The author does not share all those objectives. The WDT is deliberately designed to tax the endpoint change using the endpoint rate, to accept certain nominal inflation effects, to allow refunds when wealth is transferred or spent, and to avoid a general carry-forward rule. These are policy choices whose consequences should be quantified and explained, not treated as accidental flaws.

The Guru should therefore commission a focused sequence: first establish whether the refund and deferred-claim mechanisms behave as intended; then make the accepted endpoint and window rules unambiguous; then quantify the behavioural, distributional and fiscal consequences of the accepted choices. The aim is not to make WDT satisfy every criterion in the external review. It is to establish whether WDT is coherent on its own stated terms, whether its implementation matches those terms, and what trade-offs the author and eventual decision-makers are actually choosing.

## 8. Verification status

This document consolidates:
- the complete external report supplied in the conversation on 24 December 2026;
- the author's follow-up replies and policy clarifications on the same date;
- OpenAI's assessment in OA-20261224-03.

The original report states that its figures are its own calculations and exploratory code runs, not project runs. OpenAI did not independently rerun those calculations, inspect the compulsory-auction implementation or audit the deferred-settlement code while preparing this consolidated note. The repository reference point recorded in the earlier session was main commit 79bb0aa. The conclusions above should therefore be treated as a research agenda and analytical framing, not as implementation verification.
