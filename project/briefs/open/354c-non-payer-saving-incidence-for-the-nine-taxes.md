# 354: Non-payer saving incidence for the nine taxes

- **Status:** underway (agent 6 keeps it, author 2026-12-10; PR 130 conflicts with main, merge main first; the rescale ruling is to build)
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-10
- **Depends on:** 315c (done), 345c (done)
- **Read:** `project/brief-suggestions.md` (Non-payer saving has no incidence for income tax, NICs and VAT); `model/model_v3/runner/runner.py` (`core_run`, `r['P5']`); `core/burden.py` (`incidence`); `data/country-packs/GBR/household_incidence.csv`; the rows I-H9a to I-H11j (315c) in `model-specs/inputs.md`; `results/incidence/report.md`

## Goal
The household arm's non-payer saving (M4a to M4c) covers the six retired taxes only (`r['P5']` is cut to the six), so with all nine retired the median worker's saving still reads 29.3% of the tax bill, and no 'average person' headline for the nine can be derived. The three added taxes are 23.35 of the nine's 31.46% of GDP. The author ruled (2026-12-10): extend it to the nine before the headline run, so 288c carries the nine.

## Design
Extend the incidence to income tax, NICs and VAT from the decile rows 315c entered (I-H9a to I-H11j; `incidence: proportional` stays the default and `etb` the alternative). Where the data is a fallback (proportional for the three), label it in the output. Default runs for the six are unchanged to the bit; the nine's M4 outputs are new columns or a new `scope` value. Report the median worker's saving as a share of the nine's tax bill and its range across `proportional` and `etb`.

## Ruling on the denominator (author, 2026-12-10)
Rescale: with all nine retired the median worker's saving read 107 to 120% of the recorded tax bill because the nine's national receipts per household (about 24,900 a year) exceed the pack's household total tax (about 23,100). Scale the nine's incidence so the nine's pounds per household equal the household bill (one factor, about 0.93), state the factor in the output and the report, and add a row to `model-specs/assumptions-ledger.md` when it exists (358c) or to the judgement register. The default (six) run stays byte for byte.

## Stages
- S1: the extension, tests, the lever or scope value, the smoke row
- S2: the study read on Actions, the report `results/incidence-nine/report.md`, the change report; tripwire re-pin once

## Touches
`model/model_v3/runner/runner.py`, `core/burden.py`, `levers.json`, `lever_smoke.json`, tests, `results/incidence-nine/`, the tripwire baseline.

## Acceptance criteria
- A default run (six) is byte for byte as before; the tripwire holds.
- The nine's M4 outputs exist for both situations and both incidence methods, with the data status labelled.
- The report gives the median worker's saving as a share of the nine's tax bill.

## Checks to run
The model tests, `tests/project`, the tripwire, the lever smoke, `python3 project/tools/check_agent_docs.py`.

## Out of scope
The headline run; new incidence data (OpenAI, if the three rows prove thin, goes in a research brief).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 and S2 as before, then the guru's rework (2026-12-10): main merged (conflicts in `runner.py` both sides kept, `architecture.md` rows summed: `runner.py` 489, Core plus runner 6,231, Total 8,545; tripwire baseline re-pinned once to `653445b4...`, evaluation unchanged, PASS); the one rescale factor 0.927 under `incidence_scope: nine` (`Raw.scale`, stated in the run label under `incidence`; `six` has none, default run byte for byte as before); ledger row N1 updated (the guru had seeded it: now labelled "yes", factor and sizes stated); `test_incidence_nine.py` checks the factor (nine's pounds equal the bill, label, `six` has none); study rerun 48625130642 (2,000 paths, a and b, both methods) read, checks pass; `results/incidence-nine/report.md` rewritten.
- **Next:** the guru merges, or rules on the deciles the factor leaves off (below).
- **Decisions:** one factor for all nine taxes and all deciles, computed from the pack (bill sum over the nine's receipts sum), so it is the same under both methods; no per-tax or per-decile split (the author's instruction).
- **Gotchas:** the factor fixes the mean, not the deciles: median worker D5 reads 99.1% (etb) and 111.5% (proportional); by decile under proportional 84% to 124%, under etb 95% to 104% (`tables.md`). A decile above 100% is the data's disagreement.
- **Resume:** nothing.
- **Not run:** no local study run; lever smoke rows run on standard-checks. Local: new tests, budget, rules, burden, runner, arm_switch (partly, timeouts), doc checks, lane plan, tripwire PASS.
- **State:** done, waiting for standard-checks
<!-- progress:end -->
