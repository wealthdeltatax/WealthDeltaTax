---
id: OA-20261212-02
type: web-research
question: What evidence supports reduced-form closures for the self-limiting effects of wealth and income taxes, asset-market pressure, and government borrowing costs?
in-reply-to: 376r
supersedes: none
repo-commit: 8ae44f6
sources: https://ifs.org.uk/journals/behavioural-responses-wealth-tax (read 2026-12-12); https://onlinelibrary.wiley.com/doi/full/10.1111/1475-5890.12283 (read 2026-12-12); https://www.aeaweb.org/articles?from=j&id=10.1257%2Fpol.20150290&page=564&per-page=21 (read 2026-12-12); https://swlb1.aeaweb.org/articles?id=10.1257%2Fpol.20200258 (read 2026-12-12); https://academic.oup.com/qje/article-abstract/135/1/329/5584349 (read 2026-12-12); https://microeconomicinsights.org/wealth-taxation-and-wealth-accumulation-theory-and-evidence-from-denmark/ (read 2026-12-12); https://www.nber.org/papers/w11357 (read 2026-12-12); https://www.sciencedirect.com/science/article/pii/S0304405X11000857 (read 2026-12-12); https://www.elibrary.imf.org/view/journals/002/2020/247/article-A001-en.xml (read 2026-12-12); https://www.federalreserve.gov/Pubs/ifdp/2008/940/ifdp940.pdf (read 2026-12-12); https://www.ecb.europa.eu/pub/pdf/scpops/ecbocp91.pdf (read 2026-12-12); https://pubs.aeaweb.org/doi/10.1257/jel.50.1.3 (read 2026-12-12); https://www.imf.org/en/publications/wp/issues/2018/06/13/are-elasticities-of-taxable-income-rising-45925 (read 2026-12-12); https://www.gov.uk/government/publications/estimating-scottish-taxpayer-behaviour-in-response-to-scottish-income-tax-changes-introduced-in-2018-to-2019/estimating-scottish-taxpayer-behaviour-in-response-to-scottish-income-tax-changes-introduced-in-2018-to-2019 (read 2026-12-12); https://ifs.org.uk/publications/estimating-size-and-nature-responses-changes-income-tax-rates-top-incomes-uk-panel (read 2026-12-12); https://www.iza.org/en/publications/dp/16432/taxation-and-migration-by-the-super-rich (read 2026-12-12); https://onlinelibrary.wiley.com/doi/10.1111/jmcb.13102 (read 2026-12-12); repo: model-specs/effects.md; model-specs/capital-allocation-note.md; model-specs/pace.md; model-specs/lever-register.md; project/decisions.md; project/inbox/from-openai/OA-20261208-01 to -12; project/inbox/from-openai/OA-20261211-03 and -04 (main 8ae44f6)
verified: unverified
confidence: medium
status: new
---

## Answer

**The self-limiting question needs at least two separate response functions, not one “wealth-tax elasticity”: (1) erosion of the taxable base through avoidance, under-reporting, portfolio shifting and migration; and (2) slower real accumulation because the tax reduces the after-tax return to saving and investment.** The evidence shows both can matter, but the size depends heavily on tax design, taxpayer group, asset coverage, reporting and time horizon. The empirical range is wide; it does not support a single UK WDT parameter.

A third, distinct channel is market feedback: forced sales can depress prices when sales are large relative to market depth, while fund purchases can create price pressure in the opposite direction. These effects are asset-class- and horizon-specific. The evidence does not provide a WDT-specific UK price-impact coefficient. A fourth channel, government borrowing costs, appears to depend on consolidated public net worth and actual debt supply, not the mere existence or gross size of a fund.

The most defensible reduced-form architecture is therefore:
- an **accumulation response** parameter: elasticity of real wealth accumulation with respect to the net-of-tax return, separate from reporting and relocation;
- a **tax-base response** parameter: taxable/declared wealth response to the effective tax wedge, with separate avoidance, asset-shifting and migration components where data permit;
- an **asset-market impact** function: price impact per sale/purchase relative to asset-class market depth and execution horizon;
- a **sovereign-yield** sensitivity: basis-point change per percentage-point change in consolidated public net worth or debt supply, not a blanket annual fund dividend.

