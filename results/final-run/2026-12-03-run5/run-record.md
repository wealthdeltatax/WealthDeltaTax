# Full split run 5: all five grid points, market paths (guru read, 2026-12-03)

- Run: [47048793126](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/47048793126), workflow_dispatch, 241c fix on `main` (`arm.py` `dead = |N0| <= 1e-7`), size final (`run_final_size`), market paths.
- **Split wall time: 26 min 15 s** (run 4: 23 min 3 s). **Job seconds: 7,487** (run 4: 6,686). Different CPUs; not a paired comparison.
- Merged file read with `read_run_id` (run 47068606749, job 144121962915): `outputs.json` sha256 `c8ead270f55d3a0caebb3d6ed9e7cfa00cbf344557ae2127270f9b506d1b20bd`; validator PASS, 0 errors, 12 warnings.
- Status: provisional; not the first official run.

## What is different from run 4
- **All five points are present** (`failed: []`); run 4 lost `max_mid` and `median_high` to the I1 identity failure (cap dust reinflated 1e8-fold; fixed by 241c).
- **0 of 5 points met their target** (run 4: 0 of 3).
- Cells are ranges across five points, not three, so many cells differ from run 4 (434 differ); that is the wider range, not a change of method.
