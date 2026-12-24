---
id: OA-20261208-08
type: web-research
question: How much does a household wealth loss reduce consumption, and how much could a symmetric WDT loss refund stabilise?
in-reply-to: 329r
supersedes: none
repo-commit: b72f6b7
sources: Bank of England, Wealth effects in the UK economy (Quarterly Bulletin 2009 Q3), https://www.bankofengland.co.uk/quarterly-bulletin/2009/q3/wealth-effects-in-the-uk-economy, read 2026-12-08; Bank of England Staff Working Paper 1,3xx (2026), https://www.bankofengland.co.uk/working-paper/2026/wealth-effects-of-mortgage-rate-changes-on-household-consumption, read 2026-12-08; Bank of England, Household debt, consumption and income shocks (2021), https://www.bankofengland.co.uk/working-paper/2021/household-debt-consumption-and-income-shocks, read 2026-12-08; OECD, Automatic stabilisers in the OECD and beyond: a closer look at automatic fiscal stabilisers (2018), https://www.oecd.org/content/dam/oecd/en/publications/reports/2018/07/automatic-stabilisers-in-the-oecd-and-beyond_eb1d1b3c/9789264301077-en.pdf, read 2026-12-08; HMRC, Capital Gains Tax: losses and relief, https://www.gov.uk/capital-gains-tax/losses, read 2026-12-08; Paiella & Pistaferri (2015), The Life-Cycle and Consumption Response to Household Wealth Changes, https://doi.org/10.1016/j.jmoneco.2015.08.004, read 2026-12-08; Case, Quigley & Shiller (2013), Wealth Effects Revisited 1975–2012, https://www.nber.org/papers/w18667, read 2026-12-08; repo: project/briefs/open/329r-consumption-wealth-effects-and-the-macro-effect-of-loss-refunds.md; model-specs/effects.md; model-specs/lever-register.md (T1); results/311c-effects-stage-one/report.md (main b72f6b7)
verified: unverified
confidence: medium
status: new
---

## Answer

The best UK evidence suggests that **a £1 change in household wealth changes consumption by around 4–5 pence over the relevant adjustment horizon**. The Bank of England's 2026 household-level study estimates a housing-wealth MPC of about **4 pence per £1** for mortgagors. The Bank's earlier UK evidence gives a broader long-run wealth-effect range of around **4–6 pence per £1**. The precise response depends on asset class, liquidity, leverage and household type.

This does not mean that 4–6% of the wealth loss is automatically paid as a refund. It means that a £1 wealth loss is associated with a consumption reduction of roughly 4–6p. If the WDT refund restores a fraction T1 of that lost wealth, and the consumption response is approximately linear and symmetric, it avoids the same fraction of the wealth-effect consumption fall:

[
\text{consumption loss avoided per £1 wealth loss}
= T1 \times MPC_{wealth}
]

Using a central MPC of 4p:
- T1 = 0.25 avoids about **1p** of consumption reduction per £1 wealth loss;
- T1 = 0.50 avoids about **2p**;
- T1 = 0.75 avoids about **3p**;
- T1 = 1.00 avoids about **4p**.

The **0.25–1.00 T1 range is not empirically calibrated**. It is a design range for the fraction of a negative real return that the fund promises to absorb. The literature estimates the MPC out of wealth, not the share of losses a public fund will guarantee. If the design promises a full symmetric refund, T1 = 1 is a design choice; if reserve limits, lifetime caps or eligibility restrictions reduce actual payouts, effective T1 will be lower.

A crucial model limitation: in the current effects specification, T1 dampens household negative wealth returns. It does **not** model the resulting consumption, GDP, wage or tax-receipt response. The consumption stabilisation calculated below is therefore an external macro channel, not an effect currently represented in the model.

## 1. UK marginal propensity to consume out of wealth

### 1.1 Housing wealth

The Bank of England's 2026 staff working paper uses linked household mortgage and consumption data to estimate how mortgage-rate changes affect consumption. Its preferred estimate implies a marginal propensity to consume of around **4p per £1 change in housing wealth** for mortgagors. The effect is stronger for highly leveraged and younger households. The authors find little evidence of strong asymmetry between rate rises and rate falls in their main specifications. [Reported; BoE Staff Working Paper 2026, abstract and results; read 2026-12-08.]

This is the most directly relevant recent UK estimate for housing wealth. It is not a study of all households: it concerns mortgagors with observable mortgage repricing and linked spending data. The event window is relatively short (around six to twelve months after mortgage-rate changes), and the identified effect includes a collateral/borrowing channel as well as a pure wealth effect.

