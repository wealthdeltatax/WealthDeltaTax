# Full split run 4: first final-size run with market paths (guru read, 2026-12-02)

- Run: [46885921300](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/46885921300), workflow_dispatch on main, SHA 465687b6530724b9616443968b858f313a98eeed (221c part B and 234c merged; none of 235c to 240c), size final (`--size final`, never `--final`; `run_final_size` only, no accept or converge). Started 12:54:51Z, ended 13:17:59Z.
- **Split wall time: 23 min 3 s** (run 3, fixed gains: 10 min 57 s). **Job seconds: 6,686** (run 3: 6,560). Longest unit: point:median_mid 1,328 s (run 3: 611 s); longest O1e batch 132 s (run 3: 415 s). The longest point job doubled; the O1e batches shrank. Different CPUs, so not a paired comparison. The five point jobs: median_mid 1,328 s, median_low 1,080 s, min_mid 1,069 s, median_high 552 s, max_mid 508 s (the last two failed I1, see below).
- Merged file read with `read_run_id` (run 46890175463, job 143491840466): `outputs.json` sha256 `be094ae4910d3214f0e09c5a7555171f7c634ee40c92858468d45a56b0443604`, 385,378 bytes; validator PASS, 0 errors, 12 warnings (the V10 OP6 series notes).
- Status: provisional; not the first official run.

## What is different from run 3
- `gains`: "market paths: market-return risk only, refunds and fund draws on" (run 3: fixed gains).
- **0 of 3 points met their target** (run 3: 2 of 5). Shortfalls are in the targets table of the file: consumption tax reached 0.149 of 0.250 at median_mid, 0.147 of 0.167 at median_low, 0.135 of 0.199 at min_mid; stock wealth tax 0.176 of 0.250 at median_mid.
- **Two of the five grid points failed the I1 identity**: `max_mid` and `median_high`: "I1 fails: the book's family value is not the class total, or its pension is not the pension balance" (`runner/arm.py` `_check`, tolerance 1e-9 relative, 1e-12 for pension). The file is therefore a range over three points only (`median_mid`, `median_low`, `min_mid`). Run 3 had no failed point. 221c part B's 1,000-path survey did not hit this (largest account residual about 7e-10 against the 1e-9 tolerance).
- O1e: the S_central ends at -0.32 and -0.73 (years 0 to 15), S_low -0.05 and -0.23, S_high 2.41 and 4.22 (first point only, market fund return).

## Headline cells (all schedules S_low, S_central, S_high; p10 to p90)
- O3 (lifetime rate on gains, %): 10.9 to 20.1; 18.3 to 34.9; 53.3 to 100.
- OP3 (cumulative shortfall, % GDP): 12.2 to 184; 32.4 to 339; 170 to 352.
- O1 M1 long horizon, S_low: -2.93 to 0.18 (% GDP). M1a long: 0.36 to 2.45; 1.07 to 3.55 (short, S_central); 4.25 to 13.4 (short, S_high).
- OP6 (S_central, reserve fill, years 10/25/50/100, % of target): 23.4 to 48.2; 23.1 to 54.8; 19.2 to 60.6; 18.3 to 78.5.
- O8: all cells `reform_not_defined` (known).
