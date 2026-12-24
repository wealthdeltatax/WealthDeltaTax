---
id: OA-20261206-12
type: discussion
question: How closely does the current WDT model represent the ideas and institutional system described in papers/legacy?
in-reply-to: none
supersedes: none
repo-commit: 5e2badf
sources: papers/legacy/1_Wealth_Delta_Tax_Whitepaper.md (Abstract, §§1.1, 3–9); papers/legacy/2_Moral_and_Philosophical_Foundations.md (§§3–10); papers/legacy/5_Valuing_Wealth.md (§§1–15); papers/legacy/6_Corporate_Architecture.md (§§1–10); papers/legacy/7_Constitutional_Governance.md (Abstract, §§1–8); papers/legacy/8_Rates_and_Revenue.md (Abstract, §§1–10); papers/legacy/10_Behavioural_Robustness_and_Administrative_Experience.md (§§1–12); papers/legacy/11_Position_Closure.md (§§1–10); papers/legacy/12_Political_Architecture.md (§§1–10); papers/legacy/13_Phase_One.md (Abstract, §§1–7); papers/legacy/14_Environmental_Effects_and_Transmission_Channels.md (Abstract, §§1–10); papers/legacy/15_First_Mover.md (Abstract, §§1–4); papers/legacy/16_Modular_Adoption.md (Abstract, §§1–4); papers/legacy/17_Scope_Boundary.md (§§1–7); papers/legacy/18_Addendums.md (Abstract, §§1–14); papers/legacy/19_Taxpayer_Welfare.md (Abstract, §§1–7); papers/legacy/20_Institutional_Selection.md (Abstract, §§1–10); papers/legacy/21_Labour_Dividend_Welfare.md (§§1–10); papers/legacy/22_Falsification_Hypotheses.md (§§1–13); model-specs/architecture.md (§§0–3); model-specs/metrics.md (Headline metrics, Revenue lines, Added metrics); model-specs/household-flow-plan.md; model-specs/corporate-levy.md; model-specs/swf-redesign.md; model-specs/phased-threshold-plan.md; model/model_v3/core/base.py; model/model_v3/core/kernel.py; model/model_v3/core/revenue.py; model/model_v3/core/household.py; model/model_v3/runner/arm.py; results/268c-council-scenario/report.md; project/decisions.md (2026-11-30 to 2026-12-06); project/STATUS.md. All repository sources read on 2026-12-06.
verified: read-only
confidence: high
status: new
---

## Answer

The current model captures the fiscal-mechanical core of the WDT, but it does not model the full WDT system described by the papers. Its real question is now: under specified household flows, returns, tax schedules and council rules, can the tax-and-fund mechanism honour refunds and replace selected taxes over time, and how are the financial gains and burdens distributed? The papers' larger question is: can a reciprocal, constitutionally protected fiscal institution change the relationship between private wealth, the state and the wider economy, while remaining legitimate and productive over generations?

Those questions overlap, but they are not the same. The model is a useful engine for one central layer of the proposal. It is not yet a simulation of the cooperative political economy, the full administrative architecture, or the macroeconomic transformation claimed in the paper series.

This is not automatically a defect. Several papers explicitly classify behaviour, general-equilibrium effects, political durability and implementation as hypotheses or Phase One questions. The problem arises only if results from the current fiscal model are presented as evidence for those wider claims.

## Evidence

### 1. What the papers mean by WDT

The White Paper Abstract defines four interdependent elements: progressive accrual taxation of wealth deltas, symmetric loss refunds, pre-funding through an SWF, and taxpayer-population participation in fund governance. WP §1.1 says these are structural requirements of a cooperative relationship, not optional additions.

MF §§3–7 supplies the moral logic: wealth is constituted by collective institutions; large wealth is durable economic and political power, not merely deferred consumption; the terminal objective is democratic flourishing; reciprocity is expressed through refunds, pre-funding and participation.

GOV's Abstract and §§3–6 make governance part of the mechanism itself. Taxpayers have formal standing because they hold operational information; the Dividend Recipient chamber supplies an independent counterweight; the executive bodies have constrained and differentiated functions; the architecture is designed to be harder to capture and more visible when capture is attempted, not capture-proof.

POL §§3–7 and INST's Abstract add the political theory: the refund guarantee, SWF and labour dividend create overlapping constituencies with reasons to preserve the institution. The papers' claim is not simply that a fund can pay refunds, but that reciprocal commitments and a visible benefit base make the institution politically durable.

