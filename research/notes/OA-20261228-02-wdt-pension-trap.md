---
id: OA-20261228-02
type: repo-question
question: How does the current WDT design interact with the pension trap?
in-reply-to: none
supersedes: none
repo-commit: 67c534f
sources: project/WDT.md (26 Dec 2026 baseline), read 2026-12-28; project/WDT-attribution.md (27 Dec 2026 draft 2), read 2026-12-28; project/decisions.md (26 Dec 2026 entries), read 2026-12-28; project/briefs/done/425c-the-pension-gain-tax-of-a-unit-free-line-as-a-lien.md; project/briefs/done/433c-pension-gain-lien-on-by-default.md; project/briefs/done/511c-the-large-pension-lien-and-units-in-wealth-at-death.md; results/425c-pension-lien/report.md; results/433c-pension-lien-default/report.md; results/434c-ldw-household/report.md; project/briefs/open/508c-the-new-design-confirmation-rerun.md; model-specs/household-arm-paths.md; model-specs/household-arm-outputs.md
verified: read-only
confidence: high
status: new
---

## Answer

The WDT interacts with the pension trap through three channels: it taxes increases in private pension wealth as part of the holder's change in net worth; it defers liabilities that a pension-rich but liquid-poor holder cannot pay by carrying them as a pension-secured lien; and, as the fund permits, it replaces taxes including National Insurance and eventually income tax. It also taxes gifts and inheritances in ways that may disperse wealth across generations. It does **not** directly alter the state-pension formula, retirement age, fertility, workforce size or the real supply of care and other retirement services. It is therefore a possible change to the financing and distribution of an ageing society, not a demographic solution.

The key distinction is between a tax on pension *wealth changes* and a tax on pension *income or contributions*. WDT.md 1.1 and 3.1 make the base the change in net worth, not the existing stock. A transfer of already-owned money from a bank account into a pension is not, by itself, a rise in net worth. Investment growth and newly accrued pension rights can be a rise. Pension wealth is explicitly inside the base (4.9). Spending pension wealth reduces net worth and can generate a refund, subject to the refund cap, floor and route rules (5.1-5.4). This creates a symmetric accumulation/decumulation treatment in principle, although the route and refund constraints mean it is not a simple cash rebate for every pound spent.

### 1. Private pension wealth is brought into the tax base

This prevents pension assets from becoming a blanket shelter from WDT. A person with a large private pension is assessed on increases in their total net worth, including pension growth. The household arm's older scenario specification explicitly models pension accrual from income and pension wealth as a separate class (model-specs/household-arm-outputs.md; model-specs/household-arm-paths.md). This is not a tax on the entire pension pot at entry: existing wealth is grandfathered and only subsequent changes are taxed.

A caveat: the repo's household arm is a stylised scenario model, not a complete actuarial model of all UK pension arrangements. The pension-growth and accrual assumptions are scenario inputs, not a calibrated forecast of every defined-contribution and defined-benefit scheme.

### 2. The pension lien is the design's direct answer to the liquidity problem

The author has explicitly ruled that pension wealth remains in the tax base, but a pension is not sold during the holder's life to pay WDT. Where non-pension wealth cannot cover the assessed tax, the unpaid amount becomes a deferred lien against the pension, accrues at the existing deferral rate, and is settled at death (and the model horizon). The pension is drawn only at settlement, after non-pension classes, and the draw is limited to the pension balance; any remainder is written off under the limited-recourse rule. This is the mechanism described in model/model_v3/core/pension_lien.py, model-specs/household-arm-paths.md and the 132c/425c/433c rulings.

The policy objective is clear: avoid forcing an older person to sell assets or reduce consumption simply because their wealth is held in an illiquid pension. The cost is that the tax is delayed, the fund carries a receivable rather than immediate cash, and collection depends on the pension surviving and being sufficient at settlement. A pension lien is not equivalent to a fully liquid tax receipt.

