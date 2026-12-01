# 219: Fund running cost as a share of fund assets

- **Status:** done; retired 2026-12-01 (guru review: criteria met; CI result and diff read, no rerun)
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
- **Done:** all blocks: `o` as basis points of S + L, tests, hash identity at `o` = 0, row I-D8m (5 / 20 / 55, (J)), early check, report.
- **Next:** none (guru review).
- **Decisions:** placement at the start of the year after revaluation (guru, Proposed); a carried unpaid cost is not charged again as a percentage.
- **Gotchas:** the tripwire needs the `inputs.json` hash re-pinned after a register change.
- **Resume:** (branch `brief/219-running-cost`)
- **Not run:** `converge` and `split` model tests, the real-repository gate test (hours).
- **State:** done, merged

```
Change report
- Task: 219c, fund running cost as a share of fund assets
- Files changed: core/waterfall.py (o = bp of S + L, start of year after revaluation; gdp no longer needed); test_waterfall.py (hand-number, unpayable-cost and empty-fund tests); model-specs/inputs.md, judgement-decisions.md, inputs-display.yml, inputs.json, outputs fixture, tripwire baseline (inputs hash) for row I-D8m; results/fund-running-cost/ (report, early_check.py, early_check.json); results/speedup/ledger.md; project/agents/friction-log.md
- What is different now: `waterfall=dict(o=...)` is a running cost in basis points of fund assets; default 0; I-D8m is 5 / 20 / 55 bp, (J)
- New or changed interfaces: `o` unit changed from share of GDP to bp of assets; `gdp` argument unused
- Acceptance criteria: o = 0 identical to main with and without the hook, tripwire passes: met. Hand-number test: met. Unpayable cost is a fund failure and carried: met. Early-check table in the report: met; 20 bp moves the median fill year by 0 (limit 2). Register checklist: met (no new row, 324 inputs).
- Deviations from the brief: none
- Risks / follow-ups: possible fee double count on the household arm's `safe` return (cannot be told); the placement convention is untested against average assets; household early check waits for 214c
- Instruction friction: one entry added (register checklist steps)
- Verification: model_v3 -m "not converge and not split" 577 passed; tests/model/data 118; tests/website/cards 8; tests/project 51; tripwire passes. Not run: converge, split, real-repository gate test
- Overview sections likely needing an update: fund waterfall, register
- Commit / branch: see git log, brief/219-running-cost
```
brief 219 merged, ready to retire
<!-- progress:end -->
