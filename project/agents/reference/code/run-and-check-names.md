# Run and check names (moved from agent-code.md, 275c)

One table for every size, job and input (brief 245c); the inventory with the evidence is `results/245c-naming/inventory.md`. The old name stays in the "was" column and, for an input, works as a deprecated alias (a dispatch that still says `-f run_speed=true` starts `timing-check`); `--size final` still runs and prints one line. Times are measured (Actions history, `results/192c-speedup/ledger.md`); "once" means one run.


**Sizes** (`run.py --size`; no output file carries the size except `rough`, so the rename touches no file or validator rule):

| name | was | what it runs | time | who starts it | gates a merge |
|---|---|---|---|---|---|
| `rough` | | 20 paths, household, central point, level 1 and map; refused as a release file | about 1.5 min on 2 cores | `standard-checks` (302c), no dispatch | no |
| `smoke` | | 50 paths, 20 tornado paths, 3 O1e draws, first grid point | the smoke job about 30 min | the author | no |
| `quick` | | 1,000 paths, 50 tornado paths, no O1e draws, 5 points | 13 to 19 min on one core; 6 to 10 min in the `timing-check` job (4 vCPU, two runs) | `timing-check`, `acceptance-run` | no |
| `full` | `final` | 10,000 paths, 1,000 tornado paths, 200 O1e draws, 5 points: the full-size run. `--final` is the release flag and stays refused | about 11 min wall as the split `full-run` (212c) | the author | no |

**Jobs** (Actions, ". Model checks"; the input is what `gh workflow run model-checks.yml --ref <branch> -f <input>=true` takes):

| job | was | what it runs | time | who starts it (input; old input) | gates a merge |
|---|---|---|---|---|---|
| `standard-checks` | `fast` | the suites, the model suite without convergence, split and smoke, agent documents, lane plan, tripwire; a documents-only change skips the heavy steps (`docs_only.py`) | about 8 min with everything run (492c); about 1 min for documents | automatic: every push to `main`, every pull request and every dispatch | **yes** |
| `rough-run` | `rough` | deprecated alias (302c): the same `rough` run, now a step of `standard-checks` on every non-docs push; the dispatch (`run_rough`) still works and prints one line saying so | a few min | dispatch (`run_rough`) | no |
| `quick end-to-end` and `lever smoke` | | two steps of `standard-checks` (302c): the rough run, then one `--size rough --paths 2` run per entry of `model/model_v3/lever_smoke/` (one file an entry, loaded by `model/tools/lever_smoke.py`; `run.py --lever name=value` overrides a lever for that run; a new non-default lever adds an entry); skipped on a documents-only change | under 3 min together | every pull request | yes (fails the check) |
| `timing-check` | `speed` | `bench.py` small cases, then `quick` against 1,589 s; fails if over | 6 to 10 min (two runs) | the code agent after a model change (`run_timing_check`; `run_speed`) | no |
| `smoke` | | `test_smoke.py` | about 30 min | the author (`run_smoke`) | no |
| `convergence-test` | `converge` | the 4 tests marked `converge` | 49 min (once) | the author (`run_convergence_test`; `run_converge`) | no |
| `acceptance-run` | `accept` | `accept.sh` whole: suites, convergence, two quick runs, validation, compare | about 5 h | the author (`run_acceptance`; `run_accept`) | no |
| `seed-noise-measurement` | `noise` | `c1_noise.py`: 10 seeds at 10,000 paths, report uploaded | about 1 h | the author (`run_seed_noise`; `run_noise`) | no |
| `full-run` (the jobs `split-plan`, `split-points`, `split-o1e`, `split-merge`) | the split run at `final` size | plan, one job per grid point, O1e in batches of 25, merge into one `outputs.json` | about 11 min wall (212c) | the author (`run_full`; `run_final_size`) | no |
| `split-matches-unsplit-check` (`split-unsplit`, `split-compare` and the same four split jobs at quick size) | the split run at quick size | the split run at `quick`, the unsplit `quick` run, `cmp` of the two files | about 1 h | the author (`run_split_matches_unsplit`; `run_split_quick`) | no |
| `split-equivalence-test` | `split-proof` | the 4 tests marked `split`, smoke size, one runner | about 1 h | the author (`run_split_equivalence`; `run_split_proof`) | no |
| `read-merged-output` | `read-merged` | prints hash, validation and the gzipped base64 file of an earlier split run | under 1 min | the code agent or the author (`read_run_id=<run id>`) | no |

Artifact names (`split-merged-outputs`, `smoke-results`, `converge-results`, `speed-results`, `accept-outputs`, ...) are unchanged, so an earlier run's artifacts still read. Test groups (`run_suites.py --list`) keep their folder names: `tools` is `tests/model/tools`, `project` is all of `tests/project` (4 s); markers `slow` (13), `converge` (4) and `split` (4) select inside `tests/model/model_v3`.

