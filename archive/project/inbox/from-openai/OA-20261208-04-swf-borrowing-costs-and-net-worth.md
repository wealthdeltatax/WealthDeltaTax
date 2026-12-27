---
id: OA-20261208-04
type: web-research
question: Do sovereign wealth funds lower sovereign borrowing costs or public borrowing, and how should a fixed claim on budget receipts be treated?
in-reply-to: 325r
supersedes: none
repo-commit: b72f6b7
sources: Peppel-Srebrny (2024), Hello from the Other Side, https://onlinelibrary.wiley.com/doi/10.1111/jmcb.13102, read 2026-12-08; IMF GFSM 2014, https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/gfsfinal.pdf, read 2026-12-08, paras 2.39-2.43 and 3.152-3.165; IMF Staff Guidance Note on Sovereign Risk and Debt Sustainability, https://www.elibrary.imf.org/view/journals/007/2022/039/article-A001-en.xml, read 2026-12-08; Moody's Norway Aaa credit opinion 28 Apr 2026, https://www.norges-bank.no/contentassets/65ed68bc853049f7bb671568e77a1489/moodys-2026.pdf, read 2026-12-08; IMF Norway Article IV 2025, https://www.elibrary.imf.org/view/journals/002/2025/248/article-A001-en.xml, read 2026-12-08; IMF New Zealand Article IV 2026, https://www.elibrary.imf.org/view/journals/002/2026/230/article-A001-en.xml, read 2026-12-08; New Zealand Treasury Investment Statement 2025, https://www.treasury.govt.nz/publications/investment-statement/he-puna-hao-patiki-investment-statement-2025, read 2026-12-08; Singapore MOF, Our assets and liabilities, https://www.mof.gov.sg/policies/reserves/our-assets-and-liabilities/, read 2026-12-08; Singapore MOF, What are reserves used for?, https://www.mof.gov.sg/policies/reserves/what-are-the-reserves-used-for/, read 2026-12-08; Australia Department of Finance, Future Fund, https://www.finance.gov.au/government/australian-government-investment-funds/future-fund, read 2026-12-08; Australia PBO, Future Fund drawdown scenarios, https://www.pbo.gov.au/sites/default/files/2023-04/Report%2001%202017%20PDF.pdf, read 2026-12-08; IMF Chile Article IV 2026, https://www.imf.org/en/publications/cr/issues/2026/07/08/chile-2026-article-iv-consultation-press-release-staff-report-and-statement-by-the-577549, read 2026-12-08; Chile Ministry of Finance, sovereign ratings update Sep-Oct 2026, https://www.hacienda.cl/english/news-and-events/news/7970029dbbda6, read 2026-12-08; Alaska Debt Affordability Analysis Jan 2025, https://pfd.alaska.gov/docs/treasurydivisionlibraries/debt-management/state-publications/debt-management-policies/2025_01-final-debt-affordability-report.pdf, read 2026-12-08; Moody's Alaska rating action 17 Jun 2025, https://treasury.dor.alaska.gov/docs/treasurydivisionlibraries/ambba/meeting-minutes/2025_09_26_ambba_packet.pdf, read 2026-12-08; repo: project/briefs/open/325r-do-sovereign-wealth-funds-lower-borrowing-costs-or-public-borrowing.md; model-specs/effects.md; model-specs/comparator.md; project/decisions.md; research/notes/OA-20261127-01-fund-caps-and-excess-release.md; research/notes/OA-20261127-02-reserve-sizing-and-outflow-cover.md; research/notes/OA-20261127-03-drawdown-smoothing-and-protection.md (main b72f6b7)
verified: unverified
confidence: medium
status: new
---

## Answer

**A sovereign wealth fund can improve a government's creditworthiness when it adds genuine external assets and improves consolidated public-sector net worth. The evidence does not show that the mere existence of a fund, or an earmarked claim on future tax receipts, automatically reduces borrowing costs.** If the fund's assets are financed by an equal increase in public debt, the best advanced-economy panel evidence finds no material yield benefit: the liability increase is matched by an asset increase, leaving net worth unchanged.

