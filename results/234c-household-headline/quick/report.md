# Headline household run, quick size (232c step 0)

Command, from `model/`: `NPY_DISABLE_CPU_FEATURES=X86_V4 python -m model_v3.run --arm household --size quick --workers 1 --run-date 2026-01-01 --out ../results/234c-household-headline/quick`

Run at commit `fd5e28920f001a843294be9b2a7cd62d69eddd4c` (`fd5e289`; main `6b52241` plus one brief-progress commit, documents only, no code or data change). Size quick, seed 20261118, 1000 level 1 paths, 0 level 2 draws, 50 level 2 paths, household arm with market paths ("market-return risk only, refunds and fund draws on", 221c), 5 grid points (median_mid, max_mid, median_low, min_mid, median_high), none failed, 0 of 5 points met their calibration target (all `target_not_met`, as the file records; quick size is for the page, not for acceptance). About 20 minutes on 2 cores with 1 worker. `outputs.json` is the file the dashboard tab reads; the file holds p10, mean and p90 for each range cell and no median. The mean is the status `no_central` wherever the grid points differ; it is a number in 376 of the 1245 such cells, and in all 376 it equals p10 and p90 (every grid point agrees, for example M1b at 2.82).

Paths left out of cells: O2 2 (the 2 `n_left_out` cells), O5 10 (10 cells). 12 cells in all carry `n_left_out`.
