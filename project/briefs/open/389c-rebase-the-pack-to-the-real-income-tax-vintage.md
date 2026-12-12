# 389: Rebase the pack to the real income-tax series (30.958% of GDP) before run 9

- **Status:** ready
- **Agent:** none
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 378c (done: the vintage moves no conclusion, the WDT relief was re-sized not re-solved); 372c (done)
- **Read:** `results/current-system-comparator/inputs-real.csv` and `report-378.md` (the vintage section); `data/input-register/` (the nine taxes and the register rows); `model-specs/pace.md`; `model/model_v3/levers.json`; `project/decisions.md` heading "2026-12-12 (night, 2): 378c retired"

## Goal
The pack holds the nine taxes at the old vintage (31.46% of GDP); the real series (OBR October 2026 outturn, National Accounts basis) is 30.958%. 378c showed the vintage moves no comparator conclusion, but run 9 is the refresh where the baseline should be the real one, so the headline, the relief and the pace x are all on one vintage.

## Design
(1) Take the nine starting receipts and the six of phase 1 from `inputs-real.csv` into the register and the pack with provenance (source, date, basis) and say which pack and register rows change. (2) Re-solve the relief and the pace x at the new base (378c only re-sized the relief at the same pace). (3) The unreactive 288c cell is rerun on the new pack as the first check: report how far each failure axis moves against run 8 (expect small), and the council scenario's ceiling (31.46% of GDP before). (4) Re-pin the tripwire (`python3 project/restructure/move_tripwire.py`), list every file whose number moves, and keep run 8's records unchanged (labelled by the old vintage).

## Touches
`data/input-register/` rows and `metrics.json` (then regenerate `model-specs/metrics.md`), the pack, `levers.json` only if a default moves, the tripwire baseline, `model-specs/lever-register.md`, tests that pin the old numbers, a caller workflow for the check run.

## Stages
- S1: the pack and register change with provenance, the tripwire re-pin, tests. Checkpoint: pushed; check: `standard-checks` green
- S2: the unreactive check run on Actions (one part checkpointed first), `results/pack-rebase/report.md`: the move on each failure axis against run 8

## Acceptance criteria
- Every changed number has a source and a basis; run 8's committed records are untouched.
- The report shows the old and the new vintage side by side for the six, the nine, the relief and the pace x.

## Checks to run
`standard-checks`; the Actions check run.

## Out of scope
Rebasing household wealth (390c), any lever or default change, rewriting earlier records.

## Open questions
Which real figure is the base for the six of phase 1 if the National Accounts and cash series differ (378c: 7.701 against 8.110): S1 names the choice and the guru confirms before S2.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** not started
<!-- progress:end -->