The strongest directly relevant empirical paper located is Peppel-Srebrny (2024), a panel of 10 advanced economies from 1990 to 2019. It finds that government assets and liabilities both matter for 10-year sovereign yields, but that net worth is the central country-specific fiscal variable. In the preferred specification, a debt increase wholly matched by asset accumulation is neutral for yields. [Reported; Journal of Money, Credit and Banking 56(6), pp.1595-1604; read 2026-12-08.]

This gives a useful conditional sensitivity, not an SWF-specific causal estimate:
- A **1 percentage-point-of-national-income increase in government net worth** is associated with approximately **1.9 basis points lower 10-year yields** in the preferred specification.
- The paper's 2SLS robustness estimate is around **3.7 basis points per 1 percentage point of national income**. [Derived from coefficients in Table 1 and Table 2; read 2026-12-08.]
- If UK debt is around 95% of GDP and all of it eventually repriced at the lower yield, that corresponds to a long-run annual interest saving of about **0.018% of GDP per 1% of GDP increase in net worth**, with an illustrative coefficient range of about **0.013–0.035% GDP**. [Derived; assumes national income approximately GDP, a 95%-of-GDP debt stock, and full repricing. It is not a measured cash saving.]

By contrast, if the fund uses 1% of GDP of assets to **retire 1% of GDP of debt**, the direct coupon saving at the UK's current 3.5–4.2% debt-interest cost is about **0.035–0.042% of GDP per year**. [Derived from OBR October 2026 debt-interest share; mechanical cash saving, not a sovereign-spread effect.] This direct saving is larger than the estimated net-worth/yield channel, but it requires actual debt retirement or reduced issuance.

There is no defensible empirical basis for a fixed **0.5% of GDP per year** debt-service saving simply because a fund exists. The current effect_debt_pct should have a **zero central value unless the model explicitly links fund assets to lower gross borrowing or to an empirically parameterised net-worth/yield channel**. Any non-zero value should be an explicit sensitivity, not a sourced baseline.

## 1. The key distinction: gross debt, net worth and fund assets

### 1.1 What markets appear to price

Peppel-Srebrny (2024) uses a panel of Australia, Canada, Denmark, France, Germany, Japan, the Netherlands, Sweden, the United Kingdom and the United States over 1990–2019. The dependent variable is the 10-year constant-maturity government bond yield. Fiscal variables include government liabilities, financial and non-financial assets, and net worth.

The paper's central findings:
- Government liabilities are positively associated with yields when entered alone.
- Government assets are negatively associated with yields when entered jointly with liabilities.
- When net worth is included, it is the net-worth measure, rather than liabilities alone, that carries the significant relationship.
- The preferred specifications do not reject equal-and-opposite coefficients on assets and liabilities. Thus an increase in debt wholly matched by asset accumulation is neutral for yields. [Reported; paper, abstract, sections 2–3, Tables 1–2 and conclusion; read 2026-12-08.]

This is directly relevant to a fund, but it is not a study of SWFs as a treatment. The government assets include financial and non-financial assets, not only marketable fund portfolios. It is a small advanced-economy panel and does not provide a precise causal yield elasticity for the UK alone.

The implication is straightforward:
- **Fund financed from genuine fiscal surpluses:** external assets rise without an equal new liability; government net worth improves. A lower sovereign risk premium is plausible.
- **Fund financed by new borrowing:** assets and liabilities rise together; net worth is approximately unchanged. No yield benefit should be assumed merely from the fund's gross size.
- **Fund financed by a claim on future budget receipts:** the fund's claim may be an asset at the fund level and a liability at the Treasury level, but the two cancel when the public sector is consolidated. The underlying external assets, if any, are what improve public-sector net worth.
- **Fund holds government bonds issued by the same consolidated public sector:** the internal asset and liability are eliminated. This does not reduce consolidated public debt or create a net asset.

### 1.2 Accounting treatment of a fixed claim on budget receipts

