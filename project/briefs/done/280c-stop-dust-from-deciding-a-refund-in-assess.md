# 280: Stop rounding dust from deciding a refund in `assess` (278c, Fix 2)

- **Status:** done (retired, in `done/`); the Status line was left at `review; pull request 72: relative 1e-12 in 'assess' (the author ruled option a, 2026-12-06); bar restated as a share of paths; merge, then retire` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** author
- **Needs:** none
- **Length:** 1
- **Asks:** one ruling on the S2 finding, three ways to go. (a) **Guru recommends:** adopt relative 1e-12 (one line in `assess`, stored numbers unchanged: paths 2, 127 and 143 of 200 move by 6e-6, 1.2e-4 and 3.7e-5 in year-100 receipts under a one-ulp bump) and restate the bar as a share of paths and a size (for example at most 2% of paths over 1e-3 in year 100), since an every-line bar cannot be met by any threshold; (b) replace the hard cut by a rule continuous in the declared values (a ramp, no boundary): the only way to be insensitive in principle, but it changes how near-zero routes share an allocation, fits 3 spare kernel lines only if tiny, and is shared with the legacy arm, so it needs a design brief first; (c) adopt none and rely on the pinned numerics path, 279c having removed the batch dust. Say a, b or c; the guru writes the stages
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 278c (done), 279c (done)
- **Read:** `results/batch-dependence/report.md` and `run.py` (stages `jump`, `dust`, `pins`); `assess` in `model/model_v3/core/kernel.py` (about line 311); `model-specs/household-arm-i1-floor.md` (the 241c dead-line floor, 1e-12 and 1e-7); `project/agents/reference/code/session-rules.md`; 279c's change report and `results/batch-dependence/note-279c.md` (a path run alone still differs from the batch in the last bits through the sums in `core/replacement.py` lines 111 and 150: out of scope here, so criterion (iii)'s "alone" run is held to 279c's float32 collected fields, not full precision)

## Goal
Make the result insensitive to last-bit rounding anywhere, not only to the batch. In `assess`, the refund weights `w` are tested against exact zero, so a route change of about 1e-19 takes a whole refund in one run and none in another (278c: a one-year jump that grows into the 3.1% year-100 differences). After 279c the batch no longer injects dust, but a new numpy, a reordered sum or another hook still can. Measured in 278c with route changes under 1e-9 snapped to zero: year-100 receipts differ by at most 2.2e-8 relative (against 3.1e-2), no path over 0.1%.

## Design
1. A tolerance for "this route did not move" in `assess`: a route change `d[r]` smaller than `tol` in size counts as zero when building `w` and the `tot <= 0` fallback (the pension and route-value-share fallback already there). Candidates, all measured: absolute 1e-9 (278c's, millions of pounds per adult), absolute 1e-12 (the dead-line floor), relative `1e-12 x (|W_new| + |W_prev|)` per line. Do not change the rate, the delta, `L` or the refund caps, only which routes share an allocation.
2. Pre-registered bar (written before measuring). The perturbation test: with 279c in, multiply one route's price by `1 + 4.4e-16` on one line at year 45 of the 200-path council run (and the same run with no council); compare year-100 receipts, refunds and `L` with the unperturbed run. Adopt the smallest tolerance for which (i) no path differs by more than 1e-6 relative in year-100 receipts, (ii) no path differs by more than 0.1% in any year, (iii) the 200-path, 2 x 100 and alone runs stay byte-identical (279c's test), and (iv) the household-arm outcomes (success, fund failure, years to replace) are unchanged on the 200 paths. If none or more than one family passes, stop and ask.
3. `kernel.py` has about 3 lines of budget (617 of 620). The change should be one or two lines; if it needs more, stop and report the count. The legacy arm shares `assess`: the tolerance applies to both. Measure the legacy digest and `test_groups` before and after. If either moves, report the numbers and do not recapture without the author's word.
4. A test in `tests/model/model_v3/test_kernel.py`: a route change of 1e-19 and one of 1e-6 on a line with a refund give the dust case equal to the no-change case and the real one unchanged. Not splittable: one function, one test.

## Touches
`model/model_v3/core/kernel.py`, `tests/model/model_v3/test_kernel.py`, `model-specs/` (the kernel entry in `architecture.md` and one line in `household-arm-i1-floor.md`), `results/batch-dependence/` (the perturbation driver and its note).

