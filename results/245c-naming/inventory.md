# 245c: inventory of runs, jobs, inputs and test groups

Written from the code and from recent runs (Actions API, 60 newest runs of `model-checks.yml` on 2026-12-03; `results/192c-speedup/ledger.md`), not from the old descriptions. "Gates" means a merge waits for it (`AGENTS.md` Tests rule 5: only the standard checks job). "Starts" is who starts it in practice.

## 1. Run sizes (`model/model_v3/run.py`, `SIZES`: paths, tornado paths, O1e draws, break-even tolerance, grid points)

| name | what it runs | for | time | gates | starts | name accurate? |
|---|---|---|---|---|---|---|
| `smoke` | 50 paths, 20 tornado paths, 3 O1e draws, tolerance 1.0, 1 grid point (the first); both arms | wiring and shapes of the whole pipeline (`test_smoke.py`) | the smoke job about 30 min (description; not in the last 60 runs) | no | author, on request | yes |
| `rough` | 20 paths, 20 tornado paths, 0 O1e draws, household arm, the central point, parts level1 and map only; writes `run.size = "rough"`; the validator and `check_gate.py` refuse it as a release file | refining the model by eye, a pre-push check (`AGENTS.md` Tests rule 2) | about 1.5 min on 2 cores (AGENTS); 16 to 17 s of compute on one core (ledger, 223c) | no (a failed one stops the push) | the code agent, before every model push | yes |
| `quick` | 1,000 paths, 50 tornado paths, 0 O1e draws, tolerance 0.01, 5 grid points | the timing yardstick of the timing job; the unsplit side of the split comparison; two runs inside `accept.sh` | household one core 788 to 1,146 s (ledger 221c, 223c); the whole speed job 5.8 min on a hosted 4-vCPU runner (run 46834637464, one run); the brief's "20 to 30 minutes" is not what was measured | no | the timing job, `accept.sh`, the split comparison | yes: it is the quick size; keep |
| `final` | 10,000 paths, 1,000 tornado paths, 200 O1e draws, tolerance 0.01, 5 grid points: the size of the release run | the full-size run (split in CI) | the split run at this size, hosted 4 vCPU: 10 min 57 s wall, 6,560 job s (212c, run 46291247976) | no | the author, by dispatch | **no**: it is the full size, not the final (official) run; `--final` is the flag for that and is refused |

Facts that bear on the rename:
- `run.size` is written into the output file **only for `rough`** (`run.py` line 206: a default run writes neither field, "its file is unchanged"). The validator (`validate_outputs.py` V8) errors on any other value there, and `check_gate.py` errors on any `run.size`. So a `final` to `full` rename reaches no output file, no committed run record and no validator rule; `outputs.json` of a rough run is byte-unchanged.
- The size name is in the split partial header (`split.py` `COMMON`: `size`, also `git_sha`). Partials of two commits already never merge (`git_sha`), so a run in flight across the rename cannot merge in any case.
- Callers of the name `final` outside `run.py`: studies pass `SimpleNamespace(size='final')` to `run.setup` (`model/studies/run-cost/o1e_*.py`, `o1e_draw_kinds.py`) and call `--size smoke|quick|final` (`map_paths_proof.py`, `named_specs.py`). They stay working if `setup` accepts the old name (alias normalised there, not only on the command line).
- `--size` has default `final`: a bare `run.py --out D` runs full size. Stays the default under the new name.

## 2. Jobs in `.github/workflows/model-checks.yml`

Display name (what the Actions page and the API show) in quotes; the job id is the key.