The IMF Government Finance Statistics Manual 2014 gives the relevant rule. Government entities may have separate legal identities and autonomy, but the statistical perimeter is determined by institutional control and economic substance, not merely by the name or legal form of a fund. Passive asset-holding entities that cannot act independently may be treated as artificial subsidiaries of the controlling government unit. [Reported; GFSM 2014, paras 2.39–2.43; read 2026-12-08.]

When government units or entities are consolidated, all internal flows and stock positions are eliminated. The IMF specifically lists grants/transfers, interest, loans, debt securities, other accounts receivable/payable, equity and investment-fund shares as positions to consolidate. A government bond held by another unit in the same consolidated perimeter is eliminated as both an asset and a liability; the corresponding interest flow is also eliminated. [Reported; GFSM 2014, paras 3.152–3.165; read 2026-12-08.]

So a fixed claim on future government receipts is not automatically an asset that lowers sovereign borrowing costs:
- At the **separate entity** level, the fund may record a receivable and the Treasury a payable if there is an enforceable present obligation.
- Within the **consolidated general-government or public-sector** perimeter, a claim between the Treasury and a controlled fund is an internal position and is eliminated.
- A future budget appropriation or policy commitment is not automatically a current debt liability. Recognition depends on whether an actual enforceable obligation exists, the fund's institutional status and the accounting/statistical framework.
- External assets owned by the fund can improve consolidated net worth; the Treasury's promise to transfer money to its own fund cannot create net worth by itself.

A legal ring-fence can still be important for governance and political credibility. But it does not create an additional consolidated public-sector asset merely by giving the fund a priority claim on tax receipts.

## 2. What the main fund precedents actually show

### 2.1 Norway: strongest example of a fund supporting sovereign credit

The Government Pension Fund Global is enormous: the IMF's 2025 Article IV describes it as around **490% of mainland GDP**. The fiscal framework transfers petroleum cash flow into the fund and limits budget transfers over time to the expected real return, currently 3%. [Reported; IMF Norway Article IV 2025, Annex VII; read 2026-12-08; OECD Norway 2026 confirms 3% rule and fund size around 400% of GDP at end-2025.]

Moody's affirmed Norway at **Aaa stable** on 28 April 2026. Its credit opinion explicitly says the exceptionally strong public-sector balance sheet and very low debt-sustainability risk are supported by the GPFG, alongside very strong institutions, fiscal buffers and a long record of fiscal surpluses. [Reported; Moody's, Government of Norway – Aaa stable, 28 Apr 2026, pp.1–2; read 2026-12-08.]

This is evidence that rating agencies recognise a large, externally invested sovereign asset pool as a credit strength. It is not an estimate of how many basis points the fund lowers Norwegian yields. Norway also has substantial oil revenues, a very large external net asset position, high national income, strong institutions and a credible fiscal rule. The fund and the framework cannot be separated from those characteristics.

The IMF also warns that the large fund can create political and fiscal risks: rising reliance on transfers, a growing structural non-oil deficit and procyclical spending when the fund's market value rises. A fund can improve resilience while making the budget more dependent on investment returns. [Reported; IMF Norway Article IV 2025, Annex VII; read 2026-12-08.]

### 2.2 Singapore: strong net assets, but borrowing is not reduced by the reserve mechanism

Singapore is an unusual but informative balance-sheet case:
- The Government says it has a strong net-asset position and no net debt; assets exceed liabilities.
- Most government borrowing is for non-spending purposes. Under the Government Securities Act, proceeds from SGS, T-bills, SSGS and related instruments cannot be spent on ordinary government expenditure; they are invested as part of reserves.
- The Ministry of Finance says the strong net-asset position explains the country's AAA ratings from S&P, Moody's and Fitch. [Reported; Singapore MOF, Our assets and liabilities, updated 22 Oct 2025; read 2026-12-08.]

The reserves contribute materially to public spending through the Net Investment Returns Contribution (NIRC): around **20% of annual government spending**, with an estimated **S$28.48 billion in FY2026**. The Ministry reports that the NIRC has averaged about **3.5% of GDP per year over the past five years**, drawn from returns on assets in excess of liabilities, not simply returns on gross assets. [Reported; Singapore MOF, What are the reserves used for?, updated 4 Mar 2026, paras on NIRC; read 2026-12-08.]

