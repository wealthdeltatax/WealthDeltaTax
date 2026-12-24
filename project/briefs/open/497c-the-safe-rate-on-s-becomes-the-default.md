# 497: The safe rate on S becomes the default

- **Status:** ready; agent 6 (guru, 2026-12-24; the author may reassign); mode as the session prompt names it
- **Agent:** 6
- **Needs:** ~488c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** 495c (the lever); 488c (its `M1c_own`, `M1_own`)
- **Read:** `project/progress/done/495c.md` (what else reads S's value); `results/495c-short-reserve/report.md`; `model/model_v3/core/{revenue,waterfall}.py`; `results/488c-confirmation/measures.py`

## Goal
The author ruled (2026-12-24) that S earning a safe 1.46% real is the model's default.

## Design
1. **The funding figures first** (own commit). `core/revenue.py` (`m1c`, near line 574) credits the whole fund at `f['rr']`. Credit L at the fund's return and S at its own.
2. **The default:** `short_reserve_return` 1.46 in `levers.json`. The lever is refused with `safe_share` above 0 and with the capped fund, and those must keep working: under either, the default does not apply and the record says so, while a value the user sets still refuses the run.
3. **Records that move:** refresh pins, tripwire values and the lever register; give 1.46 a provenance row (scenario value, JST bills and safe assets, `model-specs/inputs.md`). List each refreshed value with old and new.
4. Old studies are not rerun. Say in the report that their drivers now give different numbers unless they set the lever to `off`.

## Touches
`model/model_v3/core/revenue.py`, `levers.json`, `runner/fund_switches.py`, tests, pins, `model-specs/{lever-register,parameter-provenance-curated}`.

## Stages and session budget
- S1: the funding figures, test, push. S2: the default, pins, pull request.

## Acceptance criteria
- With the lever `off`, every output is byte-identical to `main`'s on the rough run.
- With 1.46, `M1c` and `M1` equal 488c's `M1c_own` and `M1_own`.
- `safe_share` and capped-fund runs still run at their old numbers.
- `M1c` drives retirement where there is no replacement rule (`retire(relief, ...)`): the report says what moved.

## Checks to run
The full `standard-checks`; the rough run both ways.

## Out of scope
A drawn bill-rate series; the debt paydown and architecture gate's use of the fund's return (495c's notes); the papers.

## Open questions
None.