ENV and LDW extend the intended effects beyond public finance: removal of lock-in and other tax distortions, changes in capital allocation, labour-tax displacement, household purchasing power, consumption feedback, financial stability, inflation response and the distribution of human time. FAL §10 then insists that these wider claims be exposed to hostile modelling rather than treated as self-evident.

### 2. What the current model genuinely captures

- **The individual delta-tax and refund machinery.** The current kernel implements routes A, B, C and D, yearly assessment, tax/refund allocation, settlement, death and heirs. Its refund rule is symmetric in the rate applied to a gain or loss, subject to the lifetime contribution/refund envelope. This is a real implementation of a central WDT mechanism, not merely a revenue formula.
- **Household balance-sheet flows.** The household arm is a substantial improvement over the old stock drawdown shortcut. The household account identity includes labour and pension income, income tax, consumption tax, consumption, asset-class capital gains, other flows and WDT. The runner wires that household step into the kernel. Pension is treated as illiquid in life, with tax liens carried and settled later. This is much closer to the papers' idea that WDT taxes a change in actual net worth rather than a mechanically depleted stock.
- **Heterogeneous wealth groups and distributional reporting.** The model represents fourteen adult groups: wealth deciles with the top decile split and three Rich List tiers. It can report burden and saving by wealth/income group. It is still a representative-cell model, not a population of individually simulated households.
- **The fund as a cash-flow institution.** The revenue module simulates reserves, investment returns, refunds, retention and tax replacement. The current S/L redesign gives the short reserve a refund-only role and the long reserve a backstop role plus responsibility for already-committed tax cuts. This is a more explicit fiscal operating model than a simple fund accumulation curve.
- **Tax retirement and council-rule experiments.** The council studies apply specified rules to paths and compare outcomes. The current success framework is broader than a single revenue or 75% pass line: replacement timeline, fund health, transition burden, beneficiary bloc and robustness across scenarios. This moves toward the papers' insistence that institutional success is multidimensional.
- **A first approximation to the beneficiary constituency.** The 296c design adds household financial net position and asks when a majority is better off, including breakdowns by income decile and wealth band. This is relevant to POL/INST's coalition thesis, even though it is not itself a model of coalition formation.

### 3. Where the model is materially narrower than the papers

**A. Reciprocity is represented financially, not institutionally.**

The kernel can calculate refunds and the fund can hold reserves against them. The model does not simulate whether a future government honours the guarantee, whether the Custodian resists political pressure, whether constitutional clauses survive, or whether taxpayers believe the promise. It tests whether the simulated balance sheet can pay, not whether the constitutional institution can make the promise credible.

That distinction matters because WP, MF and GOV treat credible commitment as constitutive of the WDT, not as a separate governance quality that can be assumed after the arithmetic works.

**B. The Governing Council is a policy rule in the model, not the governance architecture in GOV.**

The council studies are useful counterfactuals: they apply specified rules to paths and compare outcomes. They do not simulate the TP, FS and DR chambers, their vote shares, proposal rights, lottery selection, anti-collusion guarantee, deliberation, appointments, executive bodies, capture attempts, institutional decay or constituency dissolution. Nor do they model strategic interaction between taxpayers, government and recipients.

So the model can ask, "What happens if a council follows this rule?" It cannot yet ask, "Will the council exist in this form, choose this rule, resist capture, and retain legitimacy?" GOV §2 explicitly makes those institutional properties part of the design.

**C. Behavioural robustness is mostly assumed or left outside the core simulation.**

BEHAV's central claim is that the reciprocal administrative experience changes the distribution of taxpayer behaviour: compliance, optimisation, restructuring, deferral, asset migration, personal exit and resistance. VAL adds strategic declaration choices and consequences. PHASE1 says these effects require implementation evidence.

The current model does not endogenously generate that behavioural distribution. It does not yet simulate taxpayers choosing whether to comply, migrate, conceal ownership, restructure assets, select valuation routes or assessment windows in response to the reciprocal offer. Inputs or named scenarios can represent some exposure, but that is not equivalent to the behavioural mechanism described in the papers.

**D. The corporate instrument is a placeholder for a much more elaborate architecture.**

CORP describes three ownership tranches, attribution, native-holder credits, foreign and unattributed-holder treatment, provisional company payments, downstream reconciliation and special cases. The current corporate-levy option is deliberately simpler: one rate, one aggregate inside-ownership share, a single capital-return proxy, and no separate second/third tranche or tau_h mechanism. It also labels the return as total capital return rather than listed-equity price return. The credited version exists as an option, but the default remains constant pending the author's ruling.