This is not evidence that an SWF automatically reduces debt interest. Singapore's debt issuance is deliberately paired with invested assets, and most proceeds are not available for spending. Its net-asset position, fiscal rules, monetary framework, institutional credibility and investment returns support the rating. It is a strong example of a government using a public balance sheet to earn investment income, but not a direct analogue for an SWF that claims a fixed share of tax receipts while the government continues to borrow for spending.

### 2.3 New Zealand: fund strengthens the balance sheet, but does not replace fiscal adjustment

The New Zealand Superannuation Fund is a statutory long-term savings fund, intended to partially pre-fund future pension costs. The IMF's 2026 Article IV reports net worth of about **NZ$87 billion, or 19.5% of 2025 GDP**, as of March 2026. It says the fund strengthens the Crown balance sheet and reduces the burden on future taxpayers, but cannot substitute for reform of pension parameters. [Reported; IMF New Zealand Article IV 2026, executive summary and fiscal section; read 2026-12-08.]

New Zealand's current ratings are high but not uniformly stable: Moody's Aaa negative, S&P AAA domestic / AA+ foreign stable, and Fitch AA+ negative in 2026. [Reported; New Zealand Treasury, Credit Ratings page, last updated 23 Mar 2026; read 2026-12-08.] The negative outlooks reflect broader fiscal/debt issues, not an absence of the fund. This shows that a meaningful fund asset does not insulate the sovereign from deteriorating fiscal projections.

The NZ Treasury's 2025 Investment Statement includes NZSF in the Crown financial portfolio. It says the Crown's total assets were NZ$571bn and liabilities NZ$380bn at June 2024; net worth was NZ$191bn. It also warns that forecast liabilities are growing faster than assets and net worth is projected to decline. [Reported; NZ Treasury, Investment Statement 2025, executive summary; read 2026-12-08.]

### 2.4 Australia: an earmarked asset does not automatically reduce cash borrowing costs

The Australian Future Fund was established to provide for unfunded public-service superannuation liabilities. At 31 March 2026 it held **A$269.1bn**, comprising A$60.5bn in credits and A$208.5bn in net earnings. No policy-purpose withdrawals had been made; the Government announced in November 2024 that it would not draw down until at least 2032-33. [Reported; Australian Department of Finance, Future Fund page, as at 8 Dec 2026; read 2026-12-08.]

The Australian budget's net-debt measure excludes equity holdings such as Future Fund shares, and also excludes the unfunded superannuation liability. Net financial worth includes both the Fund assets and the superannuation liability. This is an important warning against using one debt measure to claim the Fund has reduced government borrowing. [Reported; Australian Budget Paper 1, 2024-25, Table 7.7 and notes; read 2026-12-08.]

The Parliamentary Budget Office's analysis of delayed Future Fund drawdown found that cash returns from the Fund were outweighed by the higher borrowing costs of financing superannuation cash payments over the relevant period, because much of the Fund's return was unrealised capital gains. [Reported; PBO, Future Fund drawdown scenarios, 2017, section 2.3.2; read 2026-12-08.] Investment gains can raise net worth without providing cash that reduces current debt-service outflows.

### 2.5 Chile: fiscal buffer and rule credibility, not a demonstrated interest discount

Chile's Economic and Social Stabilization Fund is a fiscal buffer that can support spending or debt repayment in adverse conditions. The IMF's July 2026 Article IV says fiscal buffers have shrunk and recommends rebuilding them; the new administration aims to reduce the structural deficit to 1.5% of GDP by 2030 and keep debt below 45% of GDP. [Reported; IMF Chile Article IV 2026; read 2026-12-08.]

In September–October 2026, Fitch, S&P and Moody's affirmed Chile at A-, A and A2 respectively, with stable outlooks. The agencies cited fiscal consolidation, a relatively strong sovereign balance sheet, lower debt than peers and credible macroeconomic institutions. The available rating summaries do not attribute a quantified yield discount to the ESSF itself. [Reported; Chile Ministry of Finance rating summaries, 21 Sep, 25 Sep and 23 Oct 2026; read 2026-12-08.]