The Bank's 2009 Quarterly Bulletin review summarises UK and international estimates and places the long-run consumption response to wealth changes at around **4–6p per £1**. It notes that UK household financial wealth is heavily concentrated in pensions, which are less liquid than directly held shares. [Reported; BoE Quarterly Bulletin 2009 Q3, section 2; read 2026-12-08.]

### 1.2 Financial wealth and total wealth

The UK evidence for financial wealth is less clean than for housing because much financial wealth is held in pensions and insurance products, and only a minority of households directly hold equities. The BoE's 2009 review places the overall long-run UK wealth effect in the same broad 4–6p range, but it does not imply that every asset class has the same MPC.

International household-level evidence provides a lower-end check:
- Paiella and Pistaferri (2015) estimate that an unexpected €1 increase in household wealth in Italy raises annual consumption by roughly **2–3 cents**, with housing wealth an important component. [Reported; Journal of Monetary Economics 71, 2015; read 2026-12-08.]
- Case, Quigley and Shiller (2013) find that changes in housing wealth have a larger and more robust relationship with consumption than changes in stock-market wealth in their US aggregate analysis. They also find that housing-wealth declines can have consumption effects at least as large as increases. [Reported; NBER WP 18667, 2013; read 2026-12-08.]

For a UK-wide sensitivity, a reasonable evidence description is:
- central: **4p per £1 wealth change**;
- range: **2–6p per £1**, reflecting asset composition and the variation between UK and comparable-country estimates.

This is a consumption MPC, not a tax refund rate. It is not a precise estimate for the WDT payer group. WDT payers are wealthier than the average household, and their wealth includes housing and pensions; their marginal propensity to consume out of total wealth may be lower than the average. Highly leveraged homeowners can be more responsive.

### 1.3 Losses, asymmetry and speed

The 2026 BoE mortgage study finds little evidence of a strong asymmetry between mortgage-rate increases and decreases in its main consumption results. That is reassuring for using a roughly symmetric housing-wealth MPC, but the experiment is about rate-induced housing wealth and cash-flow changes, not a direct WDT refund.

Other evidence is mixed:
- Case, Quigley and Shiller find that housing-wealth declines can reduce consumption at least as much as increases raise it.
- The BoE's 2021 household-debt study finds that indebted households adjust consumption more strongly when income falls than when income rises; the evidence for an analogous asymmetry in wealth responses is less robust.
- The BoE's 2009 review emphasises that housing wealth can affect consumption through collateral and borrowing constraints, not just through perceived lifetime wealth.

A reasonable interpretation is that the **wealth-effect channel is approximately symmetric around 4p per £1 for housing wealth in the recent UK study, but downside asymmetry remains plausible for indebted households**. The response is not instantaneous: the recent BoE evidence identifies effects over months following mortgage repricing, while the older wealth-effect literature often measures a longer adjustment over several years.

## 2. What the WDT refund would do to consumption

For a £100 fall in household wealth, using a 4p central wealth MPC:
- without a refund, the estimated wealth-effect consumption reduction is about **£4**;
- a 25% refund of the loss restores £25 of wealth and avoids about **£1** of that consumption reduction;
- a 50% refund restores £50 and avoids about **£2**;
- a 75% refund restores £75 and avoids about **£3**;
- a 100% refund restores £100 and avoids about **£4**.

At the 2–6p MPC range, a full refund avoids around £2–£6 of consumption reduction per £100 wealth loss. A 25% refund avoids around £0.50–£1.50; a 50% refund avoids £1–£3.

This is the effect of restoring the lost wealth stock. A cash refund may also have an immediate liquidity effect, particularly for households facing a credit constraint. The BoE's 2026 mortgage study estimates a much larger MPC out of cash-on-hand than out of housing wealth in its mortgage-repricing setting. That is a distinct channel and should not be added mechanically to the wealth effect: the study's cash-flow shock is not the same as a general WDT cash refund.

The refund form matters:
- **Cash refund:** restores wealth and supplies liquid funds. It can support spending directly, especially for indebted or liquidity-constrained households.
- **Transferable SWF units:** restore a claim on fund value and may be saleable, but are not necessarily as liquid or immediately spendable as cash. Their consumption effect depends on marketability, valuation confidence and collateral treatment.
- **Lifetime cap / reserve constraints:** reduce the effective fraction actually paid in a severe downturn. The nominal guarantee may be 100%, while the effective payout share can be lower if the cap or fund's liquidity binds.

## 3. Automatic stabilisers and existing loss relief

### 3.1 Automatic stabilisers

The OECD's 2018 analysis estimates that automatic stabilisers absorb around **54% of a stylised market-income shock in the UK**. The components are approximately:
- direct taxes: 31 percentage points;
- cash benefits: 11 percentage points;
- social contributions: 12 percentage points.