The evidence below supplies study-specific ranges and examples. These are not pooled estimates and no one study is selected as the WDT central case.

## 1. Keep the two forms of erosion apart

The distinction in the brief is essential:

1. **Base erosion:** the asset still exists, but becomes harder to tax or disappears from the measured base. Examples: under-reporting, evasion, legal avoidance, transfer to an exempt asset class or entity, relocation of the owner, or a change in valuation/reporting. This can reduce receipts without reducing the economy's actual capital stock.
2. **Taxable-delta erosion / real accumulation response:** the household or business genuinely accumulates less wealth because the after-tax return is lower. It can arise through lower saving, different investment, consumption, reduced business formation or a change in bequests. The base is smaller because actual wealth grows more slowly, even if it remains fully declared and resident.

There is also a **mechanical tax wedge**: the tax itself reduces the amount of the return retained after tax. That is already part of the WDT arithmetic and must not be counted again as a behavioural saving response. The extra behavioural parameter should capture only changes in decisions beyond this mechanical reduction.

The same distinction applies to income tax. The taxable-income elasticity (ETI/TIE) is a response of reported taxable income to the net-of-tax rate. It can combine labour supply, effort, income timing, legal deductions, avoidance, evasion and migration. It is not a pure labour-supply elasticity, nor a direct estimate of the long-run growth of the economy.

## 2. Accumulation response: the after-tax return changes real wealth growth

### Wealth-tax evidence

**Denmark (reported empirical and modelled results):** Jakobsen, Jakobsen, Kleven and Zucman use administrative wealth records and the large reduction/abolition of Denmark's wealth tax beginning in 1989. They find clear short- and medium-run wealth-accumulation effects, larger for the very wealthy than for moderately wealthy households. Their life-cycle model, calibrated to the quasi-experiment, simulates wealth about 30% higher after 30 years without the tax, with a long-run elasticity of wealth to the net-of-tax return around 0.7 at the top. The authors explain that part is mechanical (the same pre-tax saving earns a higher net return), while much of the modelled long-run difference is a behavioural increase in saving. [Reported/modelled by authors; QJE 135(1), 2020; read 2026-12-12. The 30-year result is a calibrated simulation, not a directly observed 30-year treatment effect.]

This is the clearest evidence that a wealth tax can slow real accumulation, but the Danish tax, rates, thresholds and period differ from the WDT design. The response is heterogeneous by wealth rank. The long-run parameter is a model-based interpretation of a reform, not a portable UK coefficient.

**Sweden (reported):** Seim estimates net-of-tax-rate elasticities of taxable wealth between 0.09 and 0.27. His decomposition and difference-in-differences results suggest responses are primarily evasion and avoidance rather than reduced saving. This is useful precisely because it warns against interpreting every observed taxable-wealth response as a change in real accumulation. [Reported; AEJ: Economic Policy 9(4), 2017; read 2026-12-12.]

**Cross-study synthesis (reported):** Advani and Tarrant review the empirical wealth-tax literature and argue that, for a well-designed broad-based wealth tax, the taxable base could be reduced by 7–17% at a 1% tax rate after allowing for differences in design and international migration assumptions. This is their synthesis for a hypothetical well-designed tax, not a measured UK effect or a confidence interval. They stress that tax base breadth, equal treatment of asset classes, third-party reporting, exit charges and enforcement matter. [Reported; Fiscal Studies 42(3–4), 2021; read 2026-12-12.]

### Candidate reduced-form parameter

For the real accumulation block, the relevant parameter is:

- `epsilon_acc`: elasticity of real wealth accumulation (or the saving/wealth path) with respect to the net-of-tax return; dimensionless.
- It should apply to the after-tax return or to the saving/accumulation decision, not to the declared tax base directly.
- A defensible literature description spans low/moderate responses in Sweden (0.09–0.27 for taxable wealth, mostly not saving) and a larger, model-implied long-run response around 0.7 at the top in Denmark. Those estimates are not a clean common range for the same object; use them as separate empirical anchors, not as a pooled interval.
- The model should distinguish the mechanical net-return reduction from the additional behavioural response. A parameter on the total wealth growth rate without that separation would double-count the tax itself.

