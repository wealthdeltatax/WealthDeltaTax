# 427c pre-run-10 report

Tree: `origin/main` at c2eafec7 (433c merged, lien on by default), plus only the files of this branch (`results/pre-run-10/`, one workflow, the progress file); no model file changed. Stage S1 (items 1 and 2, read only). S2 and S3 below are not yet done.

## S1 item 1: the base reproduces itself: PASS
- **Neutral counts and the 423c cells, lien off** (run 50037842650, the 433c S4 driver re-run on main): a breach 15.1%, a neutral 212 and 2, b breach 0.5%, b neutral 184 and 0; wanted the same; `early_ok` true, no failed job.
- **433c S4's lien-on base**: all 78 rows by 106 columns of `cells.csv` equal the committed `results/pension-lien-default/base-cells.csv` to 1e-9 relative, except the `seconds` column (wall time); `tables.md` is identical apart from the wall time line.
- **One stored run 9 cell, lien off** (run 50038089638, `repro_run9.py`): `unreactive_pair` in a at x 5, in b at x 5, and in a at x 40, seed 20261118, 1,000 paths, 300 years, against the 28 fields of each stored row of run 49184342133 (brief 392c): 0 differences in all three cells.

## S1 item 2: pins and tests fresh: PASS
`standard-checks` on PR 249 (run 50038150287, head 9c5f45e5) took the heavy path, not a gate skip: suites, the model suite without convergence and split (byte-equality tests on, `EQUALITY: true`), the quick 20-path run, the lever smoke (58 of 58 entries), the agent documents and the tripwire (`TRIPWIRE: true`); all green. No pin was recaptured.

## Status
S1: no failure and no difference. Next: S2 (items 3 and 4), then S3.
