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
- **Done:** S1 pushed (ae4c8173): lever `incidence_scope` (`six` default, `nine`), `core_run` reads the nine's retirement years from the replacement rule (`r['repl']['names']`), `Raw.order`, `burden.incidence_status` (the data-status labels), `test_incidence_nine.py` (6 tests), lever smoke row, `runner.py` budget 467 to 483 in `architecture.md`, tripwire `levers_sha256` re-pinned once (the evaluation hash did not move: the six's default run is byte for byte as before). S2: driver `results/incidence-nine/run.py`, `tables.py`, workflow `incidence-nine.yml`; smoke run 48528349348 and the full run 48528690878 (2,000 paths) read, checks pass (six equals the nine's prefix; sum test). Report `results/incidence-nine/report.md`: median worker D5 saving of the nine's bill 106.9% (etb) to 120.2% (proportional), six alone 29.3%.
- **Next:** the guru reads the finding (the nine's M4a passes 100% of the recorded bill) and rules on the denominator; merge.
- **Decisions:** the scope is a lever, not new output ids: under `nine` M4a to M4c and DH1c cover the nine, so every reader of those outputs follows. `nine` without the replacement rule is refused (the three never retire). Branch is `code/354-incidence-nine` (the study workflow's filter is `code/354-*`).
- **Gotchas:** FINDING from the smoke run: with all nine retired the median worker's saving reads 107 to 120% of the recorded tax bill (M4a), because the nine's national receipts per household (about 24,900 a year) exceed the pack's household `total_tax` (about 23,100): 108% overall. The three are 19,100 of the 24,900. M4a for the nine therefore passes 100%; the headline needs a ruling on the denominator (rescale the nine's incidence to the household bill, or read against the nine's own pounds). Not decided here.
- **Resume:** nothing to resume; the run 48528690878 is read (report in `results/incidence-nine/`).
- **Not run:** no local study run; tests run locally: new tests, burden, runner, out_burden, rules, budget, fund_switches, arm_switch, out_*, replacement, effects, tests/project, tripwire (PASS after the re-pin). Lever smoke runs on standard-checks.
- **State:** done, waiting for standard-checks
<!-- progress:end -->