No UK study directly estimates the WDT-specific response of payer wealth accumulation to a broad annual tax on net wealth change. No payer-specific saving/reinvestment rate is identified by the public UK evidence already reviewed in OA-20261208-01. The 0.0%, 1.1% and 2.1% wealth/GDP situations therefore remain environmental anchors, not estimates of this behavioural elasticity.

## 3. Portfolio choice, avoidance, under-reporting and migration: taxable-base erosion

### Wealth-tax evidence

**Sweden (reported):** Seim's elasticity range is 0.09–0.27. Cross-checking self-reported assets against asset information unavailable to the tax agency indicates around one-third of the estimated elasticity comes from under-reporting. Difference-in-differences results point to evasion and avoidance rather than changes in saving. The tax was applied in a context with reporting weaknesses; this is not a forecast for a broad, third-party-reported tax base.

**Switzerland (reported):** Brülhart, Gruber, Krapf and Schmidheiny find that a one-percentage-point reduction in a canton’s wealth-tax rate raises reported taxable wealth by at least 43% after six years. In two cantons with quasi-randomly assigned reforms, 24% of the effect is attributed to taxpayer mobility and 21% to a concurrent rise in housing prices; savings responses explain at most a small share of the remainder, which the authors interpret as substantial evasion in a setting without third-party reporting of financial wealth. This 43% is a reduced-form change in declared wealth for a particular tax-rate change, not a 43% elasticity and not a WDT parameter. [Reported; AEJ: Economic Policy 14(4), 2022; read 2026-12-12.]

**Catalonia (reported):** Advani and Tarrant summarise evidence from a temporary wealth tax where the taxable-wealth elasticity was estimated at 32.4 after four years, but total wealth including exempt assets did not respond (estimated elasticity −2, statistically insignificant). The authors interpret this as portfolio shifting into tax-advantaged assets rather than a real reduction in total wealth. The temporary two-year duration also limits transferability to a permanent tax. [Reported; Durán-Cabré et al. (2019), as discussed in Advani and Tarrant, 2021; read 2026-12-12.]

**Migration (reported, group-specific):** the HMRC deemed-domicile evaluation and the IZA study reviewed in OA-20261208-07 find responses among unusually mobile non-domiciled / super-rich groups. HMRC's 2017 reform estimates that affected remittance-basis taxpayers were 4–5% more likely to leave, and long-stayers under the 15-year rule 10–12% more likely to leave; these are relative changes in leaving likelihood, not a percentage of the total wealth base. The IZA study's estimate is a 0.26 percentage-point increase in emigration probability per 1% fall in the net-of-average-tax rate, with an upper estimate around 0.4 percentage points for its studied population. Neither study yields a wealth-weighted annual migration flow for all WDT payers. [Reported; HMRC 2024 and Advani, Burgherr & Summers, IZA DP 16432; read 2026-12-08 in the prior note, source pages re-read 2026-12-12.]

### Income-tax comparison: taxable-income elasticity

The income-tax literature is useful as a comparison of behavioural measurement, not as a direct substitute for a wealth-tax elasticity.

- **General literature (reported):** Saez, Slemrod and Giertz's review emphasises that ETI is a reduced-form response of taxable income to the net-of-tax rate, combining real and reporting responses, and that estimates vary substantially by population, tax reform and time horizon. A cross-country IMF study of top income earners finds a median ETI around 0.2 in its short-window estimates; its longer-window difference-in-differences estimates are around 0–0.3. The authors warn that the estimates are widely dispersed and sensitive to outliers. These are top-income ETIs, not wealth-accumulation elasticities. [Reported; Saez, Slemrod & Giertz, JEL 50(1), 2012; Klemm et al., IMF WP/18/132, 2018, Table 1; read 2026-12-12.]

