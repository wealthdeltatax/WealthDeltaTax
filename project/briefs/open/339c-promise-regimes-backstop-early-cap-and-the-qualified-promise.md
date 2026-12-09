# 339: Promise regimes: a government backstop, an early refund cap and the qualified promise

- **Status:** ready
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
- **Done:** S1 code: `waterfall.regime/attach` + backstop and capped steps, `replacement.ahead` + `k`, runner lever reads, levers.json, 4 smoke rows, tests/model/model_v3/test_promise_regimes.py, spec model-specs/promise-regimes.md, levers_sha256 re-pinned.
- **Next:** S2 driver results/promise-regimes/run.py + tables.py + workflow promise-regimes.yml; S3 report, change report.
- **Decisions:** multi-year rule = forward sum of the walk's claim (foresight, labelled); backstop repaid from surplus above S*+L*; capped has levy and share forms, deferred or lost.
- **Gotchas:** runner `_core_pass` passed a fresh `fs.kw(ctx)` to revenue, dropping 313c's cover; now `kw`. Tests run on Actions only.
- **Resume:** `git log origin/main..HEAD`; continue from Next.
- **Not run:** all tests and the study (Actions only).
- **State:** S1 in progress
<!-- progress:end -->