### 2.6 Alaska: ratings respond to budget discipline and usable reserves

Alaska's Permanent Fund provides an important source of budget revenue through the percent-of-market-value draw, but the State's January 2025 debt-affordability report describes the credit-rating pressure as arising from falling oil revenue, an unresolved structural budget imbalance and uncertainty over spending priorities. Moody's upgraded Alaska to Aa2 in June 2025, explicitly citing restraint in appropriations from the Fund's Earnings Reserve Account and rebuilding the Constitutional Budget Reserve to nearly US$2.9bn. [Reported; Alaska Debt Affordability Analysis Jan 2025, pp.3–4; Moody's rating action 17 Jun 2025; read 2026-12-08.]

This is evidence that a fund can support a state's fiscal buffer and revenue capacity, but the rating agency highlighted restraint and reserve rebuilding, not the mere size of the Permanent Fund. Alaska's own report says it has no floating-rate debt exposure and has traditionally issued long-term fixed-rate general-obligation debt. [Reported; Alaska Debt Affordability Analysis Jan 2025, p.14; read 2026-12-08.]

## 3. What the rating agencies and IMF actually recognise

Across the country examples, the recurring credit strengths are:
- large liquid or externally invested assets that are available to absorb shocks;
- a strong consolidated public-sector balance sheet and net worth;
- a transparent fiscal rule governing transfers and withdrawals;
- credible institutions, independent oversight and reliable reporting;
- low or declining public debt and sustainable primary balances;
- sufficient liquidity to meet near-term financing needs.

The recurring weaknesses are:
- large structural deficits despite large fund assets;
- reliance on volatile investment or commodity returns to finance recurrent spending;
- unclear withdrawal rules or discretionary transfers;
- earmarked assets that cannot be liquidated when needed;
- rising spending commitments and weak fiscal adjustment;
- opaque or off-budget fund operations.

The IMF's 2022 Sovereign Risk and Debt Sustainability Guidance Note says claims between government units within the same public-sector perimeter must be consolidated: cross-holdings are not external claims on the consolidated government. It also warns that non-market public debt issuance that shores up a public entity without addressing an underlying fiscal imbalance can itself be a source of risk. [Reported; IMF Staff Guidance Note, 2022, section on consolidation of cross-holdings; read 2026-12-08.]

No rating agency or IMF source reviewed provides a general “SWF lowers sovereign borrowing costs by X basis points per 1% GDP in assets” rule. Norway and Singapore are clear cases where large assets are recognised as credit strengths, but they are not causal estimates. New Zealand and Chile show that fiscal stress and rating outlooks can deteriorate despite existing funds.

## 4. Quantifying the interest-saving channel

### 4.1 Net-worth/yield channel

The Peppel-Srebrny panel provides the best direct estimate found. Its preferred specification's net-worth coefficient is −1.885. Given that fiscal variables are expressed as shares of national income and the dependent variable is a yield in percentage points, a one-percentage-point improvement in net worth corresponds to roughly a **1.9 basis-point fall in the 10-year yield**. The 2SLS robustness coefficient of −3.706 corresponds to about **3.7 basis points**. [Derived from paper Tables 1–2; read 2026-12-08.]

Using UK public debt around 95% of GDP, and assuming all of it eventually reprices at the lower yield:
- central: 1.9 bp × 95% debt = about **0.018% GDP per year**;
- illustrative lower-to-upper coefficient range: 1.4–3.7 bp × 95% debt = about **0.013–0.035% GDP per year**.

This is a long-run upper bound on the cash interest effect after refinancing, not an immediate saving. The study is a 10-country panel and its yield effect is not specific to a new UK fund. It should be treated as a sensitivity, not a calibrated promise.

### 4.2 Direct debt-retirement channel

If the government uses 1% of GDP of fund assets to retire 1% of GDP of outstanding debt, it reduces gross debt and saves the coupon on the retired stock. At a 3.5–4.2% annual debt-interest cost, the mechanical saving is **0.035–0.042% GDP per year for each 1% GDP of debt retired**. This assumes the fund is liquid, the debt can be retired or not refinanced, and the interest cost on the retired stock is close to the stated average.

This is a direct debt-volume effect, not a credit-spread effect. If the fund holds the asset instead of retiring debt, the direct coupon saving does not occur.

### 4.3 Fund investment returns are a third channel

A fund can produce investment income that is transferred to the budget, as in Singapore. This is not a reduction in borrowing costs. It is a return on assets, net of investment costs, currency exposure, market volatility and any liability that the assets are intended to cover.

If fund assets are financed by new borrowing, the relevant comparison is the risk-adjusted return on assets versus the marginal cost of debt. A positive expected return does not guarantee a positive realised carry, and unrealised capital gains do not necessarily provide cash for current debt service. Australia's Future Fund experience illustrates this distinction.

## 5. Implications for effect_debt_pct and the WDT fund

The current effect_debt_pct is described in the effects specification as an extra annual inflow to the fund from lower public borrowing/debt-service costs. That is not directly generated by the current fund architecture. It requires a modelled causal chain:

1. The fund receives genuine external assets or fiscal surpluses.
2. Those assets either reduce government borrowing/debt stock or improve consolidated public-sector net worth.
3. Lower debt or improved net worth reduces interest costs or new-issue yields.
4. Only the resulting cash savings can be transferred to the WDT fund as a debt-service inflow.

A statutory claim on tax receipts alone does not establish steps 1–3. If the Treasury transfers money to a controlled fund, the transfer is internal in consolidated public-sector accounts. If the Treasury borrows to make the transfer, liabilities rise alongside fund assets. If the fund holds government debt, that internal debt is eliminated on consolidation.

### Recommended model treatment

- **Evidence-based central for debt-service inflow from fund existence alone: 0.0% GDP per year.**
- **Conditional net-worth/yield sensitivity:** around 0.018% GDP per year for each 1% GDP increase in consolidated net worth, with an illustrative range of 0.013–0.035% after full repricing.
- **Conditional direct debt-retirement sensitivity:** around 0.035–0.042% GDP per year for each 1% GDP of debt actually retired, at current UK debt-interest costs.
- **Investment-return income:** model separately using the fund's expected and realised portfolio return, not as debt-interest savings.

The existing 0–1% GDP per year range for effect_debt_pct is far wider than the direct evidence supports if interpreted as interest savings. It can remain as a deliberately broad scenario sweep, but should not be given an empirical central value. The model should distinguish annual flows from the accumulated stock of fund assets: the net-worth/yield effect depends on the stock, while debt-service savings depend on the debt stock actually retired or refinanced.

## What I could not check

1. No sovereign-yield panel regression was rerun. The 2024 paper's coefficients are transcribed and interpreted from its published tables.
2. No UK-specific causal estimate of an SWF's effect on gilt yields was found.
3. No exact yield-saving coefficient was found for Chile's ESSF, Alaska's Permanent Fund, New Zealand's NZSF or Australia's Future Fund.
4. The Peppel-Srebrny coefficient is an advanced-economy panel estimate of government net worth, not a fund-specific estimate and not a guarantee of causality for a particular UK design.
5. The 0.013–0.035% GDP range assumes full repricing of a 95%-of-GDP debt stock. The actual annual cash saving would phase in as debt matures or is refinanced.
6. The legal/accounting treatment of a WDT fund's future budget claim cannot be settled without its proposed legal form, control rights, enforceability, beneficiary rights and consolidation perimeter.

## Suggested next step

The guru should not retain a non-zero effect_debt_pct central as a generic “SWF lowers borrowing costs” assumption. Either set it to zero pending an explicit debt-retirement mechanism, or replace it with a conditional link from the fund's accumulated external assets to consolidated net worth and then to sovereign yields. Keep direct debt retirement, net-worth/yield effects and investment returns as three separate channels.
