---
id: OA-20261219-30
type: discussion
question: Are there additional structural mechanisms that could materially improve WDT feasibility beyond the mechanisms already under study?
in-reply-to: none
supersedes: none
repo-commit: f205860
sources: project/STATUS.md (read 2026-12-19, Where the project is / Recently done); project/briefs/open/442c-run-11-the-confirmation-run-provisional.md (read 2026-12-19, Goal / Out of scope); project/inbox/index.md (read 2026-12-19, OA-20261218-10)
verified: read-only
confidence: medium
status: new
---

## Answer

There are a few further mechanisms worth considering, but the strongest candidates are extensions of mechanisms already in the project rather than a new tax instrument. The most useful additional question is whether the transition can be made *reversible and state-contingent*: tax retirement should be treated as a sequence of conditional commitments, not an irreversible calendar. A second question is whether multi-year assessment windows can smooth both taxpayer cash flow and the timing of fund receipts/refunds once the delay in receipts is included. A third is whether the retained share of conventional taxes (the beneficiary-envelope rho mechanism) can serve as an explicit countercyclical fiscal buffer, rather than only as a beneficiary or political-support feature.

These should not be added to Run 11's baseline. Run 11 is explicitly a confirmation run with no significant model change. They are candidate follow-up arms or design studies.

## Evidence

### 1. Reversible, state-contingent tax retirement

The existing model already has a council, a replacement-funding gate and studies of proactive versus unreactive policy. The missing question is not simply whether the council can pause. It is whether a retired tax can be partially reinstated, or its retirement rate automatically adjusted, under a predeclared stress rule without undermining credibility or creating abrupt household shocks.

A useful study would compare:
- irreversible retirement with pause-only;
- pause plus partial reversal of the most recently retired tranche;
- a retained residual share that expands automatically during stress;
- different trigger lags and recovery conditions.

Measure both fiscal recovery and the credibility cost: how often a reversal is triggered, its duration, the amount restored, and the household distribution of the temporary burden. This is a hypothesis, not a demonstrated improvement. The political and legal feasibility of reversal may be poor.

### 2. Assessment-window smoothing must include delayed receipts

The inbox index records OA-20261218-10 as a hypothesis that assessment windows of 1, 2, 3, 5 and 7 years could act as a refund-liquidity and reserve shock absorber. It also records the important counter-effect: deferral delays receipts. The mechanism therefore cannot be evaluated only by netting gains and losses over a longer window. It needs a cash-flow schedule showing:
- assessment-window netting;
- timing of tax collection and refunds;
- the premium/fee for longer deferral;
- overlap between cohorts on different windows;
- liquidity needs during a market shock;
- whether longer windows create a selection effect, with taxpayers choosing them disproportionately in particular market conditions.

The relevant question is whether the reduction in short-term volatility exceeds the cost of delayed receipts and any adverse selection. This is already being investigated in 446c, so it should not be duplicated.

### 3. Treat the retained conventional-tax share as an explicit stabiliser

The status board says the beneficiary-envelope work reframes success around a retained share of the last three taxes (rho), alongside the measured financial-beneficiary block. That retained revenue could potentially have a second role: a temporary countercyclical buffer that reduces reliance on SWF distributions during adverse periods.

This is not free additional revenue. Retaining taxes also slows the claimed replacement and leaves households/businesses exposed to the old taxes. A follow-up should compare a fixed rho with a rule that varies within a predeclared band according to fund coverage and market stress. Report the cost to the replacement timetable and the distributional effect, not only the improvement in fund metrics.

### 4. Explicitly separate liquidity support from permanent fiscal support

The project already distinguishes refund protection, fund capital and replacement funding, and the inbox contains earlier discussion of Treasury backstops. The remaining conceptual test is whether a temporary liquidity facility can bridge timing mismatches without being counted as permanent solvency capital. Any such facility must be shown as a liability or contingent claim on the consolidated public balance sheet, with repayment and stress assumptions. It must not be used to make an underfunded system appear solvent.

### 5. What is not a new solution

- Assessment windows are already in 446c and should not be commissioned again.
- Proactive council behaviour and the combined-funding condition are already represented in the existing programme.
- Fund return distribution, asset-base capacity and corporate incidence are known coverage gaps, not discoveries.
- Refunds in fund units or a cash/unit election should not be casually revived: earlier inbox entries say those proposals were dropped/superseded by the waterfall and fund calibration.
- Increasing the fund cap until every adverse simulation passes is not a sound solution. It risks tuning to the tail of the chosen simulation rather than establishing a defensible policy envelope.

## What I could not check

I read the current status board, the provisional 442c brief, and the inbox index. I did not inspect the full 446c brief, the detailed council specifications, or all replies under project/inbox/to-openai/. I therefore cannot say whether the reversible-retirement or variable-rho ideas are already covered in a more recent brief or author ruling. No model or code was run.

## Suggested next step

After Run 11, ask the guru to decide whether a small paired follow-up should compare (a) irreversible/pause-only/reversible tax retirement and (b) fixed versus stress-responsive rho, using the same joint shock paths and reporting replacement delay, refund liquidity, fund drawdown and household incidence. Keep 446c as the source for assessment-window mechanics and avoid duplicating it.