- **UK top incomes (reported, different methods):** Brewer, Saez and Shephard estimate an elasticity around 0.46 for the UK's top 1%, using historical tax-rate changes. The authors caution that their income measure is closer to broad income than taxable income and that the estimate may be affected by simultaneous changes in inequality. HMRC's analysis of the 50% additional rate used 0.45 as its central TIE, with estimates varying from 0.48 to 0.71 under alternative controls. IFS's later analysis of the same reform estimates 0.31 for the first year using its preferred forestalling correction and 0.83 for the second year; an alternative correction gives 0.58 and 0.95. Near the £150,000 threshold, IFS estimates are lower, around 0.1–0.2. These differences show the sensitivity to timing, forestalling, sample selection and specification. [Reported; Brewer et al. 2010; HMRC 2012; Browne & Phillips 2017; read 2026-12-12.]

- **Interpretation:** income tax changes the price of current taxable earnings and can induce changes in labour supply, effort, income timing, incorporation, pension contributions and avoidance. Wealth tax changes the return to holding/accumulating a stock, and creates portfolio, valuation, reporting and relocation margins. The two taxes have different bases and adjustment horizons. An income-tax ETI should not be copied into the WDT wealth-growth equation.

### Candidate reduced-form parameter

For taxable-base erosion, the natural object is:

- `epsilon_declared`: elasticity of declared/taxable wealth with respect to the net-of-tax return or effective wealth-tax wedge; dimensionless, with the tax-rate and return definition stated explicitly.
- It should be decomposed where possible into `epsilon_avoid` (under-reporting/avoidance), `epsilon_portfolio` (shifting into exempt or under-taxed assets), and `epsilon_migration` (change in resident taxable wealth due to relocation).
- If data do not identify the components, show a combined declared-base response and mark it as a reduced-form aggregate. Do not also apply the component elasticities.
- A broad base, common valuation rules, third-party information, anti-avoidance, exit treatment and enforcement should reduce the scope for some margins, but the evidence does not quantify the WDT-specific residual.

The key caution is that the 7–17% IFS synthesis, the Swedish elasticity and the Swiss 43% response are not directly comparable. They use different tax-rate changes, base definitions, time horizons and institutional contexts. The evidence supports a range of mechanisms and the need for design sensitivity; it does not identify a single WDT base-loss percentage.

## 4. Asset-price impact: forced sales and fund demand

### Forced sales

There is strong evidence that constrained institutional sales can move prices, but the effect depends on asset class, trade size, market depth, distress and execution horizon.

- Coval and Stafford study mutual-fund transactions driven by large inflows and outflows. Forced selling by funds facing outflows creates price pressure in common holdings; future flow-driven trades can be predictable and front-run. The paper establishes the mechanism, not a universal price-impact coefficient for household tax payments. [Reported; Journal of Financial Economics 86(2), 2007; read 2026-12-12.]
- Ellul, Jotikasthira and Lundblad find that insurance companies constrained by regulation are more likely to sell downgraded corporate bonds; bonds exposed to higher forced-sale probability experience price declines and subsequent reversals. Effects are larger when the seller sector is distressed and alternative buyers' capital is scarce. [Reported; Journal of Financial Economics 101(3), 2011; read 2026-12-12.]
- An IMF U.S. financial-sector stress analysis estimates price impact by comparing sale volumes with market depth. In its normal-market calibration, a US$1bn sale is associated with estimated impacts of 0.1 basis points for U.S. Treasuries, 3.6bp for investment-grade corporate bonds, 6.5bp for high-yield bonds, 18bp for leveraged loans and 13.3bp for emerging-market debt. In the 2008-volatility calibration, the corresponding estimates are 0.3bp, 7.7bp, 22.3bp, 64bp and 45.3bp. [Reported; IMF Country Report 20/247, 2020, Appendix Table XII.7; read 2026-12-12.] These are U.S. market model estimates, not UK estimates and not WDT liquidation forecasts.

This evidence implies that a single “forced-sale discount” applied to all wealth is not defensible. Housing, private businesses, listed equities, sovereign bonds, investment-grade credit, high-yield debt and private assets have different liquidity and valuation processes. The sale volume must be compared with average daily volume/market depth and spread over an execution horizon. A sale need not destroy wealth: some price impact may reverse after forced selling ends.

### Fund demand and asset-price support

