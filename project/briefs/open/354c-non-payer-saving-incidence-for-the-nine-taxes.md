# 354: Non-payer saving incidence for the nine taxes

- **Status:** ready (gates 288c; first priority for agent 6, author 2026-12-10)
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
- **Done:** S1 pushed (ae4c8173): lever `incidence_scope` (`six` default, `nine`), `core_run` reads the nine's retirement years from the replacement rule (`r['repl']['names']`), `Raw.order`, `burden.incidence_status` (the data-status labels), `test_incidence_nine.py` (6 tests), lever smoke row, `runner.py` budget 467 to 483 in `architecture.md`, tripwire `levers_sha256` re-pinned once (the evaluation hash did not move: the six's default run is byte for byte as before). S2: driver `results/incidence-nine/run.py`, `tables.py`, workflow `incidence-nine.yml`; the 40-path smoke run (48528349348) read: runs, checks pass, tables fill.
- **Next:** read the full run (2,000 paths, situations a and b, proportional and etb), write `results/incidence-nine/report.md`, fill the change report, PR.
- **Decisions:** the scope is a lever, not new output ids: under `nine` M4a to M4c and DH1c cover the nine, so every reader of those outputs follows. `nine` without the replacement rule is refused (the three never retire). Branch is `code/354-incidence-nine` (the study workflow's filter is `code/354-*`).
- **Gotchas:** FINDING from the smoke run: with all nine retired the median worker's saving reads 107 to 120% of the recorded tax bill (M4a), because the nine's national receipts per household (about 24,900 a year) exceed the pack's household `total_tax` (about 23,100): 108% overall. The three are 19,100 of the 24,900. M4a for the nine therefore passes 100%; the headline needs a ruling on the denominator (rescale the nine's incidence to the household bill, or read against the nine's own pounds). Not decided here.
- **Resume:** the full run is started by the head commit's [run]; read with `gh run view <id> --log > run.log` and `python -I project/tools/decode_read.py run.log out`.
- **Not run:** no local study run; tests run locally: new tests, burden, runner, out_burden, rules, budget, fund_switches, arm_switch, out_*, replacement, effects, tests/project, tripwire (PASS after the re-pin). Lever smoke runs on standard-checks.
- **State:** S2 full run dispatched, waiting for the run
<!-- progress:end -->