The default is on. The 433c three-seed household-arm study reports, in its labelled scenarios, a year-100 lien stock of 28.7% of GDP in situation a and 61.6% in situation b. The report says the stock is still rising at year 100, so these are horizon snapshots, not steady-state estimates. In that study the lien increased WDT receipts by 32% in situation a and 15% in b, while changing breach results little. These are model outputs from the household arm, not a forecast and not results from the new-design 508c rerun.

The lien also changes the tax base if netted from wealth. The council may choose net or gross treatment; net is the default. Netting the lien reduces the holder's measured wealth and therefore can lower the effective marginal rate on later gains. The 433c report attributes the fall in assessed tax to this mechanism, not a coding error. Gross treatment is an upper bound on receipts in the tested cases, not the default.

### 3. Important unresolved pension coverage

The 425c/433c work expressly excludes defined-benefit schemes. The decision says that if there is no pension pot to draw on, there is no pension lien collection. This matters for the UK: a DB entitlement is not necessarily a personal liquid pot from which a lien can be drawn. The household model's pension class should not be mistaken for a full treatment of public-sector DB promises, private DB schemes, annuities, the State Pension or survivor/dependant benefits.

WDT.md 4.9 says pensions are inside the base and tax they cannot pay is a lien, but the implementation and studies do not establish how every DB or annuity entitlement would be valued, attributed, liened or settled. This is a material implementation and incidence gap, not evidence that the whole pension system is already modelled.

The State Pension is also conceptually different from a funded personal pension asset. The current design does not specify capitalising an individual's future State Pension stream as net wealth. It should not be assumed that WDT directly taxes State Pension payments or the full implicit liability of the state-pension system.

### 4. Tax replacement could reduce pressure on labour, but does not earmark pension funding

WDT.md 1.2 and 9.1-9.2 direct receipts first to a fund and then to retire existing taxes in a fixed order: corporation tax, council tax, business rates, CGT, IHT and stamp duties first; income tax, National Insurance and VAT later if the fund permits. This is relevant to the pension trap because National Insurance is closely associated with employment and labour costs. If WDT ultimately permits NI and income tax reductions, some of the fiscal burden can move away from workers and employment towards changes in net wealth.

But this is not a dedicated pension fund or a direct replacement of the State Pension. The SWF's releases retire general taxes; they are not earmarked to pay pension benefits. Pension expenditure continues to be met from general public finances. The gain is a potentially broader and less labour-dependent tax base, plus a reserve that can smooth fiscal transition, not an automatic funding stream matched to pension liabilities.

The timing matters. The first six taxes retire before NI and income tax. So the model's potential relief to labour taxation is later in the transition, and conditional on fund performance and council policy. It should not be described as an immediate reduction in the pension burden on workers.

### 5. Intergenerational transfers and retirement drawdown

WDT.md 3.2 and 3.10 tax gifts and inheritances as changes in the recipient's net worth. A lifetime gift produces a fall and potential refund for the giver, while the recipient is taxed on the rise. Death itself does not create a refund for the deceased; the estate's final bill is settled and heirs are assessed on receipt. Splitting an inheritance among recipients reduces the tax, and the author explicitly intends this to encourage wider distribution of wealth.

This could make the intergenerational transfer of assets less concentrated and could bring more younger recipients into asset ownership. It does not guarantee that young households can afford housing or that wealth will move to people with low incomes; the outcome depends on family decisions, market prices and the distribution of gifts.

In retirement, drawing a pension into a bank account is merely a transfer between asset classes if the money remains saved; it does not itself reduce net worth. Consuming it does reduce net worth and may produce a WDT refund, subject to the cap, floor and route rules. This may soften the tax cost of running down wealth, but the exact incentive to draw down versus bequeath assets needs a household model with realistic pension withdrawal behaviour and tax-route interactions.

### 6. What the existing model work does and does not establish

