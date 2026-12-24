# Full split run 3: after 200c (briefs 212c)

- Run: [46291247976](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/46291247976), workflow_dispatch on main, SHA 7338ea5ef2c57cb04607817db6da7a86928a7fb4, size final (`--size final`, no `--final`; no `accept` or `converge` job ran); created 2026-11-29 17:44:07Z; the split jobs ran 17:44:10Z (plan) to 17:55:07Z (merge). The `fast` job of the same run passed, 17:44:21Z to 17:53:03Z; the whole run took 11 min 1 s.
- **Split wall time: 10 min 57 s** (run 2: 12 min 25 s). **Job seconds: 6,560** (run 2: 6,986). Longest unit: point:median_mid 611 s; longest O1e batch 415 s. The two runs drew different CPUs, so the times are not a paired comparison.
- Merged file: `outputs.json` sha256 3ccd3955303d83210f7cc83c5f3858810e127a27a1e6c040cc79cce8c411e7c5, 377,676 bytes, read on 2026-11-30 with `read_run_id` (run 46371963250); validator PASS, 0 errors, 12 warnings.
- Status: provisional; not the first official run. Run 2 stays the recorded baseline (`../README.md`).

## Comparison with run 2 (46250340949)
**Result: no difference. The two merged files are the same bytes.**

- Run 2 was read back again the same way (run 46372063767): sha256 and size as above, equal byte for byte (`cmp`) to the committed `../2026-11-29-run2/outputs.json`.
- The two reads took different artifacts: 15321974495 (zip digest `8431bc5a…`, made by run 46291247976) and 15305514631 (`30fc86d4…`, made by run 46250340949), each digest checked by the read job. The merged file carries no run id or commit, so equal bytes are possible; both runs are dated 2026-11-29, so `run_date` is equal too.

| part | leaves, run 2 / run 3 | only in one file | differ |
|---|---:|---:|---:|
| `outputs` (41 ids) | 12,640 / 12,640 | 0 | 0 |
| `run` | 56 / 56 | 0 | 0 |
| `schema` | 1 / 1 | 0 | 0 |

