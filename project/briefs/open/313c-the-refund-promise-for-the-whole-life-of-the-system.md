# 313: The refund promise for the whole life of the system: a standing coverage floor

- **Status:** ready
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none; the author reads the table
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 309c, 310c, 304c (done)
- **Read:** `results/promise-constraint/report.md` (310c: a seed holds years 1 to 30 only); `results/cost-of-stopping/report.md` and `model-specs/cost-of-stopping.md` (309c: the refund liability derived from the refund rule, an upper bound); `core/waterfall.py`; `core/replacement.py` (the funding gate of a step); `core/kernel.py` (the cumulative tax paid, the cap, the cash envelope); `model-specs/swf-redesign.md`; `project/decisions.md` (tiers, the promise as a constraint)

## Goal
The author rules (2026-12-07) that the refund promise holds for the whole life of the system, not for 30 years. 310c's opening reserve holds years 1 to 30 and refunds fail later (up to 8 to 11% of GDP in total on failing fixed-path paths in (a), 64.6% on the slowest constant-levy path, runs up to 12 years). A seed cannot hold a promise whose liability grows with the base. Build and test a standing rule.

## Design
1. **The liability.** Define `L_t` for every year as in 309c, but exact: expose the kernel's own cash envelope (the cumulative net tax paid that caps a refund) through one accessor instead of 309c's upper bound; the refund owed if every payer line fell by the A2 reference (30%) in year t. Say in the spec note how it is computed and test it against 309c's cap (the kernel's value is at most the cap).
2. **The rule** `promise_floor` with the lever `promise_cover` c (0 is off: today's rule, byte-equal, every stored result unchanged): a replacement step opens only if the fund's refund reserve (S plus the part of L that is cash) is at least c times `L_t` after the step is paid; a step that fails the test waits (the existing pause), it is not cut. Refunds and running cost are paid first, as today. c in {0.5, 1, 1.5, 2}. If the author's earlier ruling (reserve fill and the refund guarantee first) needs a different gate, say so in the spec note before the code.
3. **Study:** both situations, the 268c council, 1,000 paths by three seeds, **300 years**, the crashes A1 to A4, the 299c descending paths and `fixed`, tranche N 1, 2 and 3 and the constant levy, `fund_cost: own` and `government`; the opening seed as 310c found it. The test: the smallest c at which **no path in any year of 300 has an unpaid refund**. Report per cell: unpaid refunds (count, total, peak, run, 310c's severity), the cost of the rule (the six's and the nine's median time and never-share, delay against c = 0, the reserve as % of GDP), and political failure.
4. If no c holds in some cell, name why (a one-year shock larger than any reserve the rule lets fill) and what would hold: a stated backstop line or an early refund cap, as a separate labelled cell, never as a recommendation.

## Touches
`model/model_v3/core/kernel.py` (the accessor), `core/replacement.py` and `core/waterfall.py` (the gate), `levers.json`, `lever_smoke.json`, `model-specs/swf-redesign.md`, `model-specs/promise-floor.md` (new, before the code), `tests/model/model_v3/` (c = 0 byte-equal; the gate never opens a step the test forbids; the accessor at most the cap), `results/promise-floor/` (new), its workflow. Name the layer, budget and tripwire rows (guru checklist).

## Stages
- S1: the spec note and the accessor; push. S2: the lever and tests (c = 0 equals today, 0 differences); push. S3: the study; dispatch with `[run]`; push. S4: read; report; change report; pull request.

## Acceptance criteria
- c = 0 unchanged (0 differences, tripwire, neutral check against 268c).
- A table for each cell of the smallest holding c over 300 years, with run id, brief and commit, and its cost in years; every residual failure with 310c's severity.
- A statement of which cells no c holds and why.

## Out of scope
Choosing a backstop, changing `o`, the coupled retirement rule (317c), the late-claim floor (316c).

## Progress (code)
- S1 done: model-specs/promise-floor.md (liability, rule, gate reading, study), kernel.refund_cap and refund_claim, test_promise_floor.py (2 tests), budget row. Next: S2 the lever promise_cover and promise_fall, run_lines claim series, replacement gate, tests (c = 0 byte-equal; gate never opens a forbidden step), smoke entry, tripwire levers_sha256. Resume: branch code/313-refund-promise-whole-life.
- S2 done: levers promise_cover (0) and promise_fall (0.3), run_lines claim series (both walks), gate in replacement.after, runner promise() and Ctx.promise, lever_smoke entry, tripwire levers_sha256 re-pinned, budgets raised (runner.py 425, test_promise_floor 110), 7 tests (c = 0 off; gate at the boundary; wait not lost; claim leaves other flows equal). Rough check: --lever promise_cover=0 differs from no lever only in the run/overrides record. Deviation: edits outside Touches in core/revenue.py (claim series) and runner/runner.py (lever plumbing). Next: S3 results/promise-floor/ driver, tables and workflow; dispatch with [run]. Resume: branch code/313-refund-promise-whole-life
- S3 done: results/promise-floor/run.py (310c's cases at 310c's pooled opening reserve read from its tables.md; c = 0, then 2, then 0.5, 1, 1.5 upward when 2 holds; 1,000 paths x 3 seeds, 300 years; seed-major with a 320-minute start guard), tables.py, .github/workflows/promise-floor.yml. Change: the rule gets the liability as the attribute `liab` set in revenue.revenue (the council hook has its own constructor). Study dispatched by the push of this commit ([run]); run id 48044424884 (commit eebc4430): started, not read. Next: S4 read the run (gh run view ID --log, decode_read.py), report in results/promise-floor/report.md, tables.md, change report, pull request. Resume: branch code/313-refund-promise-whole-life

## Implementation notes
Change report
- Task: 313c The refund promise for the whole life of the system: a standing coverage floor
- Files changed: `model/model_v3/core/kernel.py` (`refund_cap`, `refund_claim`: the exact liability accessor); `core/replacement.py` (rule key `cover`, attribute `liab`, the gate); `core/revenue.py` (`claim_phi`: the per-year liability series in both walks; sets `liab`); `runner/runner.py` (`promise()`, `Ctx.promise`, plumbing); `levers.json` (`promise_cover` 0, `promise_fall` 0.3); `lever_smoke.json` (entry); `project/restructure/move-tripwire-baseline.json` (`levers_sha256` re-pinned); `model-specs/promise-floor.md` (new, before the code), `swf-redesign.md`, `architecture.md` (budgets); `tests/model/model_v3/test_promise_floor.py` (new, 7 tests); `results/promise-floor/` (run.py, tables.py, report.md, tables.md, cells.csv); `.github/workflows/promise-floor.yml`.
- What is different now: lever `promise_cover` c (default 0 = off, nothing built, every stored result unchanged) holds back a replacement step unless S + L after it is at least c x the liability, the refund owed if every payer line fell by 30% that year. The study shows no c in {0.5, 1, 1.5, 2} holds anywhere c = 0 fails.
- New or changed interfaces: levers `promise_cover`, `promise_fall` (need `--fund waterfall` with the replacement); `kernel.refund_claim`, `kernel.refund_cap`; `run_lines(claim_phi=)` adds `claim`.
- Acceptance criteria: c = 0 unchanged: rough 2-path run identical in every number, tests green locally, tripwire and neutral check in standard-checks on the PR (see Verification). Table per cell of the smallest holding c: met, as 18 cells hold at c = 0, 54 at no c (`results/promise-floor/tables.md`, run 48044424884, commit eebc4430); cost in years is therefore ~0 where measured (c = 2: +0.02 years on the six's median, +0.1 on the nine's). Every residual failure with 310c severity: met (`tables.md`). Which cells no c holds in and why: met (a run of falls drains a reserve the fund's own targets cap, not a one-year shock; the gate only holds back steps); the backstop measure is a labelled cell, not a recommendation. Partly: c = 0.5, 1, 1.5 were not run where c = 2 failed.
- Deviations from the brief: edits outside Touches in `core/revenue.py` (liability series) and `runner/runner.py` (lever plumbing; line budget 410 to 425); the search runs c = 0 then 2 then upward (time); "refund reserve" read as S + L; the neutral check is the standard-checks one, not an in-study stage; the one-year shock the brief expected is a multi-year run (report).
- Risks / follow-ups: a rule on the liability of several years (or a floor on S* + L* itself) is a rule change, not a value of c: a new brief. The reserve as percent of GDP is not quoted (late years dominated by wealth outgrowing GDP).
- Instruction friction: none
- Verification: study run 48044424884 (commit eebc4430) green and read, artifact sha256 of tables.md f5192276e22e6dacb3187ec3e1c5dd5bb1997736f37ca91ebc2937ea569f70b4; later commits have no effect on the run. Local rough checks: test_promise_floor, test_budget, test_rules, test_fund_switches and replacement, waterfall, revenue, kernel, council tests (203 passed); standard-checks run 48148786476 (workflow_dispatch on the branch, incl. tripwire and neutral check) success; main merged in (commit 9a1ca6f9: conflicts in lever_smoke, levers, replacement, runner, architecture, tripwire resolved; `levers_sha256` recomputed cc54de2e; runner.py budget 460), 236 related tests green locally, standard-checks run 48153554898 on the merged branch success. The study was not rerun: main's merged levers default off, so its numbers are unchanged.
- Overview sections likely needing an update: the refund promise (310c, 313c: the floor does not hold; the failure is a multi-year drawdown); the lever list.
- Commit / branch: code/313-refund-promise-whole-life, PR 104.

## Progress (final)
State: done, waiting for standard-checks. Main merged in twice (312c, 315c, 317c, 321c, 333c, 334c in; DEFAULT holds carry, spend, elast, elast_ramp and cover; levers and smoke rows are the union; runner.py budget 460 at 457 lines; totals 8,320 code, 6,186 tests). Tripwire: `move_tripwire.py` prints PASS with `levers_sha256` cc54de2e (levers.json unchanged by main since the last pin). Local: test_budget, test_rules, test_replacement, test_effects*, test_promise_floor, 65 passed. Standard-checks dispatched on the branch (run 48157893584), not read. Not waiting on CI; the guru merges and retires on green.
