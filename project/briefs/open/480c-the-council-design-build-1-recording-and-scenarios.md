# 480c: The council design, Build 1: record the failures and the action paths; resampled history and the fund return as a lever

- **Status:** ready; agent 3 (author, 2026-12-21); Manual mode
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 479c (retired: the design); 442c (run 11: the model and the cells it reproduces)
- **Read:** `results/479c-council-design/{wiring,gaps,design}.md`; `project/decisions.md` (2026-12-21); `project/agents/agent-code.md`

## What
B1 and B2 of design.md section 6.1 (gaps G1, G8, G11).

## The work
1. **Record** (G1, G11): tier 1 (`l_backstop` and not `refund_unpaid`), tier 2 (`refund_unpaid`, plus `gov_draw` under `backstop`, `deferred` and `claim_lost` under `capped`), the **replacement shortfall as a curve, not one threshold**: the share of paths whose peak shortfall exceeds 0.01, 0.1, 0.5, 1 and 2% of GDP, and the years spent above each; the unfinished share at year 300; the count and size of level changes per instrument and the reversals; the P10, P50, P90 paths of the rate multiplier, threshold and levy by year. Exported as typed columns with the manifest naming each (the 461c R12a rule).
2. **Scenarios** (G8): block resampling of GDP growth and returns from historical years together (the same years for both; mean block 3 and 10 years; `core/returns.py:66-75` covers returns only; the series lacks 1940 to 1946, say how it is handled); the fund-only return shift (run 10's patch `r + shift`) as a lever; the named stresses X1 to X5 of design.md section 3.3 as scenario names.

## Added 2026-12-22: from the retired 461c (run 12)
Run 12 was retired unrun, so its extraction requirements come here: every cell-id key a typed column and the manifest typing the outcome columns (R12a); explicit `R` and `nph` columns; `six_complete_cum` and `nine_complete_cum`; a wider `block_share`; 30 death-calendar phases as the base. The measures R5 to R11 and the pair rule are 488c's. Agent 3: this reaches you after your PR was opened; add what is missing in the same PR or a follow-up, and say which.

## Rules
Each new lever is **off by default**, with a neutrality test (the run 11 base and arm C cells reproduce to the digit with it off) and a smoke file. Model code only; no study run except the smoke. Do not import from `results/run10/` or `results/442c-run11/` (451c, held, may rename them): put what a driver needs in the model as a lever. Mode: Manual.

## Concurrent builds
480c, 481c, 482c and 483c can run at the same time: they edit different modules. `levers.json` and the lever register table must stay sorted by lever name; the guru resolves mechanical conflicts there. Each stops with a green PR; the pilot (484c) needs all four.

## Done when
The run 11 base and arm C cells at 30 phases reproduce with all of it off; a test pins one tier-1 case by hand. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
