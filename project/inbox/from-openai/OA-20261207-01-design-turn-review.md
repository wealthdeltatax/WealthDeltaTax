---
id: OA-20261207-01
type: discussion
question: What do the 7 December design rulings and new investigation briefs imply for the direction and credibility of WDT?
in-reply-to: none
supersedes: none
repo-commit: 9b328b7
sources: `project/decisions.md` (2026-12-07 entries); `project/briefs/open/294c-*`, `299c-*`, `301c-*`, `304c-*`, `308c-*`, `309c-*`, `310c-*`, `311c-*`; `model-specs/coarse-effects-plan.md`; `model-specs/phased-threshold-plan.md`; `project/STATUS.md`
verified: read-only
confidence: high
status: new
---

## Answer

The project has made a sound strategic turn: it is becoming a map of the conditions under which WDT can operate, rather than a forecast that it will replace today's tax system on a chosen timetable. The strongest decision is to treat unpaid refunds as a hard design constraint in every modelled path, including crashes, while treating replacement pace as an outcome rather than a pass/fail target. That makes the model more honest and gives the council a real decision space.

The main weakness now is the gap between a formal refund promise and the resources/institutions that make it credible. A seed reserve that covers modelled refunds does not, by itself, establish durable guarantee capacity; government-funded operating costs and the possibility of government interference need to be visible as dependencies, not hidden behind the word "guarantee".

## Evidence

- `project/decisions.md`, heading **2026-12-07: failure marks are tiers; the promise is a constraint; the model maps a space**: the author rejects a single completion boundary; the four tiers distinguish unpaid refunds, unpaid running costs, political pause/reversal and replacement time. Severity is to be reported, not just path counts. This is a material improvement over a binary success rate.
- `project/decisions.md`, heading **2026-12-07: the fund and government depend on each other; running cost (304c)** and `project/briefs/open/304c-government-funds-the-fund-running-cost.md`: government is expected to fund operating costs; the fund may claim shortfalls from government receipts. This is a useful institutional dependency to expose. It also means the model should distinguish a refund guarantee from a claim on a government that may itself be unwilling or unable to pay.
- `project/decisions.md`, heading **2026-12-07: 301c retired (PR 86)**: the tranche levy has a year-2 slow-fill failure in 22–23% of situation (a), independent of levy size or phase; the constant levy has 0.0% in that comparison. The ramp delays receipts. The recommended N 3, 2 and 1 points are sensible comparisons, but the result makes the levy design a first-order guarantee/funding question, not a minor calibration choice.
- `project/decisions.md`, heading **2026-12-07: 294c relaxed burden cap retired (PR 87)**: allowing tau_m above 1 is conceptually consequential. The repo correctly distinguishes taxation of gains from redistribution of wealth. It should remain an explicitly named regime, not be presented as merely a higher tax rate. The finding that the higher take buys political room but not faster replacement at fixed pace is particularly important.
- `project/decisions.md`, heading **2026-12-07: 299c retired (PR 89)**: the high start threshold changes payer numbers, receipts and fund accumulation but does not improve early refund cover; a 0.5% of year-1 GDP seed gives full refund cover in the tested grid. This supports the staged-launch rationale, but it does not resolve the separate operating-cost failures or establish robustness beyond the modelled paths and grid.
- `project/briefs/open/308c-the-current-system-under-the-same-shocks.md`: comparing the current system and WDT under common shocks is exactly the right control. Its value depends heavily on making the current-system elasticities and ageing/automation drifts transparent and labelling unsupported values as judgement or unsourced.
- `model-specs/coarse-effects-plan.md` and `project/briefs/open/311c-economic-effect-scenarios-stage-one.md`: the rule that effects are assumed levers, not estimated effects, is correct. Zero-effect equivalence and break-even reporting prevent the model from quietly claiming that an efficiency or GDP dividend exists.
- `project/briefs/open/310c-severity-on-the-marks-and-the-promise-as-a-constraint.md`: measuring the smallest seed that prevents unpaid refunds across all paths is the right test of the stated constraint. It should be read as a conditional model result, not a proof of an unconditional real-world guarantee.

## What I could not check

This is a read-only review of the current repository text and reported results. I did not rerun studies or inspect every underlying output table. The status board still says it was last updated 2026-12-06 and therefore lags the 7 December decisions. The `inbox/openai` branch is substantially divergent from main (601 commits ahead, 55 behind at review); this note is written to that branch only and no merge or rebase was attempted.

## Suggested next step

Keep the current order: settle the corporate-levy baseline and government-cost dependency, then run the refund-promise severity/seed study, then compare WDT with today's tax system under identical shocks. Do not write the headline until those are reconciled. For the effects work, keep each assumed channel separate at first, state its transmission into receipts, and guard against double-counting between output, productivity, efficiency, base growth and investment. Political support should follow the household end-state and transition-burden evidence; treat any logistic support curve as a sensitivity surface, not a calibrated probability.
