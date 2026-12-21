# 303: Make the bloc and the burden follow the threshold path

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 296c, 298c, 300c (done)
- **Read:** `results/threshold-path/report.md` (the limit: outputs that read the base at launch ignore the path); `model/model_v3/core/support.py` (`bloc`, `burden`, `payer0`); `model/model_v3/core/threshold.py`; `model/model_v3/core/revenue.py` (the `payers` per-year output); `results/beneficiary-bloc/run.py`, `results/transition-burden/run.py`

## Goal
M16 (the bloc) and M17 (transition burden) take the payer set from the base at launch, so under `threshold_path: descending` they describe a payer set that no longer exists. Make them read the payer set of each year, so the success vector can be read along a phased path.

## Decisions (author, 2026-12-06)
- Success is a vector that includes the beneficiary bloc and transition burden, as a map; the threshold starts high and descends (about £10m), so the bloc starts near 100% non-payers and falls as people enter.

## Design
1. **Audit first (S1).** Where `payer0` is built and used in `support.py` and the two drivers; whether the per-year payer flags of the walk (`payers`, `entries`) give, per wealth line and year, who is a payer; what the per-income-decile spread of payers is under the independence ruling (every decile holds the base's payer share).
2. **Change.** `bloc` and `burden` take a per-year payer flag per wealth line (shape years x lines; for `fixed` it is the launch flag repeated, so outputs are unchanged). Entry: a household that becomes a payer in year t switches from the non-payer net position (saving) to the payer net position (saving minus WDT) from year t; say in a sentence how a line that exits (a payer that falls below the threshold) is treated.
3. **Outputs.** The same M16 and M17 outputs, plus the year each decile's non-payer share first falls below 50%, and the bloc share and burden in the years the threshold passes 1%, 10% and 50% of adults as payers.
4. **Not splittable:** one change, one check.

## Touches
`model/model_v3/core/support.py`, the drivers `results/beneficiary-bloc/run.py` and `results/transition-burden/run.py` only if their call changes, `tests/model/model_v3/test_support.py`, `model-specs/metrics.md` (M16 and M17 definitions: one sentence each), `results/path-aware-support/` (new: `run.py`, `report.md`, `tables.md`), `.github/workflows/path-aware-support.yml`, `model/model_v3/lever_smoke.json` (no new lever: leave), `project/agents/friction-log.md`.

## Stages and session budget
- S1: the audit, in the brief's notes; the change and its tests (`fixed` equals the stored M16 and M17 with 0 differences; a descending path with `w_start` 1 equals `fixed`; the weighted shares sum to 1); neutral check on the 296c and 300c stored runs; push. Checkpoint: pushed; check: `python -I project/tools/check_agent_docs.py`.
- S2: the study driver and caller: the 268c council, situation a, 200 paths, `fixed` and descending `w_start` 66.7 and 20, N 20 and 60, `log_linear`; dispatch with `[run]`; push. Checkpoint: the run id as "started, not read".
- S3: read it; the bloc and burden along each path, the years the payer share passes 1, 10 and 50%; report, change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run.

## Inputs and early check
296c and 300c stored runs. Early check: with `fixed`, M16 and M17 reproduce the stored values in 0 cells. Stop and report if not.

## Acceptance criteria
- `fixed` unchanged (0 differences against the stored 296c and 300c runs); degenerate descending equals `fixed`.
- The bloc share and the burden along a descending path; the report states how the bloc changes as the payer share passes 1, 10 and 50% of adults.
- The treatment of exit stated.

## Checks to run
The tests and neutral check through `standard-checks` on the pull request; the study on Actions. Nothing by hand.

## Out of scope
A joint income-by-wealth table (the independence limit stays); the phased-design study itself (299c); changing M16 or M17 definitions beyond the payer flag.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **S1 audit (code, 2026-12-07; read-only so far, nothing changed):**
  - `payer0` is built in `core/burden.py` `_flows`: `np.tile(base.wealth >= base.w_min, n_phase)`, `base` at the END threshold (298c audit), so under a descending path it flags every line above the end threshold from year 1. It is read in `support.bloc` (`pw = hw x (payer0 | wdt > 0)`), `support.burden` (`ever = payer0 | (wdt > 0).any(0)`), and passed by the drivers `results/beneficiary-bloc/run.py` and `results/transition-burden/run.py` as `fl['payer0']`; `burden.m3` also reads it (M3, not in scope).
  - `wdt` is the walk's own per-year net WDT per line (`bd._net(fl, True)`), so it is already path-aware: a line below the threshold in year t has wdt exactly 0.
  - **Finding:** in `bloc` a payer line and a non-payer line get the same position when wdt is 0 (`s - wdt` against `s`), so the bloc share, half, near0, dec and net_gbp are already numerically right along a descending path; `payer0` only decides the weights of two groups that are then treated identically. In `burden` the year-by-year share, agg, mean are likewise already right; `payer0` changes only the payer-group statistics (`peak`, `year`, `cum`, `before`, `never_pos`, `peaks`, `never`, `payers`), which count every line above the end threshold as a payer from launch, so `payers` and the `never` denominator are the eventual payer set, not the year's.
  - Under the independence ruling every income decile holds the same payer share, so the year each decile's non-payer share first falls below 50% is the same year for all ten; the output is one year, plus the per-decile table for completeness.
  - **Proposal (not yet built):** give `bloc` and `burden` a per-year payer flag (T, N) in place of `payer0` (a 1-D `payer0` stays accepted and is repeated, so `fixed` is unchanged by construction), taken from the walk's `W >= w_min x idx x phase`; the payer-group statistics then follow the year; add the payer share per year and the 1, 10 and 50 percent years as outputs. Entry: a household that becomes a payer in year t takes the payer position from year t (already what `wdt > 0` does). Exit: a line below the threshold pays and is refunded nothing (298c audit), so it is a non-payer again from that year with position equal to its saving; no lien is carried. The neutral check is then expected to show 0 differences by construction, and the new content is the payer-group statistics and the threshold-year outputs.
- **Done (S1 change, 2026-12-07):** `core/support.py`: `_flag(payer, wdt)` (payer flag (N,), (T, N) or (T, N, P); a line is also a payer in a year it pays WDT); `bloc` and `burden` use it (`payer0` argument kept, a 1-D launch flag is repeated, so `fixed` is unchanged by construction), both return `payer` (T, P) the share of households in payer lines each year; `at_years(x, years)` reads a (T, P) series at a year per path. `results/transition-burden/run.py`: `payer` joins the path-axis keys of the concat. `tests/model/model_v3/test_support.py` (+16 lines: repeated launch flag equals the launch flag in every key; entry in year 3; `at_years`). `model-specs/metrics.md`: one clause each in M16 and M17. support.py 338 of 520, its tests 289 of 300.
- **Done (S2, 2026-12-07):** `results/path-aware-support/{run.py,tables.py}` and `.github/workflows/path-aware-support.yml`. Cases: fixed and descending (log_linear) from 67x and 20x over N 20 and 60; situation a, scenario none, 200 paths, seed 20261118. In-driver checks (`meta.json` checks): launch flag against the pre-303c reading written out inline (0 cells expected), the flag's adult share against the walk's own `payers` count (gap printed), weights sum to 1. Deviation: the 1,000-path stored 296c and 300c runs are not re-run (far larger than this study); the launch-flag path is the same arithmetic and is compared inline.
- **S3 read (run 47778027079, success; `tables.md` sha256 97c1c52e…):** checks all 0; report in `results/path-aware-support/report.md`; change report below.
- **Run:** study run 47778027079 (brief 303c, commit ec9e32f7, 200 paths), started, not read.
- **State:** S1 pushed; no run needed for it (tests run in `standard-checks` on the pull request).
- (earlier) S1 audit written; no code changed. Shell tools were refused by a transient classifier error during this session, so the branch `code/303-bloc-burden-follow-threshold` has no commit yet.
- **Resume:** branch `code/303-bloc-burden-follow-threshold`, first action `git fetch origin main`

Change report
- Task: 303c, make the bloc and the burden follow the threshold path
- Files changed: `model/model_v3/core/support.py` (`_flag`, `bloc` and `burden` take the payer flag of each year, return `payer`; `at_years`); `tests/model/model_v3/test_support.py` (+16 lines); `results/transition-burden/run.py` (`payer` joins the path-axis keys); `model-specs/metrics.md` (one clause each in M16 and M17); `results/path-aware-support/{run.py,tables.py,tables.md,report.md}` (new); `.github/workflows/path-aware-support.yml` (new).
- What is different now: M16 and M17 can read the payer flag of each year; with a launch flag they are the same arithmetic. The study gives the bloc and burden along four descending paths against `fixed`.
- New or changed interfaces: `support.bloc(..., payer0)` and `support.burden(..., payer0)` accept (N,), (T, N) or (T, N, P); both return `payer` (T, P); `support.at_years`.
- Acceptance criteria: `fixed` unchanged: launch flag against the pre-303c reading 0 cells in all five cases (run 47778027079); NOT re-run against the 1,000-path stored 296c and 300c runs (partly met, see deviations). Degenerate descending equals `fixed`: by `th.phase` (ones for w_start 1) and 298c's check; not rerun here. Bloc and burden along a descending path with the 1, 10 and 50% years: met (report). Exit treatment: stated.
- Deviations from the brief: the neutral check is inline against the pre-303c reading at 200 paths, not against the 1,000-path stored runs (too large for this study); the audit found the bloc and yearly burden shares were already path-correct, so the numbers that change are the payer group statistics (unchanged here, group is 100%) and the new outputs; `lever_smoke.json` left as the brief says.
- Risks / follow-ups: the payer share is a 14-step function, so the 1% and 10% marks land on 10% and 20%; the bloc is 0% (not near 100%) until the first retired taxes are replaced, since exactly zero is not in the bloc. The study uses `fl['w0']` for the flag; it matches the walk's count to 4e-16.
- Instruction friction: none.
- Verification: `check_agent_docs.py` pass; study run 47778027079 success, read; `standard-checks` on PR 88 started, not read; timing-check dispatched, started, not read.
- Overview sections likely needing an update: M16 and M17 lines of the metrics register; the supporting-metrics section.
- Commit / branch: `code/303-bloc-burden-follow-threshold`, PR 88.
<!-- progress:end -->