This is a material gap, not just a changed calibration. The current levy experiment is testing whether a simplified collection-and-credit approximation changes the fiscal picture. It is not yet testing CORP as written.

**E. The model does not generate the wider economic effects that give WDT its transformative rationale.**

ENV is explicit that it does not quantify the magnitudes of capital velocity, consumption feedback, labour-market displacement, financial-stability dampening, inflation response, housing effects or automation. Those are assigned to Phase One or a successor macro model. The current fiscal model takes return paths and GDP growth as inputs; it does not derive them from endogenous changes in investment, labour supply, consumption, prices, housing or productivity.

The household arm now has income, saving and consumption accounting. That is not the same as modelling how WDT changes those behaviours or how the resulting demand and investment changes feed back into GDP and the tax base. The model can show the fiscal consequences of assumed growth paths; it cannot yet establish that WDT causes the growth paths.

**F. The beneficiary-bloc output is a financial incidence measure, not the political outcome described in POL and INST.**

The current approach estimates whether a household's measured tax savings exceed its WDT burden under the incidence assumptions available. It does not measure perceived fairness, confidence in the refund promise, identity, organisation, voting behaviour, lobbying capacity, or willingness to defend the institution. Nor does it yet have complete incidence for all taxes and all households. The metrics register records limitations in how retired-tax incidence is allocated across income deciles and the lack of a joint income/wealth table.

It is a valuable necessary-condition indicator: a system that persistently makes a majority financially worse off has a serious political problem. But a majority with a positive modelled net position is not proof of a durable political coalition.

**G. The main model remains a conditional projection, not a forecast of the institution's future.**

The core architecture uses representative groups, imposed return and GDP paths, a fixed population and long extrapolation horizons. It does not generate demographic change, structural breaks, endogenous growth, changing political regimes or evolving institutional quality. Extending the horizon beyond 100 years measures what follows under the assumptions; it does not turn those assumptions into a credible forecast.

### 4. A real design divergence: the SWF papers versus the current redesign

The current SWF redesign is explicitly a new specification. Its current design is: S is for refunds only; L backs S when needed and absorbs the cost of tax cuts already made; L also governs the pace of replacement. The spec itself records that this differs from the older GOV/RATES paper treatment of reserve purpose and sizing.

This is not merely a model omission. The operational design has evolved beyond what some legacy papers say. The papers and model specification need to be reconciled so a reader can tell whether the current S/L waterfall is a deliberate revision of the institutional design or only a modelling convenience. The same applies to the phased threshold: the new plan starts with a high proof-of-concept threshold and lowers it over time, whereas the older core model and papers generally describe a fixed threshold. The current plan deliberately postpones implementation until the rest of the system is mapped.

### 5. The most important conceptual distinction

There are three different kinds of claim in the paper series, and the model currently supports them to very different degrees:

1. **Mechanism claims:** the delta assessment, symmetric refund calculation, settlement routes, lifetime envelope and reserve accounting. These are substantially represented in the kernel and fund model, though some routes and operational details remain simplified.
2. **Fiscal-transition claims:** whether receipts and reserves can support refund commitments and staged retirement of taxes, and who appears financially better or worse off. This is the model's main job. The current council, reserve, tax-retirement and beneficiary-bloc studies are directly relevant here.
3. **Institutional and economy-wide claims:** whether reciprocity changes behaviour, governance resists capture, a political coalition forms, transaction frictions fall, capital is reallocated, labour relief raises welfare, and the macroeconomy becomes more productive and resilient. These are not established by the current fiscal model. Some have separate partial welfare studies; most remain hypotheses or Phase One work.

The mistake would be to use category 2 results as if they prove category 3. Equally, it would be a mistake to dismiss the model because it does not yet simulate every claim in the papers. The papers themselves identify many of those claims as outside pre-implementation modelling.

## What I could not check

This is a read-only comparison against main at 5e2badf. I read the core model modules, specifications, papers and selected committed reports. I did not run the model, inspect every appendix line-by-line, or audit every active study and branch. The current 293c–296c work was considered from the main-branch plans and project decisions, not from unverified branch implementations.

## Suggested next step

Treat the model explicitly as the WDT fiscal-mechanics and transition model, and maintain a separate claim-to-model coverage map for the papers: each substantive claim marked as implemented, represented by an explicit proxy, tested in a separate study, awaiting Phase One evidence, or not yet modelled. The highest-priority reconciliation is the S/L fund redesign and corporate instrument, because those are already being modelled in simplified or revised form while the legacy papers describe a more specific architecture.