- 425c identified a gap in the treatment of pension gains on lines with no fund units or other route available to pay the tax; the lien was created to collect rather than silently drop that assessed tax.
- 433c made the pension-gain lien the default and measured its effect in the stylised household arm. The model found more receipts but little change in the main fund-failure measures in the tested cells; the lien stock remained large and rising.
- 511c fixed a separate fund-unit price fault that could create an enormous artificial pension lien on an extreme path. The remaining large lien in the traced path was a consequence of unit-price swings and the rules, not the original bug.
- 434c is an earlier household-arm study of the beneficiary block and revenue ceiling. It is explicitly provisional and uses a different, earlier design. It should not be cited as a result of the new WDT design.
- 508c is the current new-design confirmation rerun. Its brief runs area and end-point rules with the current lien and refund architecture, but it does not contain a pension-specific study or a DB/state-pension model. The decile study 521c is held behind 508c. The initial core results discussed with the author do not by themselves identify pension incidence.

## What this means for the pension trap

The strongest defensible claim is:

**WDT could make the financing of an ageing society less dependent on taxing current labour income, while bringing privately accumulated pension wealth into a broad net-worth-change base and avoiding forced pension liquidation through deferred liens.**

That is materially different from claiming that WDT solves the pension trap. It does not make the worker-to-retiree ratio more favourable, create additional care workers, or automatically finance the State Pension. It changes the fiscal instruments and the distribution of claims on future output.

The design's main pension-related risks are:
1. A large stock of deferred pension liens may delay cash collection for decades.
2. Defined-benefit, annuity, survivor and State Pension treatment is not established by the current pension-lien model.
3. Netting liens reduces the assessed wealth base and effective rate; gross versus net is a council choice.
4. The tax could alter pension saving, drawdown and bequest behaviour, but the current model does not adequately identify those responses.
5. The transition to NI and income-tax retirement is conditional on fund performance and council decisions, not immediate.

## Evidence

- project/WDT.md 1.1-1.3, 3.1-3.10, 4.9-4.10, 5.1-5.4, 6.1-6.5, 9.1-9.4. The document says the base is the change in net worth; pensions are inside it; pension tax that cannot be paid is a lien; receipts build the fund and retire taxes in the listed order.
- project/WDT-attribution.md 2.1-2.6 and 5.1-5.5. Attribution moves the bill/refund but not value; ownership and retained rights follow ordinary property law.
- project/briefs/done/425c-the-pension-gain-tax-of-a-unit-free-line-as-a-lien.md; project/briefs/done/433c-pension-gain-lien-on-by-default.md. The lien is settled at death up to the pension; DB schemes and spouse/dependant transfers are expressly out of scope.
- results/433c-pension-lien-default/report.md. Three seeds, 72 cells; the report labels its scenario outputs and says the lien stock is still rising at year 100.
- project/briefs/done/511c-the-large-pension-lien-and-units-in-wealth-at-death.md; project/progress/done/511c.md. The unit-price failure was corrected; the extreme remaining path is described as the consequence of the model's rules.
- project/briefs/open/508c-the-new-design-confirmation-rerun.md. The current rerun includes the lien architecture but does not ask a pension-specific question; 521c's decile study follows 508c.
- model-specs/household-arm-outputs.md, model-specs/household-arm-paths.md, model-specs/household-arm-i1-floor.md. These define the stylised pension class, accrual and settlement assumptions and their limits.

## What I could not check

I did not inspect the 508c final report because the current main-branch brief still marks the full rerun and report as in progress; the initial core output is not a pension-incidence study. I did not build a legal or actuarial map of UK State Pension, DB, DC, annuity and survivor entitlements. I did not estimate the effect on NI receipts, pension contributions, retirement age, private saving or labour supply. The household-arm results are scenario outputs, not forecasts; the DB and spouse/dependant cases are expressly outside the lien study.

## Suggested next step

After 508c and 521c, commission a pension-specific extension with separate DC pots, DB accrued rights, annuities, State Pension entitlements, survivor benefits, contributions, drawdown, consumption and bequests. First decide which of those are legally and economically part of an individual's WDT net worth; then model liquidity, lien security and settlement without assuming that every pension has a liquid pot.
