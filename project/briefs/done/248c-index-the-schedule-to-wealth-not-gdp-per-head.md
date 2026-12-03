# 248: Does the schedule's index explain the falling rate? Test other indexations of the wealth thresholds

- **Status:** done; retired 2026-12-03 (only fixed real pounds (no indexation) keeps the rate up; wealth-linked indexes are worse for receipts; merged to main)
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 235c (retired)
- **Read:** `results/rate-trace/report.md` sections 1 and 2 (the factor table, the rate function, W/(il W_min), the rate effect and weight effect); `model/model_v3/core/schedule.py`; `model/model_v3/core/revenue.py` lines 228, 246, 283 (`il` is the GDP-per-head index, `rate1 = rate_fn(W1 / il)`); `model-specs/` the schedule and threshold rows

## Goal
235c found the weighted rate on gains falls 21.9% to 10.5% because the schedule reads wealth over a GDP-per-head index and the top lines grow more slowly than that index, so they slide down the marginal-rate schedule (lines above about 3m pounds go from 24% of payer wealth to nil). The author wants this investigated. Test what each way of indexing the thresholds does to receipts and who pays, as a sensitivity, not a recommendation.

## Design
Study driver pattern as 229c, 235c and 238c: a driver in `results/<folder>/` that wraps or subclasses the existing hooks and restores them; **nothing under `model/` changes**. Base point: household arm, `median_mid`, the 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, E0, x of 1, 2, 3, 5, 10%; the no-change point must equal 217c (a count of differences, expected 0). Reuse 233c series and 240c measures (P14a to P14d) for the report. One seed and 200 paths are directional only; say so.
Index cases for `il` (the argument is W / (il W_min)): (a) GDP per head (now); (b) **mean wealth per adult** on the path (thresholds move with wealth, so a line's rank, not its growth against GDP, sets the rate); (c) **median wealth per adult**; (d) **no indexation** (fixed real pounds; bracket creep: the rate rises as wealth grows); (e) **prices only** (a constant real index, as (d), shown to isolate GDP growth from price growth if the arm uses nominal terms; say if (d) and (e) are the same here); (f) GDP per head times the path's wealth-over-GDP drift (an index that tracks wealth when wealth outgrows GDP; equal to (a) while wealth over GDP is flat). Implement through the driver (override the `il` the rate function reads; `model/` unchanged). For each case and x of 5% and 1%: the factor table by decade (F1 to F4), the rate distribution table at years 1, 10, 30, 60, 100 (as 235c), wealth by bracket and payers by decade, M1a, receipts, D, net M1, L (median, p10, p90, share at zero), the 75% boundary, and political success at x 1, 2, 3, 5, 10. Report the consequence for who pays: for each case the average rate on gains by wealth band at years 1 and 100 and the share of the wealth tax paid by the top 1% and top 10% of payer wealth (distribution only as a descriptive table; the burden outputs M2 are not run).
Say plainly: which index holds the rate near its year-1 level; what each does to L; and which cases make the tax fall on a different group than the author intends (stated in the design papers: say what you read, not what you think).

## Touches
`results/index-sensitivity/` (driver, report, csv). Nothing under `model/`.

## Acceptance criteria
- Case (a) equals 217c (0 differences).
- The rate path, M1a, L and boundary per case; the distribution table for who pays.
- A plain statement of which index keeps receipts from falling against GDP and at what distributional cost.

## Checks to run
`tests/project`; the equality check.

## Out of scope
Recommending an index; changing the register or the schedule; the burden outputs.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** driver, six cases x x 1..10, tables, report, brief-suggestions entry
- **Next:** merge when `fast` passes
- **Decisions:** (f) read one-sided; walk forced to batched for the live index; (e) equals (d)
- **Gotchas:** saved series are stale on main after 241c (report section 7)
- **Resume:** branch brief/248-index-sensitivity
- **Not run:** rough, model suites (nothing under model/)
- **State:** done, merging
<!-- progress:end -->

### Change report
- Task: 248c, does the schedule's index explain the falling rate (six threshold indexes)
- Files changed: `results/index-sensitivity/` (index_sens.py driver, tables.py, report.md, CSVs, results.json); `project/brief-suggestions.md` (stale saved series); this brief
- What is different now: a study of the threshold index; nothing under `model/`
- New or changed interfaces: none
- Acceptance criteria: (a) equals 217c: 0 of 96 fields differ at the pre-241c commit, 20 of 48 differ on current main (cause 241c, aa8458a); rate path, M1a, L, boundary per case and who-pays table: met (report 1 to 5); plain statement: met. Only no indexation (d) keeps M1a from falling (4.11 to 4.41% of GDP against 3.93 to 2.37% under GDP per head); its cost is payers doubling from 26.05m to 52.0m and middle-band rates 3 to 4 times higher. Wealth indexes (b, c, f) do worse than GDP per head. Boundary at 75%: a 2.24, b 2.30, c 2.17, d 2.56, f 2.23.
- Deviations from the brief: equality expected 0 on main, got 20 of 48 (stale saved series); (f) read one-sided
- Risks / follow-ups: regenerate the saved series (brief-suggestions entry); one seed, 200 paths
- Instruction friction: none
- Verification: equality check run (above); tests/project and doc checks run before the push; rough and model suites not run (no change under model/)
- Overview sections likely needing an update: none
- Commit / branch: brief/248-index-sensitivity; brief 248 merged, ready to retire (once `fast` passes)