- A leaf is a scalar value or an empty list or object. `outputs` holds 12,502 scalars and 138 empty containers; `run` 53 and 3. (203c's "12,503 leaf values" equals the 12,502 scalars plus `schema`.)
- Differing `run` keys: none. Differing output cells: none, so there is no largest difference.
- Targets table: equal (median_mid and min_mid met; max_mid and median_low miss `income_tax_gains`; median_high misses `consumption_tax`).
- Validator: both PASS, 0 errors, 12 warnings, the same lines.
- Input hashes, equal in both runs: `inputs_sha256` `bb613cfcd6678207d7cf1658d09f9971446ee1ee42639ea7fe71035fac0c5e22`; `levers_sha256` `1cfcc9c969f96c5222d5684f4dc4c2e3e18ae8f2614c41bc7d75e55dbfe99966`; `pack_sha256` `5ac89a2db2dacb60d75d4cb37974fd481aaaf23cf59ad2aa8aa881f46ee3d72c`. `manifest_sha256` is equal too.
- What it covers: 200c's batched walk is on by default up to 150 paths (`BATCH_PATHS`, `core/revenue.py`; the workflow does not override it), so in a final-size run it reaches only the evaluations that small (the 2-path feasibility map and the non-support level 1 groups, which run on 1 path). Evaluations above 150 paths, among them the 10,000-path support group and the 1,000-path O1e roots, take the per-phase loop.

## Current main
- `main` was `99af4e398a8443ba19fe6ffb07883b1f30cc56a3` on 2026-11-30. `git diff --stat 7338ea5e 99af4e39 -- model data model-specs/outputs.yml .github` shows two changes, both from 211c: `model/tools/run_suites.py` (the test-suite runner; nothing in a run imports it) and `model/studies/run-cost/o1e_layouts.py`, moved to `archive/`. Neither can move an output, so the run speaks for that `main`.
- `results/cell-baseline/inputs_used.json`, which a run also reads, did not change either. On that `main` the input register, `levers.json`, `outputs.yml` and the loaded GBR country pack hash to the run's `inputs_sha256`, `levers_sha256`, `manifest_sha256` and `pack_sha256` (recomputed 2026-11-30).

## Job seconds by unit and CPU
Seconds are `completed_at` minus `started_at` from the jobs endpoint; the CPU is the job line of `.github/job-line.sh`.

| unit | seconds | CPU | run 2 seconds | run 2 CPU |
|---|---:|---|---:|---|
| point:median_mid | 611 | EPYC 7763 64-Core | 381 | EPYC 9V45 96-Core |
| point:max_mid | 485 | EPYC 9V74 80-Core | 683 | EPYC 7763 64-Core |
| point:median_low | 469 | EPYC 9V74 80-Core | 522 | EPYC 9V74 80-Core |
| o1e:S_low:25:50 | 415 | Xeon Platinum 8573C | 343 | EPYC 7763 64-Core |
| point:median_high | 375 | EPYC 9V45 96-Core | 530 | EPYC 9V74 80-Core |
| point:min_mid | 371 | EPYC 9V45 96-Core | 373 | EPYC 9V45 96-Core |
| o1e:S_low:75:100 | 357 | EPYC 9V74 80-Core | 390 | EPYC 9V74 80-Core |
| o1e:S_low:125:150 | 310 | Xeon Platinum 8573C | 329 | EPYC 7763 64-Core |
| o1e:S_low:175:200 | 310 | EPYC 9V74 80-Core | 309 | EPYC 9V74 80-Core |
| o1e:S_low:100:125 | 306 | EPYC 9V74 80-Core | 389 | EPYC 7763 64-Core |
| o1e:S_low:150:175 | 283 | EPYC 9V74 80-Core | 291 | Xeon 6975P-C |
| o1e:S_low:50:75 | 238 | EPYC 9V74 80-Core | 176 | EPYC 9V45 96-Core |
| o1e:S_low:0:25 | 217 | EPYC 9V45 96-Core | 307 | EPYC 9V74 80-Core |
| o1e:S_central:75:100 | 164 | EPYC 9V74 80-Core | 165 | EPYC 9V74 80-Core |
| o1e:S_central:0:25 | 155 | EPYC 7763 64-Core | 131 | Xeon 6975P-C |
| o1e:S_central:150:175 | 148 | EPYC 7763 64-Core | 138 | Xeon 6975P-C |
| o1e:S_central:175:200 | 146 | EPYC 9V74 80-Core | 240 | Xeon Platinum 8370C |
| o1e:S_central:125:150 | 132 | EPYC 7763 64-Core | 150 | EPYC 9V74 80-Core |
| o1e:S_central:25:50 | 119 | EPYC 9V74 80-Core | 77 | EPYC 9V45 96-Core |
| o1e:S_high:175:200 | 104 | EPYC 7763 64-Core | 115 | Xeon Platinum 8370C |
| o1e:S_central:100:125 | 92 | EPYC 9V45 96-Core | 121 | EPYC 9V74 80-Core |
| o1e:S_high:150:175 | 91 | EPYC 7763 64-Core | 115 | Xeon Platinum 8370C |
| o1e:S_central:50:75 | 90 | Xeon 6975P-C | 94 | EPYC 7763 64-Core |
| o1e:S_high:25:50 | 87 | EPYC 7763 64-Core | 85 | Xeon 6975P-C |
| o1e:S_high:50:75 | 82 | EPYC 7763 64-Core | 74 | EPYC 9V74 80-Core |
| o1e:S_high:125:150 | 78 | Xeon Platinum 8573C | 88 | EPYC 7763 64-Core |
| o1e:S_high:0:25 | 77 | EPYC 9V74 80-Core | 87 | EPYC 7763 64-Core |
| o1e:S_high:75:100 | 73 | EPYC 9V74 80-Core | 88 | EPYC 9V74 80-Core |
| o1e-point | 72 | EPYC 7763 64-Core | 76 | Xeon 6975P-C |
| o1e:S_high:100:125 | 60 | EPYC 9V45 96-Core | 61 | EPYC 9V45 96-Core |
| plan | 22 | Xeon Platinum 8573C | 37 | EPYC 7763 64-Core |
| merge | 21 | EPYC 7763 64-Core | 21 | EPYC 7763 64-Core |

## CPUs drawn (32 jobs)
EPYC 9V74 80-Core 12, EPYC 7763 64-Core 10, EPYC 9V45 96-Core 5, Xeon Platinum 8573C 4, Xeon 6975P-C 1

## `Model checks` runs from 46250340949 to 2026-11-30 (32 runs)
Listed with `gh run list --workflow model-checks.yml`. No run failed. Every cancellation has one cause, from the job's annotation: "Canceling since a higher priority waiting request for model-checks-fast-refs/heads/main exists" (the `fast` job's concurrency group, on a newer push or dispatch to main). The annotation does not name the newer run; the one in the note is the next run created, which the times bear out. Final-size runs: 46250340949 (run 2) and 46291247976 (run 3); no other was found. "fast, speed" is a push run, which has no model size. The last two runs are this brief's reads.

