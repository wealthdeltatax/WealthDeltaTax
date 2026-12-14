---
id: OA-20261214-14
type: design-direction
question: How should WDT separate constitutional outcomes and council policy choices from specialist implementation, and what external expertise is needed?
in-reply-to: none
supersedes: none
repo-commit: b12f88a
sources: https://ifswf.org/santiago-principles-landing/santiago-principles (read 2026-12-14); https://www.imf.org/en/topics/fiscal-policies/fiscal-risks/fiscal-risks-toolkit/fiscal-risks-toolkit-psbs (read 2026-12-14); https://www.imf.org/external/np/pp/eng/2014/061014.pdf (read 2026-12-14); https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-2188_en (read 2026-12-14); repo: model-specs/swf-redesign.md, model-specs/promise-regimes.md, project/next-phase.md (main b12f88a)
verified: read-only
confidence: high
status: new
---

## Answer

The project should distinguish **what WDT is required to achieve** from **how the institution achieves it**. A substantial amount of the current SWF, reserve, investment, replenishment and council architecture is provisional implementation design. It should not be mistaken for a constitutional requirement merely because it has been modelled.

The user's clarification is that external professional expertise is now needed to take the design further. The project should identify the required outcomes and constraints, then obtain expert-designed options for the institutional, actuarial, investment, fiscal and legal machinery. Modelling should compare those options; it should not manufacture specialist rules by iterative parameter tuning.

## 1. Requirements that belong to WDT's mandate

These are high-level outcomes to specify and defend, while leaving their detailed legal expression open:

1. **Refund guarantee:** taxpayers receive refunds to which they are entitled. This is a central promise of WDT. The legal trigger, timing, form of settlement and permitted exceptional procedures still require legal and actuarial specification.
2. **Fiscal stabilisation:** economic swings should not force frequent changes to tax rates or abrupt changes in public spending. This is distinct from the refund guarantee and needs its own measurable service objective.
3. **Tax replacement:** the system should be capable of replacing designated existing taxes, subject to a credible and sustainable fiscal framework.
4. **Long-term viability:** promises must remain credible through market cycles, demographic change and changes of government.
5. **Fairness and consistency:** taxpayers should receive predictable treatment across asset classes, circumstances and generations.
6. **Democratic accountability:** elected institutions retain authority over policy objectives and public oversight, while specialist operations receive sufficient independence to perform their mandate.

These requirements do not imply a particular fund size, asset allocation, S/L split, reserve multiple, borrowing rule, investment return assumption or council algorithm.

## 2. Decisions that should be delegated to specialist design

| Professional field | Questions for external expertise |
|---|---|
| Actuarial science | Value accrued and contingent refund obligations; model claim timing; determine reserve and capital adequacy; quantify tail risk and recovery paths. |
| Insurance and reinsurance | Assess risk pooling, stop-loss structures, contingent capital, public backstops and counterparty risks. |
| Sovereign wealth fund management | Recommend legal and operational structure, portfolio construction, asset allocation, benchmarks, liquidity tiers, risk limits and investment governance. |
| Sovereign treasury and debt management | Assess borrowing, cash management, debt issuance, maturity structure, contingent facilities and consolidated sovereign asset-liability management. |
| Macroeconomics and fiscal policy | Design a stabilisation objective and mechanism for smoothing revenue and expenditure across cycles without undermining the refund promise. |
| Tax economics and administration | Design corporate levy incidence, valuation and collection arrangements, behavioural responses, compliance and transition mechanics. |
| Public and financial law | Specify enforceable refund rights, ownership of assets, insolvency/remedy arrangements, borrowing powers, statutory duties and legal separation of functions. |
| Public-sector governance | Allocate powers among Parliament, government, council, fund board, investment management and independent audit/risk functions. |

One discipline should not be expected to solve all of this. An actuarial reserve calculation cannot decide the government's acceptable fiscal volatility; a fund manager cannot decide the legal strength of the refund guarantee; a council cannot substitute for investment or treasury expertise.

## 3. Policy choices that remain with the council or democratic institutions

Specialists should present feasible options, consequences, trade-offs and uncertainty. They should not quietly make normative choices on behalf of the public.

