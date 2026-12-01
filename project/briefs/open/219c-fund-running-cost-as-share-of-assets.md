# 219: Fund running cost as a share of fund assets

- **Status:** underway; Agent 6 (2026-12-01), runs in parallel with 214c; start from main
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-01
- **Depends on:** 213c, 208c
- **Read:** `model-specs/swf-redesign.md` section 3 and section 6 (the year, step 3); `model/model_v3/core/waterfall.py`; register row I-D8m in `model-specs/inputs.md`; `project/inbox/from-openai/OA-20261130-09-operating-cost.md`; the register row checklist in `project/agents/agent-guru.md`

## Goal
Give the waterfall the running cost the author has chosen, in the form the evidence reports it: a share of fund assets, not of GDP.

## Decisions (author, 2026-12-01)
All recurring running costs, investment managers' fees included: 20 basis points of fund assets a year, tested from 5 to 55. The author likes the range; the figures are guesses anchored on comparators, mostly unchecked.

## Design
- `o` becomes basis points of fund assets a year: the year's cost is `o / 10000` times S + L at the start of the year, after the year's revaluation and before refunds are paid. That base is the guru's placement (Proposed): the note says average assets, but the closing balance depends on the cost. State it in the code and the report.
- Everything else in step 3 stays: paid from cash, then L; unpaid is a fund failure, carried. An empty fund therefore has no new cost; say so in the report.
- The code default stays 0, so nothing changes until a caller passes a value (216c). `o` no longer needs `gdp`.
- Row I-D8m: unit basis points of fund assets a year; low 5, central 20, high 55; labelled **(J)**, a guess with the note as its source. No new row.
- Check whether the model's return inputs are already net of fees. If they are, or it cannot be told, say so in the report as a possible double count; change no return.

## Touches
`model/model_v3/core/waterfall.py`, `tests/model/model_v3/test_waterfall.py`, `model-specs/inputs.md` and the register files of the checklist (including `tests/model/data/test_build_inputs.py`, the fixture, the generated cards and the `inputs.json` hash in `project/restructure/move-tripwire-baseline.json`), `results/fund-running-cost/` (report), `results/speedup/ledger.md`, `project/agents/friction-log.md` (append only), `project/lane-plan.html` and the agent table in `project/STATUS.md` (generated; only if this header changes).

## Inputs and early check
Legacy arm, `median_mid`, 200 paths, seed 20261118, the 208c early-check settings: report the year both reserves fill, the paths with an unpaid refund or cost, and L at years 25 and 100 for `o` = 0, 5, 20, 55. Stop and report if 20 basis points moves the median fill year by more than 2 years.

## Acceptance criteria
- `o` = 0: waterfall results identical to main (hash of the result arrays, with and without the replacement hook), and the switch-off outputs unchanged.
- A hand-number test: with known balances the cost is `o / 10000` times them; a test that a cost the cash and L cannot pay is a fund failure and is carried.
- The early-check table is in the report; the register checklist passes.

## Checks to run
`tests/model/model_v3` with `-m "not converge and not split"`, `tests/model/data`, `tests/website/cards`, `tests/project`, `python -I project/restructure/move_tripwire.py`, as separate commands.

## Out of scope
The runner (216c); household arm (214c); any change to returns or to other steps of the year.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** block 0 (branch `brief/219-running-cost` from main e8f7f3f, report skeleton).
- **Next:** read waterfall step 3, change `o`, tests, hash identity at `o` = 0, then the early check.
- **Decisions:**
- **Gotchas:**
- **Resume:** (branch `brief/219-running-cost`; `git fetch origin brief/219-running-cost:refs/remotes/origin/brief/219-running-cost`)
- **Not run:**
- **State:** underway (block 0)
<!-- progress:end -->