- The ECB's 2008 review of sovereign wealth funds stated that no rigorous study had yet quantified the asset-price impact of SWF capital flows; it considered the channel theoretically possible where market demand curves slope down, but stressed identification problems (funds may invest in assets because they expect higher returns, rather than cause the returns). [Reported; ECB Occasional Paper 91, 2008; read 2026-12-12.]
- Kotter and Lel examine 163 public announcements of SWF investments and find an average positive risk-adjusted return of 2.1% for target firms over the two-day announcement window. They interpret this as a positive signal; they find no significant relative improvement in target firms' profitability, growth or governance over the following three years, and describe SWFs as passive investors. This is an announcement effect for target companies, not a measure of persistent market-wide price pressure from fund purchases. [Reported; Federal Reserve IFDP 940, 2008; read 2026-12-12.]

### Candidate reduced-form parameter

For sales and purchases, use a market-impact function rather than an annual GDP percentage:

- `impact_{a}`: price change (basis points or percent) per unit of net sale/purchase relative to market depth or average daily volume, for asset class (a).
- Inputs should include net forced-sale or fund-purchase volume, asset-class ADV/market depth, volatility and execution horizon. The impact function should allow a larger effect under stressed liquidity.
- If the fund's investment allocation is globally diversified and trades slowly, it may reduce domestic market pressure; if refunds or tax payments force concentrated domestic sales, it may increase it. Neither case can be quantified from the current evidence without the portfolio and payment-flow schedule.
- Do not use the 2.1% SWF announcement effect as a general return premium or the IMF U.S. fire-sale impacts as UK calibration values.

No UK estimate was found for WDT-scale forced sales or fund purchases. The appropriate current evidence statement is “mechanism exists; size is unestimated for this policy”.

## 5. Government borrowing costs: net worth, debt supply and fund structure

**Reported panel evidence:** Peppel-Srebrny (2024) studies ten advanced economies over 1990–2019 and finds that both government assets and liabilities are relevant to 10-year sovereign yields, with net worth the central country-specific fiscal variable. A 1-percentage-point-of-national-income increase in government net worth is associated with roughly 1.9 basis points lower yields in the preferred specification; an instrumental-variable robustness estimate is around 3.7bp. The paper's preferred estimates are consistent with assets and liabilities having approximately offsetting effects, so borrowing to acquire an equal-value financial asset does not automatically improve yields. [Reported/derived from Tables 1–2; Journal of Money, Credit and Banking 56(6), 2024; read 2026-12-12.]

This is not a causal estimate of an SWF's existence, and it is not a UK-specific spread elasticity. Government assets include more than liquid sovereign funds; the panel is small and the instrumental estimates need caution. It supports the direction of a net-worth channel, not a blanket fund premium.

Three distinctions matter:
1. **Surplus-funded external assets:** can improve consolidated public net worth and plausibly reduce risk premia.
2. **Debt-funded assets or an internal government claim:** if consolidated public assets and liabilities rise together, the fund's gross assets do not themselves improve public net worth.
3. **Actual debt retirement/reduced issuance:** reduces gross debt supply and the interest bill mechanically; this is distinct from a credit-spread effect.

### Candidate reduced-form parameter

- `beta_yield`: basis-point change in sovereign yield per one-percentage-point-of-GDP (or national-income) change in consolidated public net worth; dimension is bp per percentage point.
- A separate debt-supply parameter would be needed for actual gross issuance/retirement effects.
- A rate reduction should only enter the fund's cash flow if the model explicitly links it to debt stock, refinancing schedule, maturities and the share repriced. A constant annual interest saving with no debt-stock mechanism would be a free inflow, not a closure.
- The existing project evidence in OA-20261208-04 recommends zero as the evidence-led central for an automatic “fund exists, therefore borrowing costs fall” effect. The Peppel-Srebrny sensitivity can be shown separately if net worth is modelled.

## 6. What should remain exogenous

The model does not need to endogenise the whole economy to answer its present question. The repo defines the scope as a fiscal-mechanics and transition model:

- `model-specs/effects.md` says: “Nothing here estimates an effect.” The stage-one levers measure fiscal consequences of stated effects; they do not estimate the effects themselves.
- The same spec lists only four transmission channels (GDP, market, household-only and fund line) and explicitly excludes behaviour simulated, political durability, institutional stress and a coupled retirement rule.
- `model-specs/capital-allocation-note.md` says the net effect depends on the marginal wedges after WDT and the levy, not simply the gross distortion of the six removed taxes; it treats ongoing growth as a stress, not a default.
- `model-specs/pace.md` holds the replaced taxes as fixed shares of GDP (a model rule) and the fiscal replacement flow as the relevant condition for completion.

Given that scope, keep the following exogenous in the reduced-form closure unless a separate data-backed module is briefed:

| Block | Keep exogenous | Why |
|---|---|---|
| Demographics | Population, age structure, household formation, mortality and migration baseline | These determine labour supply, pension/health demand and wealth transfers, but are not caused by the tax in a way identified by the present evidence. Migration *responses* to tax can be a separate behavioural sensitivity; baseline demography remains an external path. |
| Labour income | Wage distribution, employment, hours and career paths | Income-tax ETI studies show responses to marginal rates, but the current model has no labour-supply or wage-setting block. A wage response should not be inferred from a wealth-tax elasticity. |
| Productivity | Baseline productivity and global technological trend | No evidence identifies a permanent UK productivity-growth premium from this specific tax bundle. A temporary allocation/productivity level effect can be tested separately; the long-run growth trend remains external. |
| Rest of world | Foreign returns, global interest rates, foreign tax regimes, capital-market supply and demand | UK wealth holders and the SWF invest in global markets; these are not determined by the UK tax alone. A small-open-economy closure is more defensible than assuming UK policy controls world prices. |
| Asset-return shocks | Historical/bootstrap market paths and the scenario's return distribution | The model can test exposure to those paths; it does not estimate the world return process or the WDT's effect on global risk premia. |
| Government spending drivers | Ageing, health costs, pension uprating and service demand | These are exogenous pressures unless a separately estimated behavioural or fiscal-demand channel is added. Do not use a wealth-tax payer response as a proxy for aggregate spending elasticity. |

A full general-equilibrium model would need consistent household saving and labour supply, firm investment and financing, asset supply and demand, tax incidence, migration, government budget constraints, monetary policy and international capital flows. The available evidence does not identify those simultaneous responses for the WDT bundle. A reduced-form closure is useful only where the mechanism and units are clear, the response can be bounded by relevant evidence, and overlap with other levers is prevented. The present partial-equilibrium design is not a defect if it is labelled honestly; pretending to close every feedback with guessed coefficients would be worse.

## 7. Practical closure map

| Fixed block in the current model | Candidate reduced-form closure | Evidence status | What to leave out |
|---|---|---|---|
| After-tax wealth accumulation | Elasticity of real accumulation to net-of-tax return; dimensionless; separate mechanical and behavioural terms | Denmark model suggests around 0.7 at top over long horizon; Sweden's 0.09–0.27 taxable-wealth response mostly avoidance, not saving; no UK WDT estimate | Do not use total taxable-wealth elasticity as pure saving response |
| Declared/taxable base | Elasticity of declared wealth to net-of-tax return / tax wedge, split into avoidance, portfolio shift and migration if identified | Sweden 0.09–0.27; Switzerland +43% declared wealth for a 1pp tax-rate cut over six years; review's 7–17% base response at a 1% well-designed tax | Do not confuse reporting response with actual capital destruction |
| Asset allocation | Share moved into exempt/low-tax assets, or portfolio-weight response by class | Catalonia shows taxable wealth can move while total wealth does not; tax design determines the scope | Do not count as a fall in total wealth or as saving response |
| Forced-sale / fund-demand price impact | bps or percent price impact per sale/purchase divided by ADV/market depth, asset class and horizon | Fire-sale mechanism supported; IMF U.S. stress estimates differ greatly by asset class and market state; no WDT-specific UK coefficient | Do not apply a single haircut to all assets or turn SWF announcement returns into an expected return premium |
| Sovereign borrowing cost | bp per percentage-point of consolidated public net worth, plus a separate debt-supply/refinancing channel | Advanced-economy panel: about 1.9bp preferred, about 3.7bp IV robustness; not SWF-specific or UK causal | Do not add a fixed annual fund dividend or assume debt-financed assets lower yields |

