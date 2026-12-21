# 481c: The council design, Build 2: the funding level, the target forms and the council's priority rule

- **Status:** ready; agent 4 (author, 2026-12-21); Manual mode
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 479c (retired: the design); 442c (run 11: the model and the cells it reproduces)
- **Read:** `results/479c-council-design/{wiring,gaps,design}.md`; `project/decisions.md` (2026-12-21); `project/agents/agent-code.md`

## What
B3 and B4 of design.md section 6.1 (gaps G2 to G5, G7).

## The work
1. The **funding level** z = F / F_target (F = S + L, trailing 3-year mean) as a council signal, and the target forms T0 (none), T1 (m years of D plus the next steps, never below s x A; m 10, 20, 30), T2 (k x F* on the completed plan, k 1.0 and 1.5, never below T1 at m = 10). Causal only: no whole-run quantity.
2. The **release** of a share of the excess above the target into cuts, with a stop on a tier-1 event (456c's named next study).
3. The **levy rule in both directions** (tau_h, tau_f on the runway, floor at the base).
4. The **priority rule** of design.md section 2.3: one instrument acts at a time, a dead band of plus or minus 20% on z, a 3-year dwell after a reversal; policies Fast, Light-75, Light-50 each with T0, T1 or T2.

## Rules
Each new lever is **off by default**, with a neutrality test (the run 11 base and arm C cells reproduce to the digit with it off) and a smoke file. Model code only; no study run except the smoke. Do not import from `results/run10/` or `results/442c-run11/` (451c, held, may rename them): put what a driver needs in the model as a lever. Mode: Manual.

## Concurrent builds
480c, 481c, 482c and 483c can run at the same time: they edit different modules. `levers.json` and the lever register table must stay sorted by lever name; the guru resolves mechanical conflicts there. Each stops with a green PR; the pilot (484c) needs all four.

## Done when
All off, and then T0 with Fast equals today's proactive council on the run 11 cells. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