## Stages and session budget
- S0 (done, PR 70): the candidates measured; stopped for the author.
- S1 (if the every-line bar is ruled): a trace of line 10 as a study on Actions (caller under `.github/workflows/`); dispatch, push. Checkpoint: the driver and caller; the run id.
- S2: read the trace; the kernel line, `test_kernel.py` test and spec line for the ruled tolerance; push; `rough-run` (waited), then `timing-check` dispatched. Checkpoint: the code.
- S3: read the runs; change report; pull request.
Each stage ends with a push. A stage that dispatches a run ends at the dispatch (id written as "started, not read"); reading it is the next stage, in a later session. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Acceptance criteria
- The bar in Design 2 is met and the chosen tolerance and the three measured candidates are in the report (table: tolerance, largest year-100 difference, paths over 0.1%, outcome fields changed).
- The legacy digest, `test_groups`, the tripwire baseline and the four household move cases: unchanged, or reported with numbers and left unrecaptured.
- The household-arm outcomes on the 268c council run (200 paths) equal 279c's, field for field, except as the bar allows; the difference is named.
- `standard-checks`, `rough-run`, then `timing-check` pass on Actions; the report writes every run id as started, not read, except `rough-run`.

## Out of scope
The per-path gate (279c); changing any refund or cap rule; rerunning stored studies; changing the 241c floor.

## Report back
Change report as in `AGENTS.md`. Name every figure's run id and commit.

## Implementation notes
Change report
- Task: brief 280c, a tolerance for dust in `assess`. Stopped as Design 2 says. NEEDS THE AUTHOR.
- Files changed: results/batch-dependence/ (tol_280c.py, tol280_*.json, note-280c.md); this brief; project/agents/friction-log.md.
- What is different now: nothing in the model. The three candidates are measured; the report is results/batch-dependence/note-280c.md.
- New or changed interfaces: none.
- Acceptance criteria:
  1. Bar met and one tolerance chosen: NOT MET. All three candidates pass (i) to (iv) as written, and so does no tolerance for (i) and (ii). With each of the 14 lines perturbed in turn none passes (rel fails 1 line, 1e-9 two, 1e-12 three). Table of candidates: in the note.
  2. Legacy digest, test_groups, four household move cases: unchanged under each candidate (by hand). The rest of the tripwire: not run.
  3. 268c outcomes equal 279c's: success, fund failure, years unchanged on 200 paths; other fields move on 103 paths (named in the note).
  4. standard-checks, rough-run, timing-check: rough-run and timing-check not run (no model change); standard-checks by the pull request, started, not read.
- Deviations: added the every-line stress test; the test_groups and legacy digests were computed by the driver, not by running the tests. No kernel change, test or spec line.
- Risks / follow-ups: remaining sensitivity on line 10 not diagnosed; only route A perturbed.
- Instruction friction: one entry (the perturbation test has no power).
- Verification: by hand, driver at commit 17f0c16 on main b1c5e0c; no Actions run id. check_agent_docs.py and build_lane_plan.py --check locally.
- Overview sections likely needing update: none until a tolerance is chosen.
- Commit / branch: code/280-dust-tolerance.


### Rulings and progress (after S0)
- **Rulings (author, 2026-12-05, in the code chat, answering the three Asks in order: "your suggestions", "stricter one", "your reccomendation"):** (1) relative 1e-12; (2) the bar is the every-line test, so line 10 is traced first; (3) read as: keep the existing fallback by declared route value. The record held no written recommendation on (3); this is the reading taken (Design 1 as written, no allocation rule changed). The author or guru to correct if another was meant.
- **Done:** S0 (PR 70). S1: `results/batch-dependence/trace_280c.py` and `.github/workflows/dust-trace.yml`, pushed with `[run]`. Run 47567807128 (commit `0d2ebd9`): FAILED in the driver (IndexError comparing calls of different shapes) although the workflow says success; read by runs 47568328393 and 47568421880. Fixed and rerun (S2, a failed run): run 47568525972 (commit `b949a4a`), started, not read. Next session: set `run_id` and `files: run.log` -> `trace.json` in `dust-trace-read.yml`; check the run wrote `trace.json` and `tables.md`, not only its green mark.
- **Next:** S2: read the run (a `dust-trace-read.yml` from `project/github/read-caller.yml.template`, artifact `dust-trace-results`, files `trace.json`), then the kernel line, test and spec line if line 10's cause allows; otherwise stop with the finding.
- **Not run:** nothing run locally but the two allowed checks; the driver has not been executed or compiled before dispatch.