## What I could not check

- I did not obtain the full Danish QJE replication files or re-estimate the long-run accumulation elasticity; the 30-year result is the authors' calibrated model simulation.
- I did not reproduce the exact conversion of all Swedish, Swiss and Catalonian estimates to a common elasticity definition. Their tax bases, rate changes and time horizons differ.
- I did not download all underlying microdata for the UK top-rate response studies; the 0.31/0.83 and 0.58/0.95 values are copied from the IFS publication's reported specifications.
- I did not find a UK estimate of asset-price impact from WDT-style forced sales, a fund's systematic purchases, or a market-wide demand curve for the proposed SWF.
- I did not find a UK causal estimate linking a sovereign wealth fund's size to the government's borrowing spread.
- I did not build a numerical closure or change any model parameter. This is a research note, not a model implementation.

## Suggested next step

Keep the current fiscal-mechanics baseline exogenous for the headline. If the author wants a stage-two closure, brief it in this order: (1) separate real accumulation from declared-base avoidance and migration; (2) use asset-class market depth only if the household sale and fund investment flows can be quantified; (3) add a sovereign-yield channel only if the fund's external net assets and government debt/refinancing schedule are modelled. Use the existing 0 effect values as the neutral point, with the study-specific ranges above shown as sensitivities rather than pooled into a single WDT forecast.

## Proposed references (not added to bibliography)

- Advani, A. and Tarrant, H. (2021), “Behavioural responses to a wealth tax”, Fiscal Studies 42(3–4), 509–537. https://doi.org/10.1111/1475-5890.12283
- Seim, D. (2017), “Behavioral Responses to Wealth Taxes: Evidence from Sweden”, AEJ: Economic Policy 9(4), 395–421. https://doi.org/10.1257/pol.20150290
- Brülhart, M., Gruber, J., Krapf, M. and Schmidheiny, K. (2022), “Behavioral Responses to Wealth Taxes: Evidence from Switzerland”, AEJ: Economic Policy 14(4), 111–150. https://doi.org/10.1257/pol.20200258
- Jakobsen, K., Jakobsen, K., Kleven, H. and Zucman, G. (2020), “Wealth Taxation and Wealth Accumulation: Theory and Evidence From Denmark”, Quarterly Journal of Economics 135(1), 329–388. https://doi.org/10.1093/qje/qjz032
- Saez, E., Slemrod, J. and Giertz, S.H. (2012), “The Elasticity of Taxable Income with Respect to Marginal Tax Rates: A Critical Review”, Journal of Economic Literature 50(1), 3–50. https://doi.org/10.1257/jel.50.1.3
- Brewer, M., Saez, E. and Shephard, A. (2010), “Means-testing and tax rates on earnings”, in Dimensions of Tax Design, Oxford University Press.
- Browne, J. and Phillips, D. (2017), “Estimating the size and nature of responses to changes in income tax rates on top incomes in the UK: a panel analysis”, IFS Working Paper W17/13.
- Coval, J. and Stafford, E. (2007), “Asset fire sales (and purchases) in equity markets”, Journal of Financial Economics 86(2), 479–512. https://doi.org/10.1016/j.jfineco.2006.09.007
- Ellul, A., Jotikasthira, C. and Lundblad, C.T. (2011), “Regulatory pressure and fire sales in the corporate bond market”, Journal of Financial Economics 101(3), 596–620. https://doi.org/10.1016/j.jfineco.2011.03.020
- IMF (2020), United States: Financial Sector Assessment Program—Technical Note—Risk Analysis and Stress Testing the Financial Sector, IMF Country Report 20/247.
- Kotter, J. and Lel, U. (2008), “Friends or Foes? The Stock Price Impact of Sovereign Wealth Fund Investments and the Price of Keeping Secrets”, Federal Reserve IFDP 940.
- Peppel-Srebrny, J. (2024), “Hello from the Other Side: Both Government Liabilities and Assets Matter for Sovereign Risk”, Journal of Money, Credit and Banking 56(6), 1595–1604. https://doi.org/10.1111/jmcb.13102