[Reported; OECD, Automatic stabilisers in the OECD and beyond, 2018, Figure 2 and country data; read 2026-12-08. The calculation uses a modelled market-income shock and the tax-benefit system around 2016.]

This is a useful benchmark for income-shock insurance, but it is not a wealth-loss refund. It applies to earnings and market income; it does not show that the tax-benefit system absorbs 54% of a fall in house prices, pensions or shares. It also reflects the full tax-benefit system, not a single fund.

The WDT loss refund would be a different stabiliser: it would automatically transfer resources to people whose measured wealth has fallen, including asset-rich households who may not qualify for ordinary means-tested benefits.

### 3.2 Tax loss relief

UK CGT loss relief is not equivalent to a symmetric mark-to-market refund:
- individuals can deduct realised capital losses from realised gains;
- unused losses can generally be carried forward to offset future gains;
- losses do not normally produce an unconditional cash refund where the taxpayer has no gains;
- unrealised asset-price declines do not create an immediate refundable tax credit.

[Reported; HMRC, Capital Gains Tax: losses and relief; read 2026-12-08.]

Corporate tax losses can also be carried forward or relieved against profits under specific rules, but again this is not an immediate symmetric cash refund for all asset-value losses.

The WDT refund guarantee is therefore materially different from existing UK tax-loss relief. There is no UK administrative precedent from which to estimate its payout rate or its macroeconomic consumption effect.

## 4. What T1 means in the model

The current T1 lever is defined as a share of a household's negative real wealth return that is dampened after the other wealth-growth and migration effects. It directly changes the household's modelled wealth path.

The effects specification does not currently feed the resulting household consumption response back into GDP, wages or tax receipts. The T1 effect is therefore a wealth-protection mechanism in the model, not yet a macro consumption-stabiliser mechanism.

The Stage-One effects report finds that T1 is one of the strongest effects in the current coarse sweep: a 0.75 setting improves the relevant break-even by around five years in the reported case, while 1.0 improves it by around six years. [Reported; results/311c-effects-stage-one/report.md, T1 results; main b72f6b7.] Those are internal model outcomes, not empirical evidence for a 75–100% consumption stabilisation effect.

### Recommended interpretation

- **T1 as a refund fraction:** 0.25–1.0 is a design sweep. There is no empirical basis for a central value or probability distribution.
- **T1 as a consumption-shock offset:** under a linear and symmetric wealth MPC, it offsets the same fraction of the wealth-effect consumption fall. At T1 = 0.25–1.0 and an MPC of 2–6p, it avoids 0.5–6p of consumption reduction per £1 wealth loss.
- **Central consumption MPC:** 4p per £1 of wealth change; range 2–6p.
- **Central T1:** no empirical central. If the fund's legal promise is full symmetric refunds, T1 = 1 is the design value. If the guarantee is capped or reserve-constrained, effective T1 should be measured from actual payouts rather than assumed.

A useful separate model parameter would be an MPC out of cash refunds, with a different value from the MPC out of restored wealth. The model could then distinguish the wealth-preservation effect from the immediate liquidity effect.

## 5. Recommendation

Do not change T1 based on the MPC literature. Keep 0.25–1.0 as a deliberate design range and state explicitly that it is not empirically estimated. Add the consumption channel as a separate coarse effect:
- central wealth MPC: 0.04;
- range: 0.02–0.06;
- consumption loss avoided: T1 × MPC × wealth loss;
- separate cash-refund liquidity effect if the model later includes it.

This would let the project say something quantitatively grounded: a full £1 wealth-loss refund avoids roughly 2–6p of the associated wealth-effect consumption fall, central about 4p. A 50% refund avoids about 2p per £1 lost. It does **not** imply that the refund pays 50% of household spending or that 50% of the wealth loss would otherwise have been consumed.

## What I could not check

1. No UK study was found that directly measures the consumption response to an unconditional WDT-style refund against annual mark-to-market wealth losses.
2. The 2026 BoE housing MPC is estimated for mortgagors with observable mortgage repricing, not the full population of WDT payers.
3. No reliable UK MPC out of pension wealth alone was found. Pension wealth is less liquid and may have a lower short-run consumption response.
4. The OECD's 54% automatic-stabiliser estimate is for market-income shocks using an older tax-benefit system, not wealth shocks.
5. The UK tax-loss-relief system does not provide a close analogue for unconditional refunds of unrealised wealth losses.
6. No direct estimate was found of the MPC out of SWF units, particularly if they are transferable but not immediately cash-redeemable.

## Suggested next step

The guru should keep T1 as a design assumption and add a separate 0.04 central wealth-MPC channel if the model is to capture consumption stabilisation. Keep the cash-refund liquidity effect separate from the wealth effect, and do not describe T1 itself as an empirically measured consumption offset.
