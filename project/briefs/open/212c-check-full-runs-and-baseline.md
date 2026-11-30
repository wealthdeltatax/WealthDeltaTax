# 212: Check the full runs against the current baseline

- **Status:** review; done 2026-11-30 (Agent 5), merged by its agent: run 46291247976 reproduces run 2, which stays the baseline; ready for the guru
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-30
- **Depends on:** none. Do it before the artifacts of runs 46250340949 and 46291247976 expire on 2026-12-13
- **Read:** `results/final-run/how-to-run.md`; `results/final-run/2026-11-29-run2/run-record.md`; the `read-merged` job in `.github/workflows/model-checks.yml`; the `project/decisions.md` entries of 2026-11-29 on 200c, 203c and run 46291247976

## Goal
Say whether the latest full run reproduces the current baseline, and leave one place in the repository that names the baseline for current `main`.

## What is known (guru, 2026-11-30)
- Current provisional baseline: `results/final-run/2026-11-29-run2/outputs.json` (run 46250340949, SHA `66b851b2`). The committed file is 377,676 bytes with sha256 `3ccd3955303d83210f7cc83c5f3858810e127a27a1e6c040cc79cce8c411e7c5`, as its run record says.
- Latest full run: 46291247976 (SHA `7338ea5e`, green, 11 min 1 s). Its outputs have not been compared or committed.
- Between the two SHAs three files under `model/model_v3/` changed: `core/burden.py` and `core/revenue.py` (200c, claimed byte-identical) and `runner/flow_switches.py`. So this comparison tests that claim at final size, where 200c did not run one.
- From `7338ea5e` to `44c6593`, the only changes under `model/`, `data/`, `model-specs/outputs.yml` and `.github/` are `model/tools/run_suites.py` and one study script that left `model/`.
- `results/final-run/outputs.json` (181c) and `results/194c-final-run/` are older records. No file under `results/final-run/` says which record is current.
- `gh run download` is blocked by the egress proxy. `how-to-run.md` step 6 is the route: the `read-merged` job prints the merged file into its log.

## Method
1. **Check the ground.** Record `main`'s SHA. Run `git diff --stat 7338ea5e HEAD -- model data model-specs/outputs.yml .github` and say whether any change since the run can move an output. If one can, still do steps 2 to 4, then say the run no longer speaks for current `main`. Do not start a new full run.
2. **List the runs.** Every `Model checks` run since 46250340949: id, SHA, event, size, conclusion. For each failure give the first error line; for each cancellation give the cause (annotation). Name any other final-size run found.
3. **Read both merged files** with `gh workflow run model-checks.yml --ref main -f run_accept=false -f read_run_id=<id>`, once for 46291247976 and once for 46250340949. Always pass `run_accept=false` (its default is true, about 5 h). Wait for the first dispatch to finish its read job before the second. Decode as `how-to-run.md` step 6 says and check each sha256 against the printed one. The 46250340949 read must equal the committed run 2 file; if it does not, stop and report.
4. **Compare** run 46291247976 with run 2 leaf by leaf: count of leaf values, leaves in only one file, leaves that differ. Report `outputs` and `run` separately, and list every differing `run` key. For differing outputs give id, cell, both values, and the largest absolute and relative difference. Also compare the targets table, the validator result (errors and warnings) and `inputs_sha256`, `levers_sha256`, `pack_sha256`.
5. **Record** the run in `results/final-run/2026-11-29-run3/` (`outputs.json`, `validation.md`, `run-record.md` with per-job seconds and CPU), keeping the older folders. Add its row to `results/speedup/ledger.md`.
6. **Name the baseline** in a new `results/final-run/README.md`: one table of the records (folder, run id, SHA, status: current, superseded) and the comparison result. Correct anything in `how-to-run.md` that did not work as written.

## Decision rule (written before the comparison)
- **No difference in `outputs`** and the three input hashes equal: run 2 stays the baseline. The README says run 46291247976 reproduces it, and names the `run` keys that differ.
- **Any difference in `outputs` or an input hash**, at any size: the baseline does not change. Report the differences, do not apply a tolerance, do not fix the model, and say `NEEDS THE AUTHOR`. Merge nothing that names a new baseline. Replacing the baseline is the author's call.

## Touches
`results/final-run/` (new folder, new `README.md`, `how-to-run.md`), `results/speedup/ledger.md`, `project/agents/friction-log.md` (append only), this brief.

## Acceptance criteria
- The runs list of step 2, complete from 46250340949 to the date of the work.
- Both files read back, each sha256 matching its log, and the run 2 read equal to the committed file.
- The leaf comparison reported with counts for `outputs` and `run`, and the three input hashes.
- The run 3 folder and the README committed (under a difference: pushed on the branch only), the older records unchanged (`git diff` shows no edit to them).
- The decision rule applied as written, and its outcome stated in one line.

