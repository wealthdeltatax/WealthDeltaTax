# Final-size run record (brief 181c)

First full run at `final` size, split over Actions jobs (183c). It is the reference every later change is compared with, and the template for the next record (copy the headings; `how-to-run.md` has the steps). Status of the output: provisional (`--final` was not passed).

## What was run
- Command: `gh workflow run model-checks.yml --ref brief/181-final-run -f run_accept=false -f run_final_size=true` (never `--final`).
- Size `final`: 10,000 paths per point (n1), 1,000 paths per O1e draw (n2p), 200 O1e draws (n2), 5 grid points, tol 1e-2, seed 20261118, arm household, country pack GBR.
- Source: branch `brief/181-final-run`, SHA 2646dab. Model code equals main e276491; the branch differs only in the workflow (`--workers 2` in split-points; the `read_run_id` input and `read-merged` job).
- Numerics: `NPY_DISABLE_CPU_FEATURES=X86_V4` (set in every job; the header carries it and the merge compares it).
- Run id 46155421750. Started 2026-11-28 14:35:08Z, ended 15:39:37Z: **wall 64 min**, 32 jobs, all success.
- Hashes: merged `outputs.json` sha256 `564392c1...9d64` (full value and validation in `validation.md`); manifest 6b003e93..., inputs bb613cfc..., levers 1cfcc9c9..., pack 5ac89a2d....

## Jobs, times and CPUs (all runners ubuntu-latest, 4 vCPU, 16 GB)
Job seconds from the Actions job record (start to finish, includes checkout and set-up).

| unit | jobs | seconds | CPUs |
|---|---:|---|---|
| plan | 1 | 202 | EPYC 9V74 |
| point:min_mid | 1 | 1,431 | EPYC 9V74 |
| point:median_mid | 1 | 1,582 | Xeon 6975P-C |
| point:median_low | 1 | 1,675 | EPYC 7763 |
| point:median_high | 1 | 1,689 | EPYC 7763 |
| point:max_mid | 1 | 1,935 | Xeon 8573C |
| o1e-point | 1 | 291 | EPYC 7763 |
| o1e batches, S_high (8 x 25 draws) | 8 | 263 to 565 | EPYC 9V45/9V74, Xeon 6975P-C/8573C |
| o1e batches, S_central (8 x 25) | 8 | 1,249 to 2,967 | EPYC 9V45/9V74/7763, Xeon 8573C |
| o1e batches, S_low (8 x 25) | 8 | 1,119 to 3,038 | EPYC 9V45/9V74/7763, Xeon 6975P-C/8573C |
| merge | 1 | 21 | EPYC 9V74 |

Sum of job seconds: 43,054 (11.96 h of 4-vCPU time); points 8,312 s, O1e (point roots plus 24 batches) 34,228 s, plan 202 s, merge 21 s. The critical path was the longest O1e batch, S_low:175:200 at 3,038 s (Xeon 8573C), then plan and merge. Slowest batches ran on the Xeon 8573C and EPYC 7763 runners and the fastest on EPYC 9V45: a batch's time varies about 2x with the CPU it lands on. The per-shard CPU line is in the job log ("Machine" step) and in `run2_jobs.json`-style collection by `gh api repos/<repo>/actions/runs/<id>/jobs`.

## What failed and was rerun
- Run 46150884109 (main, e2764914, 13:41 UTC): all five point units died after 10 to 23 min with "The runner has received a shutdown signal" (exit 143). Cause: memory. Level 1 at 10,000 paths holds about 2.4 GB per worker plus the samples gathered; 4 workers exhausted the 16 GB runner. The plan and all 25 O1e jobs of that run passed (O1e 341 to 2,958 s).
- Fix: `--workers 2` in split-points (branch commit). Not on main yet: main's workflow still passes 4 workers and would fail the same way (see the change report in the brief).
- Nothing from run 1 could be reused: the header compares `git_sha`, and the branch SHA differs. The whole run was redone from 2646dab (run 2 above).
- Merge itself: no mismatch, no missing unit.

## Validation and what the file says
- Merge job and `validate_outputs.py`: PASS, 0 errors, 12 warnings (V10, series OP6; plus 3 manifest notes). Read back from the artifact (job log, since the runner proxy blocks the blob download): same hash and size.
- 41 output ids, arm `points`: median_mid, max_mid, median_low, min_mid, median_high; failed: none. Message: "2 of 5 points met their target".
- Targets (these are reported, not loosened; the same three shortfalls are in the committed 057c quick evidence, so they are not new with the size):

| point | status | shortfall (reached vs target) |
|---|---|---|
| median_mid | met | |
| min_mid | met | |
| max_mid | target_not_met | income_tax_gains 0.10600 vs 0.17068 |
| median_low | target_not_met | income_tax_gains 0.02113 vs 0.04049 |
| median_high | target_not_met | consumption_tax 0.15054 vs 0.16461 |

- F1 (closure share): OF1 is `pending` in this file ("feasibility_rule_pending_140c_089c"), as the household arm does not run it; CK1 pending likewise. Nothing to list.
- M1 to M4: the merged file holds them as ranges across points, not per point. OS1 at S_central: M1 -1.4035 to 0.2161, M2 -0.01096 to -0.000856, payer count 0 to 0. The per-point values are in the point partials (the `split-point-*` artifacts), which this run did not keep beyond Actions retention; a later record should list them from the partials if wanted.
- O1e at the first point (median_mid), fund return market, 200 draws: S_low point 13.3118 (range 0.7302 to 14.0413), S_central the same, S_high no sign change in 0 to 15 (`no_sign_change_0_15`). Ends 0 to 15 of S_high: [1.8763, 3.7783].
- `check_gate.py`: not run. G1 runs the whole `accept.sh` (twice a full run) and G2 needs a run marked final; neither is meaningful for a provisional baseline. Open for the author.

## Cost per unit against the 150c projection (`results/150c-run-cost/run-cost.md`)
The projection is one process, one core set; the run is 4 vCPU per unit with the work split, so the comparison is of work, taking job seconds as the work of a unit.

| piece | 150c projection (one process) | measured (job seconds) | ratio |
|---|---:|---:|---:|
| one point without O1e | 4,730 s (79 min) | 1,431 to 1,935 (mean 1,662) | 0.35 |
| five points | 23,650 s (6.6 h) | 8,312 | 0.35 |
| O1e, 603 roots | 91,600 to 550,000 s, central 230,000 s (64 h) | 34,228 | 0.15 of central |
| whole run | 64 h central, 2.7 days | 43,054 s of job time; 64 min wall | 0.19 of central in work; 0.017 in wall |

Largest gap: **O1e**. The projection assumed 4.5 evaluations per root (central); the run took about a seventh of that time. S_high roots have no sign change, so they cost the 2-evaluation floor (263 to 565 s per batch against 1,119 to 3,038 for S_low and S_central). The projection also ran at the speed of the 150c session machine, so part of the gap is the hosted runner, not the model. The points are about a third of the projected cost for the same reason; no model speed-up lever has been applied (`results/192c-speedup/ledger.md`).

## Template: what the next record must contain
Command and inputs; SHA and which branch; numerics setting; every job's seconds and CPU; wall time; hashes of the merged file and the validation result; what failed and what was rerun; targets and shortfalls with numbers; cost against the previous record's table. Compare any later run against this file with `sha256sum` first; a differing hash is then explained by the SHA diff, never assumed to be noise.