| job id, display name | what it runs | for | time (measured) | gates | starts |
|---|---|---|---|---|---|
| `fast`, "fast (suites, checks, tripwire)" | change detection (`docs_only.py`); every suite under `tests/` but `website/layout` (one pytest per suite, the gate's whole-`accept.sh` test deselected); `tests/model/model_v3 -m "not converge and not split"` without `test_smoke.py`; agent-document check; lane-plan check; tripwire. A documents-only change skips the heavy steps | the standard checks of every change | 10.0 to 17.4 min on a full pass (median 10.8, 18 pull-request runs; latest 47064468530); 0.5 to 1.1 min when the heavy steps are skipped. **Not fast**: the brief and `agent-code.md` already say about 17 min | **yes** | every push to `main`, every pull request, and every manual dispatch (it has no `if`, so each dispatched run also runs it: 5 of 5 recent dispatches) |
| `smoke`, "smoke (tests/model/model_v3/test_smoke.py)" | `test_smoke.py` | smoke-size end to end | about 30 min (description only) | no | dispatch `run_smoke` |
| `converge`, "converge (…test_converge.py -m converge)" | the 4 tests marked `converge` | convergence of the estimates in paths and draws | 49.2 min (run 46840670305, one run); the description says about 1.5 h | no | dispatch `run_converge` |
| `speed`, "speed (quick against its budget, bench small cases)" | `bench.py` small cases (informational), then a `quick` run timed against `QUICK_BUDGET_S` 1,589 s; fails if over | catches a slowdown | 5.8 min (run 46834637464) and 9.6 min (run 47093899040); the old description said about 15 min | no | the code agent after a `rough` pass (`AGENTS.md` rule 2), dispatch `run_speed` |
| `rough`, "rough (run.py --size rough, brief 190c)" | one `rough` run, 4 workers, and the named values in the job summary | the same pre-push check as the local one, on the runner | none in the last 60 runs; about 1.5 min locally | no | dispatch `run_rough` |
| `noise`, "noise (model/tools/c1_noise.py, brief 187c)" | `c1_noise.py`: 10 seeds at 10,000 paths, uploads the report | measures the C1 seed noise | about 1 h (description; none in the last 60 runs) | no | the author, dispatch `run_noise` |
| `accept`, "accept (accept.sh, whole)" | `accept.sh` steps 1 to 7: suites, convergence, two quick runs, validation, compare | the whole acceptance procedure | about 5 h (description; none in the last 60 runs) | no (the author's check before a release) | the author, dispatch `run_accept` |
| `split-plan`, "split: plan (…)" | `run.py --unit plan` at `final` (with `run_final_size`) or `quick` (with `run_split_quick`); lists the units | first stage of a split run | 0.4 to 1.5 min (unit-job range; plan alone not in the last 60 runs) | no | dispatch `run_final_size` or `run_split_quick` |
| `split-points`, "split: <unit>" | one grid point (level 1 and tornado) per matrix job, 2 workers | split run, points | median 1.5 min, max 25.3 min over 64 unit jobs (all `split-points` and `split-o1e`, run 47048793126 latest) | no | needs `split-plan` |
| `split-o1e`, "split: <unit>" | O1e point roots, then draws in batches of 25, per matrix job, 4 workers | split run, O1e (**not in the brief's list; same display name pattern as `split-points`**) | as above | no | needs `split-plan` |
| `split-merge`, "split: merge" | merges every partial into the one `outputs.json`; refuses a mismatched header, a missing unit, a differing duplicate; uploads artifact `split-merged-outputs` | split run, merge | under 2 min (unit-job range) | no | needs the unit jobs |
| `split-unsplit`, "split: the unsplit quick run, for the comparison" | the same `quick` run in one process; only with `run_split_quick` and not `run_final_size` | the unsplit side of the comparison | about 1 h (description; not measured recently) | no | dispatch `run_split_quick` |
| `split-compare`, "split: merged equals unsplit (cmp)" | `cmp` of the merged file and the unsplit file; prints IDENTICAL | proves the split run equals the unsplit run at quick size | under 1 min | no | needs merge and unsplit |
| `split-proof`, "split proof (test_split_proof.py, smoke size, one runner)" | the 4 tests marked `split`, smoke size, one runner | proves split equals unsplit at smoke size | about 1 h (description; not in the last 60 runs) | no | dispatch `run_split_proof` |
| `read-merged`, "read the merged file of an earlier split run" | downloads artifact `split-merged-outputs` of the run id given, prints hash, size, validation and the gzipped base64 file | gets the merged file out of CI | 0.3 min (run 46890175463) | no | dispatch `read_run_id` |

Dependencies on a job name or an input name found outside the workflow:
- `project/tools/docs_only.py` line 25: `JOB_NAME = 'fast (suites, checks, tripwire)'`. It finds "an earlier commit passed a full run" by that display name in the run history; a rename without a change there makes it find no proof, so every documents-only change would run the heavy steps again (and old runs under the old name would never count). `tests/project/tools/test_docs_only.py` (lines 194 to 205) asserts `name: {JOB_NAME}` is in the workflow and that `run_accept` is off by default (a regex on the input's description). Both change with the rename. The author approved editing `docs_only.py` (accept the old and the new name) on 2026-12-03.
- `read_run_id` reads artifact `split-merged-outputs` of earlier runs: the artifact names stay as they are (old runs keep their artifacts for 14 days).
- Required status checks on `main`: not readable from a session (the API returns 403). Direct pushes to `main` have worked, so a required check does not stop the fast-forward merge.

## 3. Dispatch inputs (`workflow_dispatch`)

| input | type | starts | description says | note |
|---|---|---|---|---|
| `run_smoke` | boolean | `smoke` | about 30 min | |
| `run_converge` | boolean | `converge` | about 1.5 h on a hosted runner | measured 49 min |
| `run_accept` | boolean | `accept` | about 5 h | a test checks its default |
| `run_speed` | boolean | `speed` | about 15 min | measured 5.8 min |
| `run_rough` | boolean | `rough` | about 1.5 min on 2 cores | |
| `run_noise` | boolean | `noise` | about 1 h | |
| `run_final_size` | boolean | the split run at `final` size | "hours; 32 jobs" | measured about 11 min wall (212c); "final" collides with `--final` |
| `run_split_quick` | boolean | the split run at `quick` size plus the unsplit run and the `cmp` | about 1 h | |
| `read_run_id` | string | `read-merged` | a run id | not boolean; an empty string means off |
| `run_split_proof` | boolean | `split-proof` | about 1 h | |

## 4. Test groups and markers

`python model/tools/run_suites.py --list` (a suite is a folder under `tests/`; one pytest process each):

| suite | folder | what | time recorded | in `fast` |
|---|---|---|---|---|
| `data` | `tests/model/data` | register, validator, input data | not recorded | yes |
| `gate` | `tests/model/gate` | acceptance gate; one test runs `accept.sh` whole (deselected in CI and locally) | hours | yes, without that test |
| `cards` | `tests/website/cards` | page cards | not recorded | yes |
| `model_v3` | `tests/model/model_v3` | the model: 610 tests (13 `slow`, 4 `converge`, 4 `split`; `test_smoke.py` separate) | hours (whole suite); about 3 min with `-m "not slow"` locally (`agent-code.md`) | yes: `-m "not converge and not split"` without `test_smoke.py` (so the `slow` ones run) |
| `hooks` | `tests/website/hooks` | Quarto hooks | not recorded | yes |
| `glossary` | `tests/website/glossary` | glossary | not recorded | yes |
| `layout` | `tests/website/layout` | site layout; needs Quarto and a Playwright browser | not recorded | no |
| `nav` | `tests/website/nav` | site navigation | not recorded | yes |
| `pages` | `tests/website/pages` | site pages | not recorded | yes |
| `project` | all of `tests/project` | agent docs, lane plan, project tools | 4 s | yes |
| `retired` | `tests/website/retired` | retired pages | not recorded | yes |
| `tools` | `tests/model/tools` | model tools (`run_suites`, `c1_noise`, …); **not** `project/tools` | not recorded | yes |

Markers (`tests/model/model_v3`): `slow` (13 tests, defined in `conftest.py`; `-m "not slow"` is the wider local check), `converge` (4), `split` (4). The names say what they select; the jobs that use them are renamed, the markers are not.

## 5. Findings that correct the brief or the old text

1. `quick` is 13 to 19 min on one core and 5.8 min for the whole timing job on a 4-vCPU runner, not 20 to 30 min. The name is accurate; keep it.
2. The dispatch description of `run_final_size` says "hours; 32 jobs"; the last measured full-size split run took 10 min 57 s wall (212c).
3. `converge` measured 49 min against "about 1.5 h"; `speed` 5.8 min against "about 15 min". One run each; the new descriptions say "measured once".
4. `fast` also runs on every manual dispatch.
5. `split-o1e` exists and is not in the brief's list; it keeps its name (section 6).
6. `split-points` and `split-o1e` both display as `split: <unit>`.
7. `docs_only.py` and its test read the job name (section 2).

## 6. Proposed names (the guru's proposal, corrected by the evidence)

| current | new | reason |
|---|---|---|
| size `final` | `full` (alias `final`, a deprecation line on the command line) | the full size, not the final run; `--final` stays the release flag |
| sizes `smoke`, `rough`, `quick` | unchanged | accurate (section 1) |
| job `fast` ("fast (suites, checks, tripwire)") | `standard-checks` ("standard-checks (suites, checks, tripwire)") | takes 10 to 17 min; "fast" kept in prose only if a later brief cuts it under 10 min |
| `smoke` | unchanged | accurate |
| `converge` | `convergence-test` | |
| `speed` | `timing-check` | |
| `rough` | `rough-run` | the brief's step 5 names the cheap job `rough-run` |
| `noise` | `seed-noise-measurement` | |
| `accept` | `acceptance-run` | |
| `split-plan`, `split-points`, `split-o1e`, `split-merge` | unchanged | the stages of the split run at either size; they already say what they do. The matrix jobs of `split-points` and `split-o1e` already differ by their unit (`point:...`, `o1e:...`, `o1e-point`) in the display name |
| `split-unsplit`, `split-compare` | `split-matches-unsplit-check`: the display names become "split-matches-unsplit-check: the unsplit quick run" and "split-matches-unsplit-check: cmp of merged and unsplit" (job ids unchanged: the pair is one check) | what the pair proves |
| `split-proof` | `split-equivalence-test` | |
| `read-merged` | `read-merged-output` | |
| the split run at full size ("the split run at final size") | `full-run` (the run, not a job: the plan, points, O1e and merge jobs above, started by `run_full`) | the brief: `run_final_size` becomes `run_full` |
| inputs | `run_smoke` (same), `run_converge` becomes `run_convergence_test`, `run_speed` becomes `run_timing_check`, `run_accept` becomes `run_acceptance`, `run_noise` becomes `run_seed_noise`, `run_final_size` becomes `run_full`, `run_split_quick` becomes `run_split_matches_unsplit`, `run_split_proof` becomes `run_split_equivalence`, `run_rough` (same), `read_run_id` (same) | follow the jobs; each old name stays as a deprecated alias |

Job ids: only `fast` (to `standard-checks`) and the ones named above change display names; ids that other jobs `needs` (`split-plan`, `split-points`, `split-o1e`, `split-merge`, `split-unsplit`) are not renamed. The final names are in the "Run and check names" table of `project/agents/agent-code.md`.
