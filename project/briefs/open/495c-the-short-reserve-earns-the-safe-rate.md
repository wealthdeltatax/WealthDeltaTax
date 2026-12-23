# 495: The short reserve earns the safe rate

- **Status:** ready; agent 5 (author, 2026-12-23); after 494c (both edit `waterfall.py`); before 488c dispatches; mode as the session prompt names it
- **Agent:** 5
- **Needs:** 494c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-23
- **Depends on:** 494c
- **Read:** `model/model_v3/core/{waterfall,stepping,asset_base,effects}.py`; `model-specs/inputs.md` (the S10 component returns, near line 153); `results/486c-policies/run.py`

## Goal
S pays refunds and must be liquid. Today it earns the same drawn return as L, gains and losses (`waterfall.py`: `S, L = S * (1.0 + earned), L * (1.0 + earned)`). Let it earn a safe rate instead.

## Design
1. A lever `short_reserve_return`, default `off` (every number as before). Values:
   - a real rate in percent a year: S earns it, flat, in every year and path. The study value is 1.46 (JST bills and safe assets, full sample; a scenario value, no register row).
   - `floor` with a rate: S earns the lower of the fund's return and the rate. A comparison case only: it keeps the losses and drops the gains.
2. Only S changes. L, the households and the coverage rate `p` keep the fund's return. What moves the fund's return (`fund_return_shift`, the size effect, the debt paydown) does not move S.
3. With `safe_share` above 0 (the whole fund's safe mix) and the lever on, refuse the run.
4. Anything else that reads the fund's return to value S (the running cost, the architecture hooks): list it, and say in the report what each does.

## Comparison
The three 488c policies on W0-a, W0-b, W5 and X5, one seed, 1,000 paths: off, flat 1.46, floor 1.46. Report short paths, tier 2, median retirement year, unfinished, fund at year 100 and coverage.

## Touches
`model/model_v3/core/waterfall.py`, the lever in `levers.json` and the runner, their tests, `model-specs/` budget rows if needed, `results/495c-short-reserve/`, a workflow named `495c-*`.

## Stages and session budget
- S1: the lever and tests, push. S2: the comparison run, report, pull request.

## Acceptance criteria
- Off: outputs byte-identical on the rough run.
- A hand-computed case where the fund falls shows S unchanged in kind: it grows at the rate, L falls.
- On equals in passes and with `council_stepping` on.
- The comparison table, with each cell's record saying `stepped`.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
Changing the model's default (the author decides after the comparison); the papers; a drawn bill-rate series.

## Open questions
None.
