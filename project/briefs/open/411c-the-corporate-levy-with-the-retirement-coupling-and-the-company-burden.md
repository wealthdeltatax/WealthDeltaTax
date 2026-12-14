# 411: The corporate levy with the retirement coupling, and what it costs a company

- **Status:** unassigned; Staged (author, 2026-12-14): the author wants every open brief finished and 407c done before any of this starts. Staged after 407c. Nothing here is released until the guru says so.
- **Agent:** none
- **Needs:** 410c, 407c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** 284c; 293c; 301c; 285c
- **Read:** `model-specs/corporate-levy.md` (the phase-in section names `with_retirement` as not built, and why); `model/model_v3/core/levy.py`; `results/corporate-levy-tranche/`; `results/coupled-retirement/`; `model-specs/effects.md`

## Goal
The corporate levy is a council partner and a useful early income stream. The author's hypothesis: where ownership is 100% attributed native, the levy cuts the company's long-run tax bill, because the incidence moves to the owners, and this raises productivity, reinvestment and revenue. Build the one missing piece and measure the burden.

## Decisions (author, 2026-12-14)
Show what burden the corporate levy puts on businesses. The productivity response is a hypothesis; the model states a size and measures the fiscal consequence.

## Design
**Coupling (S1).** `levy_phase: with_retirement` (301c, not built): the phase scale is the share of corporation tax and business rates retired, read year by year inside the replacement state, so the levy is scaled by what has been replaced. The levy is assembled before the run today, so this is a new coupling in the waterfall; write the design before code and say what it changes in `levy.py`. Off by default; `fixed` stays bit for bit.
**Burden table (S2).** For each year and decade, per native-share and attribution setting: corporation tax and business rates retired, the provisional levy paid, the native reclaim, the net change in the company's tax bill as a share of the profit base (gross operating surplus 20.4% of GDP, a proxy labelled), by foreign share. State where a fully attributed native company's bill falls and where a foreign or unattributed one rises.
**Effects layer (S3).** On the companies whose bill falls, sweep `effect_productivity_pct` and `effect_capital_share` as stated assumptions, labelled assumed, off in the central case. The retired corporation tax is lost revenue the WDT must replace; report whether any productivity gain repays it, at what size.

## Touches
`model/model_v3/core/levy.py` and the waterfall coupling (the 407c Touches checklist); `model-specs/corporate-levy.md`; `results/corporate-burden/` (new); a workflow caller `.github/workflows/411c-corporate-burden.yml`.

## Stages and session budget
- S1: the coupling design, then the code, off equals today byte for byte. Checkpoint: pushed; check: the neutral test, the tripwire, the 293c special cases (`n = 1` net zero; `tau_f = tau_h = tau_0`).
- S2: the burden table. Checkpoint: report pushed; check: the sums equal the levy lines.
- S3: the effects layer and report.

## Acceptance criteria
The burden table exists for the register's native shares (41.2 and 46.3%) and for 100% native as a limit case; the report says whether the hypothesis holds on the fiscal side and the size the productivity effect would have to be.

## Checks to run
`standard-checks`; the neutral test; the S3 run on Actions.

## Out of scope
Estimating the productivity response; unlisted companies; buybacks and issuance (named as unknown).

## Open questions
none

## Implementation notes
<!-- progress:start -->
- **Done:** none. **Next:** wait for the Needs line to clear, then the guru sets Status to ready and names the agent. **State:** not started.
<!-- progress:end -->
