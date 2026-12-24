# Run 9: the S2 plan (brief 392c)

By `code`, 2026-12-13. The job list for the run is built and weighed; **no part is dispatched**. Dispatch waits for the guru to say 389c S2 is read (the run starts from the rebased pack) and the run 9 predictions are committed. The guru reads the 397c cell list below before dispatch.

`python -I results/292c-headline/run.py --mode dry --plan --suite run9` prints the plan and every arm cell; the default suite (`288c`) is run 8's plan, unchanged (1,232 weight; `SEC_PER_WEIGHT` now 90, so its estimate reads 116 minutes a part, run 8's real parts were 107 to 126). `tests/model/model_v3/test_headline_plan.py` pins the rate, run 8's plan, the run 9 counts and the refusal to run.

## The plan, four parts
| Block | Cells | Weight |
|---|---|---|
| Grid cases, 2 situations x 7 paces (5, 10, 20, 30, 40, 50, 70) x 4 levies | 56 | 655 (reference case 10,000 paths, the others 10,000 as run 8) |
| Ribbons (as run 8; the pace ribbon keeps run 8's four paces) | 166 | 498 |
| Cube (30 cells a pace) | 210 | 630 |
| Arms (below) | 152 | 456 |
| **Total** | | **2,239** |

Four parts of about 560 weight (559.8): about 210 minutes (3.5 h) a part at 22.5 s of wall a weight, 1.7 times under the 355-minute cap (the guru approved this plan, 2026-12-13 night, with two changes, both in). One part is dispatched and read first. The 399c arm (PR 194 merged) is in at 18 weight, under the 100 allowed; the Needs `~399c` is dropped.

## The arms (N1 only; each cell 3 seeds x 1,000 paths = weight 3; seeds 20261118, 20261125, 20261201 as run 8)
| Arm | Setting | Cells | Weight |
|---|---|---|---|
| `unreactive_pair` | run 8's unreactive council on the same 3-seed paths, so each council cell has an exact pair | 14 (x 7 paces x 2 situations) | 42 |
| `council` | the proactive control (364c base: levels 5, runway bands 10 to 30, k 3) at lag 0, 1, 3 | 42 |
| `council_threshold` | the threshold as the second control beside the pace control (386c base design, lag 0) | 14 |
| `descent` | the threshold descends, unreactive: 200 years to £600,000 and 50 years to £300,000 (385c's two kept) | 28 |
| `fund_cap_gdp` | 391c release under the base control at lag 1, caps of 2 x and 5 x GDP at x 10, 20, 30; the uncapped cell is the `council` lag 1 cell | 12 |
| `schedule_397` | run 8's unreactive council with 397c's schedule (list below) | 36 |
| `rate_control` | 399c's lever (`rate_control`) on the pace control at lag 1: N1, both situations, x 10, 20, 30, at the lever's defaults (below); the unreactive pair is `unreactive_pair` | 6 |

## The 397c cell list (for the guru to read)
Rule from the ruling: from 397c's control-authority table keep the cells that moved the breach share most (`k_ln` and the threshold; `tau_m` is not worth a cell), on the flat-0.1 and as-built curves, N1, both situations, x 10 and 20, at most 150 weight, no steps. Shape ids are 397c's (`results/397c-schedule-authority/run.py` `shapes()`); breach shares are 397c's 3,000-path reads at x 10, as built, in situation (a), for orientation (in (b) every as-built cell is under 2%, so those cells test the failure-free side).

| Shape id | Curve | What changes against the default | Breach % in (a), x 10 |
|---|---|---|---|
| `default` | as-built logistic (tau_0 0.04, tau_m 0.9, k_ln 1, threshold £150,000) | none (the reference; equals run 8's cell at 3,000 paths) | 14.6 |
| `k_0.5` | as-built logistic | k_ln 0.5 (the steepest loss: breach 26.8) | 26.8 |
| `k_2` | as-built logistic | k_ln 2 | 6.9 |
| `k_4` | as-built logistic | k_ln 4 | 3.9 |
| `end_75k` | as-built logistic | threshold £75,000 | 6.9 |
| `end_300k` | as-built logistic | threshold £300,000 | 25.3 |
| `flat_0.1` | flat 0.1 (the lowest-take curve) | the curve | 28.0 |
| `flat_0.1_end_75k` | flat 0.1 | threshold £75,000 (the guru's change) | not measured |
| `flat_0.1_end_300k` | flat 0.1 | threshold £300,000 (the guru's change) | not measured |

Nine shapes x x 10 and 20 x 2 situations = **36 cells, 108 weight** (under 150; the guru added the two flat-0.1 crossings, +24). Reading kept: I read "as-built" as 397c's `asbuilt` kind (the curve as written, no matched M2).

## The 399c arm: the reference setting
399c's S2 note names no reference setting (its S3, the driver and report, waits for the 397c report), so, as the ruling says, the middle of the lever's range: `m_lo` 0.75, `m_hi` the cap (1 over the top rate), 6 steps, `r_low` 20, `r_high` 40 years of runway, lag 0, ewma 1, dwell 0, up on. It runs beside the pace control at lag 1 (the council that watches). The cell is read against `unreactive_pair` and against the `council` lag 1 cell. `RATE_REF` in `results/292c-headline/run.py` holds it; a run cell takes it as `ctx.rate`.

## What S2 had still to do before dispatch (done on branch code/392-arms: arms wired, `suite` input, dry smoke 49165817570)
1. **Wire the arms to run.** `ARMS_WIRED` is False and `job()` raises for kind `arm`; the run refuses (`--suite run9 --mode full`). Each arm reuses its study's driver as a call (364c `results/364c-proactive-council/run.py` `with_control`, 386c `THR` and the pace control, 385c's descent, 391c `fund_cap_gdp`, 397c `run_chunk`), written into the run's `frag` records and the merge. The wiring is code I can write and check on Actions without a part (`--smoke` of the arms), so it need not wait for the predictions.
2. **The workflow** `headline.yml` takes a `suite` input and passes `--suite` and `--confirm-full 392c`.
3. **The merge and run record** read the arm cells (an `arms.csv`, one row a cell) beside the grid; the run record has a section for each prediction.
4. 399c: the arm only if PR 194 merges before part 0.

The 20-year line is drawn from the output (the six first-retired need at least 6 x ceil(100 / x) years, so x of about 34 or more), not run.
