# 213: Fund waterfall, the L backstop and the failure events (switch, default off)

- **Status:** done; reviewed and retired by the guru 2026-12-01 (early check reproduced byte for byte; waterfall, fund, budget and project tests pass; CI green on main)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-11-30
- **Depends on:** 207c (merged), 188g (revised specification)
- **Read:** `model-specs/swf-redesign.md` sections 1, 3, 4, 5 and the year in section 6; `model/model_v3/core/fund_design.py` and `tests/model/model_v3/test_fund_design.py`; `results/fund-cap/report.md` (what 207c measured); the 207c entry in `project/agents/friction-log.md` (the `s_b` flaw); `project/inbox/from-openai/OA-20261130-04-188g-waterfall-clarification.md` (test cases)

## Goal
Replace the 207c fund year with the ruled waterfall: refunds paid gross and first from S then L, receipts, operating costs, S restored (L tops up), committed replacement from L if needed, L refilled; with the failure events recorded as the specification's table. Behind a new switch; the 207c capped fund and `fund()` stay reachable, so nothing existing moves.

## Decisions (author, 2026-11-30)
S is for refunds only. When S is empty L pays refunds; that is a dated flag, not a failure. Failure is a refund or operating cost unpaid after S and L. Failing to replace cut taxes is a political failure, not a fund failure. S is restored before L; S below target is a warning. Cuts pause on L only (213c does not pause; 208c does).

## Design
Follow section 3 (events), 4 (L target) and the year in 6, steps 1 to 6; this brief adds no rule.
- Inputs: gross receipts and gross refunds as separate (T, P) arrays (not their net); `o` operating cost, % of GDP a year (zero); `n` and the plain-3A comparator (`n` = 0); the existing A options. Legacy arm: gross refunds are `-run['refund']`, gross receipts `wdt - run['refund']` (revenue.py, the 207c call). Household arm: refuse with a clear error until 214c (the arm books refunds inside the tax line).
- Step 5 and the L target need the cut state, so fix an interface for 208c and ship a no-op default: a hook with `demand(t)` returning (D_t, Delta_t), the revenue already replaced and the cost of the next planned step, and `after(t, residual, S, L, surplus)` returning the planned and extra cut draws. With no hook D = Delta = 0 and L* = 3 A, so 213c is testable alone.
- L* = max(l A, n (D_t + Delta_t)). The cap C = S* + L* applies as a flag `cap` (default true); with it false the surplus stays in L above target and is reported as such (cases E0, E2, E3 of 208c).
- Fix the 207c flaw: `s_b` with no usable refund series raises ValueError (it set the target to zero silently, so the household "0 breaches" was meaningless). Keep the A3 guard.
- Per path and year records, and the first year of each event: refunds due, paid, unpaid; S and L closing and target; L draw for refunds, for S restoration and for replacement; operating costs paid and unpaid; fill years of S, of L and of both; surplus and release; the events of the table. S-only accounting is named in comments and the report.
- Label the one remaining cash simplification: receipts arrive after refunds but the year is annual, so intra-year timing is not modelled.

## Touches
`model/model_v3/core/fund_design.py` (108 of 250 lines; a new `core/waterfall.py` at layer L1, budget 250, if it grows past 250, with rows in `architecture.md` 6.1 and 5.1), `model/model_v3/core/revenue.py` (hook only, 461 of 520), `tests/model/model_v3/conftest.py` and `test_groups.py`, a new `tests/model/model_v3/test_waterfall.py`, `model-specs/inputs.md` and the register files by the checklist in `project/agents/agent-guru.md` (rows: waterfall switch, `n`, `o`, `cap`; re-pin the tripwire hash and the register count, the step 207c missed), `results/fund-waterfall/` (report, `early_check.py`), `results/speedup/ledger.md`, `project/lane-plan.html` and the agent table in `project/STATUS.md` (generated; only if this header changes). Not `arm.py` or `switches.py`.

## Inputs and early check
Rows added here. Early check, stop and report the numbers if it misses: legacy arm, `median_mid`, 200 paths, seed 20261118, the 207c schedule, plain 3 A, no hook, `o` = 0. Report the year S fills, the year L fills, the year both fill, and the event counts; compare with 207c (fill year 6, short fill 3, cap 41, 31, 23, 16.5% of GDP at years 10, 25, 50, 100). Differences are expected from paying refunds gross and first; a fill year later than 12 or an S-empty event in more than 10% of paths is a stop.

