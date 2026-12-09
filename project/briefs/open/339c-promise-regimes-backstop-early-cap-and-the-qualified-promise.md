# 339: Promise regimes: a government backstop, an early refund cap and the qualified promise

- **Status:** review (the study is read; the report awaits the author, who frames the choice among the three)
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none; the author frames the choice after seeing the three
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** 313c (done), 309c, 310c, 304c
- **Read:** `results/promise-floor/report.md` (313c: Answer, Why no c holds, Not measured); `model-specs/promise-floor.md`; `model-specs/cost-of-stopping.md`; `model/model_v3/core/waterfall.py`; `model/model_v3/core/kernel.py` (`refund_claim`); `project/decisions.md` (the 2026-12-08 ruling on three regimes)

## Goal
313c found that no coverage floor `promise_cover` c in {0.5 to 2} holds the refund promise in the 54 of 72 cells where today's rule fails: 15% of paths in (a) (peak unpaid refund 2.2 to 6.0% of GDP at the median, up to 65.5% at the worst path, runs up to 25 years) and 0.1% in (b). The failure is a run of falls that drains L step by step, not a one-year shortfall; the gate only holds back steps. The author ruled (2026-12-08) that 288c reports three labelled regimes. This brief builds the two that do not exist and measures all three.

## Design
Lever `promise_regime`: `rule` (default; today's rule, byte for byte), `backstop` or `capped`.
1. **`rule`: the strongest feasible standing rule.** Add the one test 313c left open: a multi-year liability, the reserve against the sum of the next k years' reference falls, k in {1, 3, 5}, as a floor on the replacement gate (a rule change, flagged as such). Report whether it holds where c did not.
2. **`backstop`: an explicit government line.** The government pays any refund the fund cannot (after S then L), up to a ceiling b % of GDP a year (b in {1, 2, 5, unlimited}); what it pays is a claim on the fund repaid from later fund receipts when the fund is above S* plus L* (never from the refund budget). Report the government's peak and cumulative draw (% of GDP and years), the draw by year, and whether the promise then holds in every path.
3. **`capped`: the qualified promise.** A refund is paid in full up to a cap of q times the year's levy receipts, or a share of the claim (q in {0.5, 1, 2}); the unpaid part is deferred and paid later without interest or lost (two sub-cases, labelled). The promise is explicitly qualified. Report the share of refund claims paid, the deferral length, and what a household would see.
Run on 313c's cells: both situations, the fixed path, the two extreme descending paths of 299c, levy N 1, 2, 3 and the constant, crashes A1 to A4 on the fixed path; 1,000 paths by three seeds, 300 years. Say plainly what each regime costs the fund, the government and households, and which promise each one is.

## Stages
- S1: the lever, the three regimes in the waterfall and kernel claim, invariants (the books balance; the backstop never exceeds its ceiling; a cap never pays more than the claim), tests, smoke rows
- S2: the study at 313c's cells and the report
- S3: the change report, the register row, the 288c description of the three regimes

## Touches
`model/model_v3/core/waterfall.py`, `core/kernel.py`, `core/replacement.py`, `levers.json`, `lever_smoke.json`, `tests/model/model_v3/`, `model-specs/promise-regimes.md`, `results/promise-regimes/`.

## Acceptance criteria
- `rule` with k = 1 is today's rule byte for byte; the tripwire holds.
- Under `backstop` with an unlimited ceiling, no refund is ever unpaid in any path; the draw is reported.
- Under `capped`, paid plus deferred plus lost equals the claim in every path.
- The report gives all three regimes side by side per cell.

## Checks to run
The model test suite, `tests/project`, the tripwire, the lever smoke.

## Out of scope
Any default change; the headline run; the late-claim floor (316c, parked).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 code, tests, smoke rows, spec; S2 driver, tables, workflow; first study run 48239760834 (commit c3c27a3) failed after 2 h 39 min: the backstop refused the council's `cap` false and `p.map` lost the finished jobs (76 done). Fixed (backstop works with cap false; rows written as they finish; one failing point is recorded, not fatal; tier 1 and tier 2 points sized to 6 h at about 51 s a point per worker). standard-checks 48253799518 and timing-check 48253790915 green on 6d89d5b. Rerun below; change report below. Rerun 48284502754 (commit f1056d9) finished: 216 jobs, 0 skipped, 0 errors. Its tables step failed with KeyError 'p90' (severity dicts have none); fixed in tables.py. Report written.
- **Next:** NEEDS THE AUTHOR: frame the choice among the three (report.md). Guru files: register row (`model-specs/lever-register.md`), the 288c description.
- **Decisions:** multi-year rule = forward sum of the walk's claim (foresight, labelled); backstop repaid from the surplus above S* + L*, net of it for the cuts; capped has levy and share forms, deferred or lost; backstop and multi-year points are skipped in a (cell, seed) where today's rule holds.
- **Gotchas:** runner `_core_pass` passed a fresh `fs.kw(ctx)` to revenue, which dropped 313c's cover from the runner path (the 313c study used its own call); now `kw`. Tests run on Actions only. `levers_sha256` re-pinned (ed832e00).
- **Resume:** `git log origin/main..HEAD`; read run 48284502754 and the PR's `standard-checks`.
- **Not run:** every test (Actions only); standard-checks on the PR after the last pushes not read; `tables.py` was run locally on the sha256-verified `runs.jsonl` (read.yml run 48381853531), not on Actions, because the Actions tables step failed (KeyError p90, fixed).
- **State:** study read (run 48284502754, commit f1056d9, 216 jobs, 0 errors); report, tables, meta.json and the cap-false backstop fix on branch code/339-promise-regimes-study (new PR: PR 109 merged before the study); PR open
<!-- progress:end -->

### Change report
```
Change report
- Task: brief 339c: promise regimes (rule with a multi-year floor, backstop, capped promise), S1 to S3 except the report and register row
- Files changed: model/model_v3/core/waterfall.py (regime, attach, backstop and capped steps, records only with a regime); core/replacement.py (k, ahead); core/revenue.py (liability read through ahead, levy handed to the regime); runner/runner.py (Ctx.regime, promise_k, attach; the revenue call now takes the cover-carrying `kw`); levers.json (promise_k, promise_regime, promise_ceiling, promise_q, promise_cap_form, promise_defer, note); lever_smoke.json (4 rows); tests/model/model_v3/test_promise_regimes.py; model-specs/promise-regimes.md; results/promise-regimes/{run.py,tables.py}; .github/workflows/promise-regimes.yml; project/restructure/move-tripwire-baseline.json (levers_sha256 only)
- What is different now: three labelled promise regimes exist as levers, off by default; the study measures them on 313c's 72 cells
- New or changed interfaces: --lever promise_regime=rule|backstop|capped, promise_ceiling, promise_q, promise_cap_form, promise_defer, promise_k; waterfall result keys gov_draw, gov_debt, gov_repaid, claim_paid, deferred, claim_lost (only with a regime)
- Acceptance criteria: rule k = 1 byte for byte: by construction (ahead returns its input at k = 1, no new key without a regime; test R2), not yet run; tripwire: levers_sha256 re-pinned, not run; backstop unlimited leaves no refund unpaid: test R3, the study reads it per cell, not read; paid + deferred + lost = claim: test R5, not run; three regimes side by side per cell: tables.md section 1, not read
- Deviations from the brief: project/restructure/move-tripwire-baseline.json edited (a new lever changes levers_sha256; not in Touches); .github/workflows/promise-regimes.yml added (the study workflow); register row (model-specs/lever-register.md) and the 288c description left to the guru (outside Touches); the study runs 12 points per (cell, seed), skipping the multi-year and backstop points where today's rule holds
- Risks / follow-ups: nothing was run locally (AGENTS Tests); the study may hit its 320 minute guard (seed-major, so whole seeds are kept); the multi-year rule has foresight; a capped refund inside the cap can still fail if S and L cannot pay it; runner.py is at its 460 budget (459) The capped cap q x levy binds in every path and is zero in loss years (likely, not verified); tier 2 is seed 1 only; the choice among the three is the author's (NEEDS THE AUTHOR).
- Instruction friction: none
- Verification: local: check_agent_docs and build_lane_plan --check pass; py_compile of every changed file. standard-checks 48253799518 and timing-check 48253790915 (commit 6d89d5b, after renaming the spec key k to ahead, which the country-pack unit rule had flagged in 48239850224 and 48239856382): green. Study run 48239760834 (commit c3c27a3) FAILED after 2 h 39 min: the backstop refused cap false and the pool lost the finished jobs; rerun for a failed run: run 48284502754 (commit f1056d9): started, not read. standard-checks on f1056d9: started, not read. standard-checks on the pull request: started by the PR, not read. Not run: model suite, tests/project, tripwire, lever smoke (they are in standard-checks) Rerun 48284502754 green on 216 jobs; tables regenerated locally from the read.yml copy (run 48381853531).
- Overview sections likely needing an update: promise and refund-guarantee sections; the lever list
- Commit / branch: code/339-promise-regimes-study (PR 109 merged the code at 6d89d5b; this branch carries the study files and the cap-false backstop fix, re-applied on main's waterfall with 336c's cap and 338c)
```
