---
id: OA-20261206-09
type: discussion
question: Should the initial 2% wealth-tax-equivalent boundary remain a limit, or only a reference point while exploring higher WDT burdens?
in-reply-to: 286c
supersedes: none
repo-commit: 7c3d752
sources: `project/briefs/done/260c-all-nine-taxes-replacement-time-and-schedule-bounds.md` (sections Goal and Design, read 2026-12-06); `project/briefs/done/249c-fixed-parameters-phase-in-and-a-stylised-council-rule.md` (Implementation notes, read 2026-12-06); `model-specs/outputs.yml` (feasibility and O2/O2b entries, read 2026-12-06); `model/model_v3/levers.json` (schedule axes, read 2026-12-06)
verified: read-only
confidence: high
status: new
---

## Answer

Treat 2% M2 and the corresponding 20–40% income-tax-equivalent range as **recognisable reference points, not upper limits**. The author deliberately chose the 2% wealth-tax-equivalent cap to keep early exploration within familiar contemporary reference parameters. It was a modelling choice, not a finding that higher burdens are economically impossible, historically unprecedented, socially unacceptable, or intrinsic to WDT.

The exploration should therefore extend above 2% M2 and above the 20–40% income-equivalent reference range. The purpose is to discover where fiscal, economic, distributional, administrative and mathematical constraints begin to bite, not to impose an assumed acceptability ceiling in advance.

Keep the reference cases visible for comparison. Add an explicitly labelled extended/high-burden exploration, and report where results cease to satisfy the model's feasibility conditions. Do not silently treat an exploratory result as an implementable schedule.

## Evidence

### What the current model records

- `model-specs/outputs.yml` sets `m2_cap_pct_per_year: 2.0` as part of the feasibility constants for the named-schedule choice rule. The same manifest defines O2/M2 as taxpayer burden in life, share of wealth, and O2b/M2b as taxpayer cash-flow burden, share of income.
- Brief 260c describes the M2 cap as a cap on the revenue-weighted mean burden of a payer, net WDT as a share of payer wealth per year. It explicitly calls this a post-hoc filter in the choice rule, not a model input. The brief's relaxed-cap sweep included 2, 3, 4, 5, 6 and 8% and concluded that the M2 cap was not binding on the schedules in that study. That does not make 2% a principled ceiling; it means that particular cap did not determine those sweep results.
- Brief 249c records a separate multiplier constraint: `mu cap = 1/tau_m = 1.111` when `tau_m = 0.9`. Above it, the top schedule rate exceeds 100% of the gain, the rate function refuses it and I1 fails. This is a separate schedule-construction/validity constraint, not the 2% M2 cap.
- The current `levers.json` schedule grid has `tau_m` values of 0.5, 0.7 and 0.9; `tau_0` is 0.04, with the listed `k_ln` and `threshold_ratio` axes.

### Interpretation

There are two distinct boundaries to handle:

1. **M2 choice-rule cap (2%).** This is the author's deliberately conservative reference boundary. For exploratory work, it should be lifted or made configurable so higher mean wealth burdens can be represented and reported.
2. **Multiplier/I1 constraint (mu = 1.111 at tau_m = 0.9).** This is a separate mathematical validity condition. If the purpose is to investigate the upper frontier, the construction should be allowed to explore beyond it, but each such result must be explicitly marked as outside I1 / not a valid schedule under the current rule. Do not remove the diagnostic or relabel invalid schedules as valid.

The reference relationship between M2 and an income-equivalent burden is not fixed. As a simple arithmetic illustration, a 2% annual burden on wealth equals 20% of annual income when assessed wealth is ten times annual income, and 40% when it is twenty times annual income. Actual ratios vary across taxpayers and wealth bands. M2b is the model's cash-flow burden as a share of income; it should be reported alongside M2 rather than treated as a universal conversion factor or automatically equated with a statutory income-tax rate.

The author's historical observation that wealthy taxpayers have faced higher tax burdens in some past tax systems is a reason not to assume today's familiar range is a natural maximum. This note does not establish a historical numerical ceiling or claim that a particular higher WDT burden is desirable.

### Suggested reporting structure

Keep the outputs distinct:

- Revenue-weighted mean M2, plus distribution/wealth-band results where available.
- M2b cash-flow burden as a share of income, including the existing threshold shares.
- Marginal schedule rates and the maximum rate applied to a gain.
- Actual burden by wealth and income group.
- Whether the schedule satisfies I1 and any other feasibility conditions.
- Fiscal outcomes, fund/refund performance and political-success measures at each explored burden.

The sweep should extend progressively above the 2% reference point rather than assume a new arbitrary ceiling. Stop or flag points when the model cannot construct them, when I1 is breached, or when other stated validity conditions fail. Report those as boundaries discovered by the exploration.

## What I could not check

- I did not inspect the live 286c S2 output or its completed report. This note records the author's modelling intention and the repository's existing definitions, not a result from the pending frontier run.
- I did not establish a sourced historical range for top marginal or effective tax burdens. The historical point is retained as the author's motivation, not used as quantitative evidence.
- I did not verify whether every 286c construction path uses the same M2 choice-rule filter or whether its current implementation needs a separate exploratory mode. A code agent should trace that before changing the run design.

## Suggested next step

For the 286c follow-up, preserve the current 2% case as the reference, then add a separate extended frontier that can construct higher M2 targets. Parameterise or bypass the 2% choice-rule cap for that exploratory mode, and separately expose the mu/I1 boundary as a diagnostic: report valid and out-of-I1 schedules in distinct categories. Keep M2 and M2b side by side, and do not infer that a higher average M2 requires the same proportional increase for every taxpayer.
