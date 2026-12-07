# 303: Make the bloc and the burden follow the threshold path

- **Status:** ready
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
- **Done:** / **Next:** / **Decisions:** / **Gotchas:** / **Not run:** / **State:** (pushed commit)
- **Resume:** branch `code/303-path-aware-support`, first action `git fetch origin main`
<!-- progress:end -->