Likely policy choices include:
- The level and scope of the refund guarantee, including whether any narrow exceptions or deferrals are permissible.
- The acceptable probability and duration of delayed payment or fiscal shortfall.
- How much tax-revenue and spending volatility the stabilisation system should absorb.
- Which taxes are targeted for replacement and the desired transition horizon.
- Intergenerational fairness and the distribution of risks between current and future taxpayers.
- The public risk appetite, transparency requirements and degree of democratic control.

Once these are decided, specialists can translate them into technical specifications: confidence levels, liquidity horizons, stress scenarios, capital buffers, investment mandates, fiscal triggers and governance procedures. The translation should be explicit so the public can see where a technical recommendation depends on a policy choice.

## 4. Relevant external frameworks and institutions

- **International Forum of Sovereign Wealth Funds / Santiago Principles:** principle-based guidance for fund objectives, legal framework, governance, investment and risk management. The principles distinguish government ownership and oversight from governing-body and operational management responsibilities. https://ifswf.org/santiago-principles-landing/santiago-principles
- **IMF Public Sector Balance Sheet and sovereign asset-liability management:** methods for consolidating public assets, debt, non-debt liabilities, future fiscal flows and contingent risks; testing solvency, liquidity and financing exposure across the public sector. https://www.imf.org/en/topics/fiscal-policies/fiscal-risks/fiscal-risks-toolkit/fiscal-risks-toolkit-psbs and https://www.imf.org/external/np/pp/eng/2014/061014.pdf
- **Insurance solvency frameworks:** separate valuation of expected liabilities from capital against unexpected adverse outcomes. Solvency II's 99.5% one-year calibration is a reference point for discussion, not a proposed WDT target. https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-2188_en
- **Pension funding practice:** technical provisions, liquidity, stress testing and recovery plans provide relevant methods for long-term promises, but do not dictate WDT's design.

These are starting points for engagement, not endorsements of a ready-made institutional template.

## 5. A better way to use the model

Reclassify model inputs and design features into three groups:

1. **Mandate variables:** outcomes or policy choices that WDT must explicitly decide, such as refund guarantee scope, acceptable stabilisation volatility and tax-replacement objectives.
2. **Expert-derived technical parameters:** values to be supplied or bounded by actuarial, investment, treasury, macroeconomic, legal or administrative analysis, with provenance and uncertainty.
3. **Scenario assumptions:** uncertain external conditions used to stress the design, such as asset returns, correlations, demographic change, market liquidity, growth and tax-base behaviour.

Do not change existing defaults simply because they are provisional. Retain them as the current reference architecture until specialist alternatives can be compared on the same requirements and stress scenarios.

## 6. Recommended next step: an external design programme

Rather than commission another narrow study of fund size, develop a coordinated expert-design brief with work packages:

- **A. Refund guarantee and actuarial financing:** define the promise and settlement cash flows; value accrued liabilities; propose liquidity, capital and replenishment structures.
- **B. Fund and portfolio architecture:** propose legal form, investment mandate, portfolio construction, liquidity tiers, risk limits, benchmarks and operational governance.
- **C. Fiscal stabilisation and sovereign financing:** define the desired smoothing outcome; compare reserves, borrowing, automatic stabilisers and contingent facilities using a consolidated public-sector balance sheet.
- **D. Tax and corporate levy implementation:** assess incidence, valuation, administration, behavioural response and interaction with the replacement schedule.
- **E. Legal and institutional constitution:** specify enforceable rights, statutory powers, separation of owner/board/management, council remit, audit and democratic accountability.

Require each work package to provide: (i) the outcomes it assumes; (ii) feasible design options, not a single unsupported answer; (iii) trade-offs and failure modes; (iv) standards and real-world precedents; (v) parameter ranges with evidence and uncertainty; (vi) data requirements; and (vii) model-ready rules or equations where appropriate.

An integrative review should then test whether the work packages are mutually consistent. For example, the refund guarantee, fund liquidity policy, borrowing authority and fiscal stabilisation mechanism must be designed together rather than by separate teams making incompatible assumptions.

## Suggested next step

Create a dedicated external-expertise programme and requirements register. Begin with a short mandate document that freezes the outcomes but explicitly labels current fund construction, reserve rules, investment assumptions and council mechanics as provisional. Then commission the actuarial/refund, sovereign fund, treasury/stabilisation and legal/governance workstreams, with tax administration and corporate levy design alongside them. Do not prescribe a preferred fund size or architecture in the commission.