# O1e batches: does a different layout shorten the final run? (brief 201c)

**Result: no layout change is needed. Since 195c the O1e batches are off the critical path under the current layout (24 batches of 25 draws, `--batch 25`): the longest batch is about 6 to 12 minutes, the longest point unit 32 minutes. A layout change gains nothing in the simulation, and `--batch 50` would lose 5 to 25 minutes. Nothing is implemented; nothing needs the author except an optional ruling in section 5.** Measurement and simulation only; no model, workflow or test file is touched.

## 1. Cost model, and the draw mix measured (not assumed)
A draw costs 13 evaluations when the short-window M1 changes sign between mean 0 and 15 (2 end points, then 11 bisection steps to tol 1e-2) and 2 when it does not (`breakeven`, `sweeps.py`). I measured the two end points of **every final-size draw** (200 draws per schedule, 1,000 paths each, seed 20261118, median_mid under the market fund, the named schedules of `results/194c-evidence/named-final.json`; script `model/studies/run-cost/o1e_draw_kinds.py`, data `201c-batches/draw-kinds.jsonl`; 2.9 to 3.2 s per evaluation here, 2 cores):

| schedule | draws with a root | cost, evaluations | share of the three |
|---|---:|---:|---:|
| S_low | 157 of 200 (79%) | 2,127 | 64% |
| S_central | 35 of 200 (18%) | 785 | 24% |
| S_high | 0 of 200 | 400 | 12% |
| total | 192 | 3,312 | |

So the brief's premise needs a correction: since 194c S_central has **no root at the point** (the o1e-point), but **35 of its 200 draws still bracket one**; only S_high is free of roots. The old run's S_central and S_low batches were the same spec (equal-sized batches 1,119 to 3,038 s and 1,249 to 2,967 s); now S_central is a quarter of the work.

Time of a batch job = a set-up of about 100 s plus the makespan of its draws on 4 workers (`--workers 4`, `pmap`) times the evaluation time, times the chip. Calibrated on the 181c record (old code): the fastest S_high batch (25 x 2 evaluations, 14 per worker) took 263 s and the fastest all-root S_low batch (91 per worker) 1,119 s: set-up 100 s, evaluation 11.6 s on the fastest chip. 195c made an evaluation 3.5 times cheaper (195c measured 3.54x). On the 9V74: 4.95 s per evaluation.

## 2. Batch cost and layouts (9V74; longest batch; sum of job seconds of the O1e batches, which is runner time)
| layout | jobs in the run | longest batch | sum of batch job seconds | needs |
|---|---:|---:|---:|---|
| current: 25 per batch (8 per schedule) | 31 | 496 s | 6,941 | nothing |
| `--batch 50` (4 per schedule) | 19 | 807 s | 5,533 | the `--batch` value in the workflow (6 places) |
| `--batch 13` | 55 | 357 s | 9,776 | the same |
| `--batch 10` | 67 | 293 s | 11,135 | the same |
| weighted, at most 60 evaluations per worker (draws sorted by schedule in order, a batch ends when it reaches the target; S_high in 3 to 4 batches, S_low in about 11) | 23 | 397 s | 5,879 | **the author**: a different batch size per schedule changes the unit list (`o1e:S:A:B` ranges) and the plan |
| weighted, at most 91 | 19 | 550 s | 5,489 | the same |

The sum of batch job seconds was 34,228 in the 181c run: about 6,900 now (5.0x less, from 195c's 3.5x and the 194c change of S_central; see caveat 3).

## 3. Wall time (simulated, 3,000 trials per row; 20 concurrent jobs, jobs started in the order points, o1e-point, batches; chips drawn with the frequencies of 199c)
Jobs: plan 202 s, the five point units at their 181c times (1,431 to 1,935 s), o1e-point, the batches, merge 21 s. Chip factors against the 9V74: 7763 slow, 9V74 1.0, Xeon 6975P-C 0.85, 9V45 0.67, 8573C 1.0. The brief gives 1.5x for the slow chip; the 181c batches ran 2.85x apart (263 to 565 s for identical S_high batches), so the table gives the brief's 1.5 and the observed 2.0.

| layout | old code (181c batches), slow 1.5 | slow 2.0 | with 195c, points as in 181c, slow 2.0 | with 195c, points 0.6x (193c), slow 2.0 |
|---|---:|---:|---:|---:|
| current: 25 | 39.5 min | **51.0 min** | **36.0 min** | **23.1 min** |
| `--batch 50` | 62.5 | 79.2 | 36.0 | 28.7 |
| `--batch 13` | 36.1 | 40.2 | 36.0 | 23.1 |
| `--batch 10` | 36.3 | 40.5 | 36.0 | 23.1 |
| weighted, 60 | 36.8 | 43.7 | 36.0 | 23.1 |
| weighted, 91 | 44.7 | 58.2 | 36.0 | 23.1 |

The old-code, slow 2.0 row for the current layout (51.0 min; 95th percentile 53.2) reproduces the 181c critical path (plan + 3,038 + merge = 54 min); the measured wall was 64 min, so the model leaves out about 10 minutes of queueing, job start and artifact steps. Read the table as differences between layouts, not as absolute wall times.

**With 195c the wall time is the longest point unit** (1,935 s on the 8573C) plus plan and merge, 36 min, whichever layout; no O1e batch is longer than 0.4 of it. With the 193c gain on the point units (0.6 as a guess; the hosted full-`quick` ratio was 0.77, the level 1 share of a point is larger), the floor is 23 min and the current layout still reaches it; `--batch 50` is then 5.6 minutes slower because one S_low batch of 50 draws (650 evaluations per worker 4 -> 807 s on the 9V74, 1,600 s on a slow chip) outlasts a point unit.

## 4. What this means
- The batch layout was the right target for the 181c run (3,038 s batch against 1,935 s points); after 195c the roots are 3.5 times cheaper and it is not. **Keep `--batch 25`.** Smaller batches (13, 10) change no wall time and cost 40 to 60% more runner time; larger (50) now hurts.
- To shorten the run further the target is the point units: 1,431 to 1,935 s, five jobs, never split further (the design's rule). 193c (level 1 at one path) is that lever and is already merged; a new final record (the 181c record is stale against 152c, 193c, 194c and 195c) would show the new point times.
- Weighted batches are the only layout with a small saving in runner time (5,500 to 5,900 s against 6,900) and would need the author's ruling on the unit list; their wall-time effect is nil.

## 5. What needs the author (optional)
1. Nothing is required. If a per-schedule batch size is wanted anyway for runner minutes (about 1,000 to 1,400 s of runner time, 15 to 20%), it changes the unit list: say so and a code brief will do it.
2. The 181c baseline is stale (it predates 152c, 193c, 194c, 195c): a new first final run would give the real batch times, with the CPU per job in the summary (199c's suggestion), which this model could then be fitted to.

## Caveats
1. One seed of draws, one point (median_mid) and one machine for the draw kinds; the sign pattern is a property of the draw table, which is fixed by the seed.
2. The simulation's evaluation time rests on two points of the 181c record (a fast S_high batch and a fast S_low batch) and 195c's 3.54x; hosted evaluation times after 195c were not measured. A 1.5 times slower evaluation changes no row of the last two columns (the longest batch would be 550 s on the 9V74 against a 1,935 s point).
3. "Sum of batch job seconds" compares a model with the 181c record (34,228 includes the o1e-point and chips mixed); the order of magnitude, not the digit, is the claim.
4. Queueing outside the model (about 10 minutes in the 181c run) is not simulated; it does not depend on the layout beyond the job count, and 55 or 67 jobs would add queue time not seen here.
