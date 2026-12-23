# 488c: The council design, Run 4: the chosen policies across 36 scenarios

- **Status:** ready; agent 3 (author, 2026-12-23); starts when 495c is merged; policies chosen (486c); Manual mode
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 479c (retired: the design); 442c (run 11: the model and the cells it reproduces)
- **Read:** `results/479c-council-design/{wiring,gaps,design}.md`; `project/decisions.md` (2026-12-21); `project/agents/agent-code.md`

## What
R4 of design.md section 6.2.

## Policies (author, 2026-12-23)
Three: Fast with T2; Fast with T2 and the council's runway band at 40 to 80; Light-75 with T2 (`results/486c-policies/report.md`).

## The short reserve (author, 2026-12-23)
Run with `short_reserve_return` 1.46, flat (495c), unless the author rules otherwise after 495c's comparison.

## Added 2026-12-23 (guru): from 495c, and for 475c
- `results/484c-pilot/engine.py` does not pass `short_reserve_return` through: wrap it as `results/495c-short-reserve/run.py` does, and check each run's record shows the lever.
- 475c (run 13, agent 5) differences behaviour against this run's baselines: wealth concentration (top 1 and 10 percent), effective rate by wealth percentile, realised over legislated receipts, the funding mix and the burden pair. Extract them, and take any that 475c adds before dispatch.

## Added 2026-12-24 (guru): before the full run
The driver is on `code/488-confirmation` (nothing has run). Merge `main` into it first.
- **Plan and timed jobs failed** (run 51443786591): `run.py:53` asserts 36 scenarios and builds 37. Run all 37 (more than the design's count is allowed) and correct the assert.
- **Add 475c's baselines** to `measures.py` (design: `results/475c-behaviour-design/design.md` section 2, pull request 310): A1 wealth by band and in total over GDP, taxed and untaxed, by year; A2 per band, net WDT over wealth in life (death part out), by year and as means over years 1-30, 31-100, 101-300; A3 gross payments and gross refunds, % of GDP (p50, p90, p99), and the fund's net purchases, % of GDP, by year.

## The work
Three policies on 36 scenarios, 3 seeds. Also the burden pair (wealth-tax and income-tax equivalent, income = change in net worth, decisions 2026-12-21), the beneficiary block, the funding mix (M1a+M1b+M1c-M1d = M1), the stability, payability and equity measures of 461c R5 to R11, the tolerant zone and the declaration haircut arm (478c) for the recommended policies only, and the tier and curve outputs of 480c.

## Added 2026-12-22 (author): the scenario set
The 36 include resampled history (blocks of 3 and 10 years) and a worst case in situation b. If design.md's 36 lack either, add them on top and report the added runner-hours.

## Added 2026-12-22 (guru): from 478c S2b
The tolerant zone and haircut arm carry the verification rate (0 to 20%) as a range: the honest-open upper bound depends on it (past 5 at 0%, about 1.5 at 20%). S2b found the council and x 30 leave the zone unchanged, so it need not be rerun for every policy unless the receipts move.

## Added 2026-12-22 (author): use the speed-up
Runs with 491c's stepping on. Since PR 305 `council_stepping` is on by default and the runner sets `ctx.step` from the levers (an earlier line here said a driver must set it; that was before the default changed). Check that each run's record says `stepped` (`raw.thr['stepping']`): a study subclass of a replacement rule falls back to passes unless it declares `row_by_row = True`.

## Before reading relief figures (493c, 2026-12-23)
`waterfall_view`'s `R` adds `cap_cut` and `repl_paid` but not `release_cut` (`core/waterfall.py`). Check whether the council's release is missing from any relief figure this run reports; say so in the report.

## Rules
The run is split into **separate workflow jobs**: a matrix of cell groups, each job writes its own cells and prints its own sha256, a failed job is rerun alone, and the merge step only concatenates. Workflow named with the brief number first; results in `results/<NNN>c-<name>/`. Run `--plan` first and report the runner-hours against the design's estimate before the full run (author, 2026-12-21: a long run is fine, split it into more jobs). Mode: Manual.

## Done when
The confirmed frontier and the full measure set for each recommended policy. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
