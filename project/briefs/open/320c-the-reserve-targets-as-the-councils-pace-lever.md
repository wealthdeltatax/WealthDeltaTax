# 320: The reserve targets as the council's pace lever

- **Status:** review (revived by the author 2026-12-09, "do brief 320c"; parked 2026-12-07)
- **Agent:** none
- **Needs:** 313c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 306c, 313c
- **Read:** `model-specs/swf-redesign.md` (the targets: S* = s A, L* = max(3 A, n (D_t + Delta_t)); the pause at p L*; the cap C; section 6 on A); `model-specs/pace.md` (the fund must hold about p n = 2.25 years of the revenue already replaced); `results/pace-of-replacement/report.md` (306c: the levers it ranked did not include n or p); `results/promise-floor/` (313c); `project/decisions.md` (2026-11-29: A tied to receipts)

## Goal
The author's question: the reserves grow with GDP, is that necessary, and is their growth rate a lever the council can pull to speed tax replacement? Today L* is `max(3 A, n (D_t + Delta_t))`: it grows with the revenue already replaced (a share of GDP times the share retired) and with the next planned step, n years of it, and a step pauses when L is below p of L*. n and p are the council's reserve-growth levers. Rank them.

## Design
1. **Say what grows and why.** In a spec note (`model-specs/reserve-targets.md`): which part of the reserve scales with GDP (L*, through D_t), which does not (S* = s A, the refund scale, tied to receipts or fixed), and what each reserve covers: S the refunds, L the replacement of revenue if WDT receipts fall. The author's reasoning (shocks scale with GDP) tested: a refund scales with payers' wealth, not GDP; the replacement scales with GDP.
2. **Sweep** n in {0.5, 1, 2, 3, 5}, p in {0.5, 0.75, 0.9, 1}, s in {1, 3, 6} months of refunds (the swf-redesign grid), and A tied to GDP against tied to receipts (the 2026-11-29 note), both situations, the 268c council, 200 paths by three seeds, 300 years, tranche N 3 and the constant levy, `fund_cost: government`, the 313c promise floor on at its holding c.
3. **Report:** the six's and the nine's median time and never-share, years saved against n 3, p 0.75 (the base), political failure, fund failure (refund and cost), the refund promise under the 313c floor (does a smaller reserve break it), the reserve as % of GDP, the share of years paused. Rank n, p, s and the A choice by years saved per unit and by the promise's cost.
4. **Reading:** whether a smaller L* speeds replacement and what it costs the promise and the political failure share; whether the best setting is a clear pull for the council or trades a promise.

## Touches
`model-specs/reserve-targets.md` (new), `results/reserve-targets/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`), its workflow. No model code unless `A` tied to GDP is not a lever; if so, one lever, default unchanged, a test, a smoke entry and the guru checklist rows.

## Stages
- S1: the spec note and driver; dispatch with `[run]`; push. S2: read; report; change report; pull request.

## Acceptance criteria
- The spec states what scales with GDP and what covers what.
- A table of n, p, s and A against years saved, political failure and the promise, both situations, with run id, brief and commit.

## Out of scope
The cap's design, a new fund structure, the coupled retirement rule, the effects levers.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 (spec, lever `reserve_unit_gdp`, driver, workflow) and S2: study 48303628815 read; `results/reserve-targets/report.md`, `tables.md`, `meta.json`, `runs.jsonl.gz`. Finding: no setting of n, p, s or A moves the pace (six 38 to 42 years in a, 21 to 22 in b); no step ever pauses; s and A tied to GDP change the unpaid-refund and political-failure counts.
- **Next:** the guru merges PR 115 on green `standard-checks` and retires the brief.
- **Decisions:** `s` as a multiple of A; c = 2 (313c found no holding c); tranche net 3%, corporate levy constant; `fund_cost: government` at the lever defaults; GDP-tied A sized per (situation, seed) on the base cell, years 1 to 50. Files outside Touches: the lever's model files, `architecture.md`, the tripwire baseline.
- **Gotchas:** the first standard-checks was red on the brief header (status word, agent) and a stale lane plan: fixed. I ran the new tests, the tripwire and a smoke of the driver by hand before reading AGENTS.md rule 1 (passed).
- **Resume:** `gh run list --branch code/320-reserve-targets`
- **Not run:** standard-checks on the final commit, started, not read.
- **State:** done, waiting for standard-checks
<!-- progress:end -->

## Change report
```
Change report
- Task: brief 320c, the reserve targets as the council's pace lever (S1, S2)
- Files changed: core/waterfall.py (unit_setting, A tied to GDP), runner/runner.py and fund_switches.py (wiring), levers.json, lever_smoke.json, tripwire baseline, architecture.md (budget), tests/model/model_v3/test_reserve_unit.py, model-specs/reserve-targets.md, results/reserve-targets/ (run.py, tables.py, report.md, tables.md, meta.json, runs.jsonl.gz), .github/workflows/reserve-targets.yml, the brief, the lane plan
- What is different now: lever reserve_unit_gdp (off or a percent of GDP; default off, the old run byte for byte); the study of n, p, s and A
- New or changed interfaces: the lever; the run record carries reserve_unit_gdp when on
- Acceptance criteria: the spec states what scales with GDP and what covers what: met. A table of n, p, s, A against years saved, political failure and the promise, both situations, with run id, brief and commit: met (tables.md, report.md)
- Deviations from the brief: model code was needed (A tied to GDP was not a lever); c = 2 because 313c found no holding c; s as a multiple of A, not months; status and agent words changed to what the lint accepts
- Risks / follow-ups: the finding holds while the surplus is held in the fund (E0); with E1 or the 336c cap the targets may bind: a new run
- Instruction friction: none new; I ran checks by hand before reading rule 1 (noted in the brief)
- Verification: study 48303628815 read (commit 3aff2f0f, 0 skipped); standard-checks on PR 115: first run red on lint, fixed, final run started, not read; check_agent_docs and the lane plan check pass locally (allowed)
- Overview sections likely needing an update: the fund design and the study ledger
- Commit / branch: code/320-reserve-targets, PR 115
```