| run id | SHA | event | size | conclusion | note |
|---|---|---|---|---|---|
| 46250340949 | `66b851b2` | workflow_dispatch | final (split) | success |  |
| 46263308728 | `66b851b2` | workflow_dispatch | read 46250340949 | cancelled | `fast` cancelled, next run 46263446444; `read-merged` passed |
| 46263446444 | `392b451f` | push | fast, speed | cancelled | `fast` cancelled, next run 46264272147; `speed` passed |
| 46264272147 | `c449d231` | push | fast, speed | cancelled | `fast` cancelled, next run 46264600506; `speed` passed |
| 46264600506 | `954b8f35` | push | fast, speed | cancelled | `fast` cancelled, next run 46264695803; `speed` passed |
| 46264695803 | `b13d2741` | push | fast, speed | cancelled | `fast` cancelled, next run 46264708007; `speed` passed |
| 46264708007 | `fd889bc5` | push | fast, speed | cancelled | `fast` cancelled, next run 46265186623; `speed` passed |
| 46265186623 | `939be250` | push | fast, speed | cancelled | `fast` cancelled, next run 46265408969; `speed` passed |
| 46265408969 | `22b4803d` | push | fast, speed | cancelled | `fast` cancelled, next run 46265475520; `speed` passed |
| 46265475520 | `5cca77f2` | push | fast, speed | cancelled | `fast` cancelled, next run 46265635195; `speed` passed |
| 46265635195 | `de6e7b27` | push | fast, speed | cancelled | `fast` cancelled, next run 46266702156; `speed` passed |
| 46266702156 | `df482353` | push | fast, speed | cancelled | `fast` cancelled, next run 46267188080; `speed` passed |
| 46267188080 | `94488304` | push | fast, speed | success |  |
| 46287683056 | `bcf21889` | push | fast, speed | success |  |
| 46290300159 | `208ca597` | push | fast, speed | cancelled | `fast` cancelled, next run 46291242194; `speed` passed |
| 46291242194 | `7338ea5e` | push | fast, speed | cancelled | `fast` cancelled, next run 46291247976; `speed` passed |
| 46291247976 | `7338ea5e` | workflow_dispatch | final (split) | success |  |
| 46292399121 | `a80d8cdd` | push | fast, speed | cancelled | `fast` cancelled, next run 46292415238; `speed` passed |
| 46292415238 | `99d3e228` | push | fast, speed | cancelled | `fast` cancelled, next run 46293482533; `speed` passed |
| 46293482533 | `90d84ab3` | push | fast, speed | success |  |
| 46313891183 | `dba6dcfa` | push | fast, speed | cancelled | `fast` cancelled, next run 46313902934; `speed` passed; also logs "Process completed with exit code 2": the always-run job-line step found no checkout after the cancel (`sh: 0: cannot open .github/job-line.sh: No such file`) |
| 46313902934 | `6915b22e` | push | fast, speed | cancelled | `fast` cancelled, next run 46314086023; `speed` passed |
| 46314086023 | `b00c933e` | push | fast, speed | cancelled | `fast` cancelled, next run 46314103888; `speed` passed |
| 46314103888 | `62fd38f1` | push | fast, speed | success |  |
| 46367509718 | `1e9f527d` | push | fast, speed | cancelled | `fast` cancelled, next run 46368230963; `speed` passed |
| 46368230963 | `845f3984` | push | fast, speed | cancelled | `fast` cancelled, next run 46368416918; `speed` passed |
| 46368416918 | `44c65939` | push | fast, speed | success |  |
| 46370465076 | `34e8794e` | push | fast, speed | cancelled | `fast` cancelled, next run 46370497427; `speed` passed |
| 46370497427 | `e1921e2a` | push | fast, speed | cancelled | `fast` cancelled, next run 46370714025; `speed` passed |
| 46370714025 | `99af4e39` | push | fast, speed | success |  |
| 46371963250 | `99af4e39` | workflow_dispatch | read 46291247976 | cancelled | `fast` cancelled, next run 46372063767; `read-merged` passed |
| 46372063767 | `99af4e39` | workflow_dispatch | read 46250340949 | success | `fast` and `read-merged` passed |