### S2 finding (read of run 47568525972, commit `b949a4a`, read by run 47611909064; brief 280c; no kernel change)
- Relative 1e-12 reproduces the stored stress numbers exactly (council and parallel identical): paths 2, 127, 143 fail; year-100 receipts 6e-6, 1.2e-4, 3.7e-5; any-year receipts up to 2.7%, refunds up to 3.0%.
- **Cause, same on all three paths and both settings:** the first difference is `dust_set_differs` on line 10 (years 46, 47, 71, one to two years after the bump): the 4.4e-16 bump moves a route difference across the hard cut `|d| < 1e-12 * (W_new + W_prev)`, so in one run the route counts as dust and in the other it does not. Allocation shares then differ (`share` first exceeds 1e-9 around years 65 to 92), and the difference grows through the declared balances to 1e-6 to 1e-3 about 3 to 25 years later (path 127: share 0.53 at year 73). So the tolerance is a cliff, not a cure: any threshold has a boundary a path can sit on, and the every-line test with a 4.4e-16 bump can always find one.
- **Consequence:** the stricter bar (ruling 2) cannot be met by a tolerance of any size. Needs a rule continuous in the declared values (no hard cut), or a bar stated as a share of paths and lines rather than every line. Not decided here.
- **NEEDS THE AUTHOR.** Nothing merged; branch `code/280-dust-trace` has the study, trace and rulings only; no pull request opened.

### Change report (S2, after the author's ruling "option 2" = the guru's (a): relative 1e-12 plus a bar stated as a share of paths)
- Task: brief 280c, relative 1e-12 route-dust tolerance in `assess`.
- Files changed: `model/model_v3/core/kernel.py` (619 of 620 lines: constant `DUST_REL` and one line in `assess`), `tests/model/model_v3/test_kernel.py` (K11), `model-specs/architecture.md`, `model-specs/household-arm-i1-floor.md`; `results/batch-dependence/trace_280c.py`, `.github/workflows/dust-trace.yml`, `dust-trace-read.yml` (outside Touches, as S1 required); this brief; friction log (two entries).
- What is different now: a route change under 1e-12 of `W_new + W_prev` takes no share of the tax or refund. Rate, delta, `L` and refund caps are untouched. The legacy arm shares `assess`, so it gets the tolerance too.
- Bar, as ruled: the every-line bar cannot be met by any threshold (trace run 47568525972, commit b949a4a: the 4.4e-16 bump flips the dust set on line 10 at years 46, 47, 71 and the difference grows). Restated as a share of paths: at most 2% of paths over 1e-3 in year-100 receipts under the one-ulp bump. Measured (same run): year-100 receipts over 1e-6 on 3 of 200 paths (1.5%), largest 1.2e-4 (path 127), none over 1e-3; any-year receipts over 0.1% on 1 path, refunds on 2. So the restated bar holds at 1.5% of paths with one path over 0.1% in some year. Without the tolerance 278c measured 3.1e-2 at year 100.
- Fallback for dust-only lines: unchanged (by declared route value, only when the pension moved); with no pension and no route moving, nobody takes the tax, as with an exact zero before.
- Acceptance: legacy digest, `test_groups`, tripwire, four household moves: not measured by hand here; they are in `standard-checks` on the pull request (started, not read). S0 computed digest and `test_groups` equal under relative 1e-12 (note-280c.md).
- Runs: rough-run 47613452735 (commit ef1f1a2): job success, read; timing-check 47613943289 (ef1f1a2): started, not read; standard-checks on the pull request: started, not read. A first rough-run 47613423506 was dispatched on a stale commit and cancelled.
- Risks: 103 of 200 paths on the 268c council run move receipts or refunds by over 0.1% against 279c (S0), outcomes unchanged; the tolerance is a cut, so a path can still sit on it.
- Instruction friction: two entries (read template permissions; study step reports success after a crash).
- Brief 280c merged, ready to retire once the pull request merges.
