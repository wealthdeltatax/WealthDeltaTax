# Full split run 2: after 152c, 193c, 194c, 195c, 197c and 198c (brief 203c)

- Run: [46250340949](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/46250340949), workflow_dispatch on main, SHA 66b851b2ab29bd7e7e93fa6bf62555d53b16b4ee, size final, `--size final`, no `--final`; started 2026-11-29 10:02:42Z; the split jobs ended 10:15:07Z (merge). The `fast` job of the same run ended 10:30:26Z (27 min 48 s run wall): it is not part of the split.
- **Split wall time: 12 min 25 s** (181c: 64 min). **Job seconds: 6,986** (181c: 43,054). Longest unit: point:max_mid 671 s on an EPYC 7763; longest O1e batch 370 s. The point units are now the critical path.
- Merged file: `outputs.json` sha256 3ccd3955303d83210f7cc83c5f3858810e127a27a1e6c040cc79cce8c411e7c5, 377,676 bytes, read with `read_run_id` (run 46263308728); validator PASS, 0 errors, 12 warnings (all manifest/series notes as before).
- Status: provisional; not the first official run.

## Comparison
- Against `results/194c-final-run/outputs.json` (194c's final-size run, before 193c, 195c, 197c and 198c): **0 of 12,503 leaf values differ** (run metadata excluded). The four speed-ups changed no output at final size.
- Against `results/194c-final-run/base-main-6fbce5a/outputs.json` (the same code under the old S_central rule): 373 leaf values in 26 ids differ, the effect of 194c.
- Against `results/181c-final-run/outputs.json` (181c): 393 leaf values in the same 26 ids (194c plus 152c's tolerance cells).
- Targets: unchanged from 194c (three grid points miss manifest targets; see `results/181c-final-run/validation.md`); OF1 and CK1 pending; check_gate G1/G2 not run.

## Job seconds by unit and CPU
| unit | seconds | CPU |
|---|---:|---|
| point:max_mid | 683 | EPYC 7763 64-Core |
| point:median_high | 530 | EPYC 9V74 80-Core |
| point:median_low | 522 | EPYC 9V74 80-Core |
| o1e:S_low:75:100 | 390 | EPYC 9V74 80-Core |
| o1e:S_low:100:125 | 389 | EPYC 7763 64-Core |
| point:median_mid | 381 | EPYC 9V45 96-Core |
| point:min_mid | 373 | EPYC 9V45 96-Core |
| o1e:S_low:25:50 | 343 | EPYC 7763 64-Core |
| o1e:S_low:125:150 | 329 | EPYC 7763 64-Core |
| o1e:S_low:175:200 | 309 | EPYC 9V74 80-Core |
| o1e:S_low:0:25 | 307 | EPYC 9V74 80-Core |
| o1e:S_low:150:175 | 291 | Xeon 6975P-C |
| o1e:S_central:175:200 | 240 | Xeon Platinum 8370C |
| o1e:S_low:50:75 | 176 | EPYC 9V45 96-Core |
| o1e:S_central:75:100 | 165 | EPYC 9V74 80-Core |
| o1e:S_central:125:150 | 150 | EPYC 9V74 80-Core |
| o1e:S_central:150:175 | 138 | Xeon 6975P-C |
| o1e:S_central:0:25 | 131 | Xeon 6975P-C |
| o1e:S_central:100:125 | 121 | EPYC 9V74 80-Core |
| o1e:S_high:150:175 | 115 | Xeon Platinum 8370C |
| o1e:S_high:175:200 | 115 | Xeon Platinum 8370C |
| o1e:S_central:50:75 | 94 | EPYC 7763 64-Core |
| o1e:S_high:125:150 | 88 | EPYC 7763 64-Core |
| o1e:S_high:75:100 | 88 | EPYC 9V74 80-Core |
| o1e:S_high:0:25 | 87 | EPYC 7763 64-Core |
| o1e:S_high:25:50 | 85 | Xeon 6975P-C |
| o1e:S_central:25:50 | 77 | EPYC 9V45 96-Core |
| o1e-point | 76 | Xeon 6975P-C |
| o1e:S_high:50:75 | 74 | EPYC 9V74 80-Core |
| o1e:S_high:100:125 | 61 | EPYC 9V45 96-Core |
| plan (feasibility map, named schedules, the unit lists) | 37 | EPYC 7763 64-Core |
| merge | 21 | EPYC 7763 64-Core |

## CPUs drawn (31 jobs)
EPYC 9V74 80-Core 10, EPYC 7763 64-Core 9, EPYC 9V45 96-Core 5, Xeon 6975P-C 5, Xeon Platinum 8370C 3