## Acceptance criteria
- Switch off and the 207c design: byte-identical to main (`cmp`, rough size, household, 20 paths, `--run-date 2026-01-01`).
- The six cases of OA-20261130-04 as tests: ordinary year; S below target (S refilled before L); S empty (L pays refunds, S restored before L afterwards); persistent weak receipts (warnings, no false failure); severe shock (an unpaid refund, a fund failure, carried and paid first); L draw for replacement kept apart from L draw for refunds (the hook may be a stub here).
- The cap invariant holds with `cap` true; with it false the surplus is in L and reported; release never negative.
- The register rows pass the checklist and the tripwire passes.
- Run time against the ledger; the walk with the hook is reported.

## Checks to run
`tests/model/data`, `tests/model/gate`, `tests/website/cards`, `tests/model/model_v3`, `tests/project`, each as a separate command (the whole `model_v3` suite if the session allows; else the subset and say so); the early check; the switch-off `cmp`.

## Out of scope
The replacement rule, the fill-period start rule and the pause (208c); household refunds (214c); the output ids (215c); the runner (216c).

## Open questions
None. Whether step 5 precedes step 6 is the guru's placement (Proposed): implement it as written and report if it makes no difference on the constant path.

## Implementation notes
<!-- progress:start -->
- **Done:** `core/waterfall.py` (layer 1.5), `revenue(waterfall=)` hook (off by default), `s_b` fix in `fund_design.py`, `test_waterfall.py` (16 tests, the six OA cases), register rows I-D8k to I-D8n with the checklist and the tripwire re-pin, `results/fund-waterfall/` (report, `early_check.py`, JSON), ledger row, switch-off `cmp`, suites.
- **Next:** 208c fills the hook; 214c the household arm; 216c the runner.
- **Decisions:** the return revalues S and L and is never cash (report section 2); costs from cash then L; carried refund paid from receipts first; waterfall at layer 1.5 (an import must go to a strictly lower layer).
- **Gotchas:** the checklist's tripwire step needs `git fetch --unshallow origin`; core_run needs `full=True` for a refund line in the legacy arm; the household arm has no gross refunds (refused until 214c).
- **Resume:** (branch `brief/213-fund-waterfall`; `git fetch origin brief/213-fund-waterfall:refs/remotes/origin/brief/213-fund-waterfall`)
- **Not run:** `quick`-size byte comparison (rough done); run-level timing of the switch on (not wired).
- **State:** done
<!-- progress:end -->

```
Change report
- Task: brief 213c, fund waterfall, L backstop and failure events (switch, default off)
- Files changed: model/model_v3/core/waterfall.py (new, 163 lines); core/fund_design.py (`stress_target`, `mix_return`; s_b now refuses an empty refund series); core/revenue.py (`waterfall=` hook); model-specs/architecture.md (6.1 row, totals 7,301 / 5,048, layer 1.5, imports); tests/model/model_v3/conftest.py (LAYER row); test_waterfall.py (new); model-specs/inputs.md, judgement-decisions.md, data/input-register/inputs-display.yml and inputs.json, tests/model/data (pins 309 to 313, fixture), website/notes/pages (cards): rows I-D8k to I-D8n; project/restructure/move-tripwire-baseline.json (hash); results/fund-waterfall/; results/speedup/ledger.md.
- What is different now: `revenue(waterfall={})` runs the waterfall fund on gross receipts and refunds; default off, nothing existing moves.
- New or changed interfaces: `revenue(..., waterfall=None)`; `waterfall.waterfall_fund`, `waterfall_view`, `NoHook`; `fund_design.stress_target`, `mix_return`; register rows I-D8k to I-D8n (not read by any run).
- Acceptance criteria: all met (report section 4): switch-off `cmp` identical but for inputs_sha256 (rough size); six OA cases as tests; cap invariant and release sign; register checklist and tripwire; run time reported.
- Deviations from the brief: none in scope; the generated register files and cards were edited by the checklist; the walk with the hook was timed with a stub.
- Risks / follow-ups: A1 fails the refund guarantee in 177 of 200 paths; the household arm needs 214c; no run reaches the switch until 216c.
- Instruction friction: none new (the missing tripwire step in the checklist was already logged and is now in it).
- Verification: early check at 200 paths (no stop: fill year 6, S empty in 1 of 200); data, cards, project suites, gate (16, one deselected), tripwire PASS, the CI-equivalent `model_v3` run (513 passed, converge and split marks and the smoke file separately: 11 passed); whole `model_v3` including converge and split marks not run.
- Overview sections likely needing an update: the fund (swf redesign status), register count 309 to 313, architecture budget totals.
- Commit / branch: brief/213-fund-waterfall, merged to main: brief 213c merged, ready to retire.
```