## Checks to run
`python -I model/tools/validate_outputs.py` on both decoded files; `python -I project/tools/check_agent_docs.py`; `git diff --stat origin/main` to show the diff stays inside Touches. No model suite: no code changes.

## Out of scope
Any change under `model/` or `.github/`; a new full run; `accept.sh`, `check_gate.py --final` and the converge job; deleting or moving older run records; calling any run the first official run.

## Implementation notes
<!-- progress:start -->
- **Done:** steps 1 to 6; checks; change report below
- **Next:** merge the lane plan fix on this branch (author or guru), then guru review and retirement
- **Decisions:** no difference, so run 2 (46250340949) stays the baseline
- **Gotchas:** artifacts expire 2026-12-13
- **Resume:** none
- **Not run:** no model suite, no new full run (both per the brief)
- **State:** record in `f6ff25f8`; branch `brief/212-check-runs-and-baseline`
<!-- progress:end -->

```
Change report
- Task: 212c, check the full runs against the current baseline
- Outcome: no difference in `outputs` and the three input hashes equal, so run 2 stays the baseline; run 46291247976 reproduces it (merged files byte-equal).
- Files changed:
  results/final-run/2026-11-29-run3/ (new): outputs.json, validation.md, run-record.md (timings, CPUs, comparison, runs list)
  results/final-run/README.md (new): names the baseline, table of records
  results/final-run/how-to-run.md: steps 1, 3, 6, 7 and the run 2 footnote corrected
  results/speedup/ledger.md: one row
  project/agents/friction-log.md: two entries
  this brief
- What is different now: one file says which record is current; the read-back command in the guide no longer starts the accept job by omission.
- New or changed interfaces: none
- Acceptance criteria:
  1 runs list: met. 32 runs from 46250340949 (30 found at the start, 2 reads by this brief): 9 success, 23 cancelled, 0 failed. Each cancellation is the `fast` concurrency group (annotation). Run 46313891183 also logs exit code 2, from the always-run job-line step after its checkout was cancelled. Final-size runs: 46250340949 and 46291247976 only.
  2 both files read back: met. Read runs 46371963250 and 46372063767; each decoded file has the printed sha256 3ccd3955303d...e7c5 and 377,676 bytes; the run 2 read equals the committed file (cmp).
  3 leaf comparison: met. outputs 12,640 leaves, run 56; none only in one file, none differ; no differing run key; inputs, levers and pack hashes equal; targets and validator lines equal.
  4 run 3 folder and README committed, older records unchanged: met (no older record file in the diff; how-to-run.md is the guide).
  5 decision rule: met. Outcome: run 2 stays the baseline.
- Ground (step 1): main 99af4e39. Since 7338ea5e only model/tools/run_suites.py changed and one study script moved to archive/; neither can move an output, so the run speaks for this main. Pack, register, levers and manifest hashes recomputed there equal the run's.
- Deviations from the brief: in the README table run 3 reads "reproduces the current record", neither of the two statuses the brief names, since it is not current and not superseded. The two follow-ups are not in project/brief-suggestions.md, which is outside Touches.
- Risks / follow-ups:
  200c's batched walk is on only up to 150 paths, so this run tests its identity at final size on the small evaluations (2-path map, non-support level 1 groups), not on the 10,000-path support group or the 1,000-path roots, which take the old loop.
  The merged file carries no run id or SHA, so equal files from two runs cannot be told apart by content; the artifact ids in the read logs do it.
  results/final-run/2026-11-29-run2/validation.md is committed empty.
  `run_accept` defaults to true in model-checks.yml; a default of false would remove the 5 h trap.
  The run 2 record counts "31 jobs" where its CPU counts add to 32.
- Instruction friction: three entries (guide step 6 without run_accept=false; empty validation.md in run 2; stale lane plan passes the local doc check)
- After the merge: the `fast` check on main 79f06184 failed (run 46373721306) at the lane plan step: the status change in this brief left project/lane-plan.html stale, and I had not run build_lane_plan.py. Site deploy passed. Fix: one regenerated line in project/lane-plan.html, outside Touches. NEEDS THE AUTHOR: not on main; the author chose on 2026-11-30 to leave it on the branch. On that tree lane plan check, doc check, project tests and tripwire (skipped in the failed run) pass.
- Verification: validate_outputs.py on both decoded files PASS (0 errors, 12 warnings); check_agent_docs.py exit 0; tests/project 40 passed; the decode command now in the guide run on both logs gives the printed sha256; diff inside Touches. Not run: model suites, accept.sh, converge, any new full run (out of scope).
- Overview sections likely needing an update: wherever the overview names the baseline run: point at results/final-run/README.md
- Commit / branch: f6ff25f8 and the report commit after it; brief/212-check-runs-and-baseline. Brief 212's work is merged (79f06184), ready to retire; the lane plan fix is on the branch only.
```
