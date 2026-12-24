# 239c: the political-success boundary at 1,000 paths

**EXPLORATORY, like 217c: one schedule, `median_mid`, household arm, no model change, no central x named.**

## Result

On the household arm (E0, n 3, p 0.75, o 20 bp, the 217c schedule) political success crosses 75% at **x = 2.26% (95% interval 2.21 to 2.31%)**, from three independent seeds of 1,000 paths each (3,000 paths pooled). The 200-path screen bracketed it between 2 and 5% (stage 1) and 2 and 3% (stage 2); the interval is now about a tenth of a percentage point wide.

How the number is built (`analyse.py`): the pooled political-success share at the nine x is interpolated linearly between the two grid points that bracket the first downward crossing (2% at 81.8% and 2.5% at 68.6%). A PCHIP interpolation over the whole grid gives 2.254, so interpolation adds about 0.002. The interval is a path bootstrap (4,000 resamples, paths resampled within each seed and jointly across x, because the same market paths run at every x of a seed); every resample crossed. A pointwise Wilson band, which ignores that shares at different x move together, gives 2.20 to 2.31, the same.

Around the boundary, per 1,000-path seed and pooled:

| x % | seed 1 | seed 2 | seed 3 | pooled success % (95%) | fund failure % | T six 0.9, median (P10 to P90) | fill year |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 2 | 83.0 | 81.0 | 81.3 | 81.8 (80.3 to 83.1) | 0.00 | 50 (49 to 52) | 6 |
| 2.5 | 70.6 | 67.0 | 68.1 | 68.6 (66.9 to 70.2) | 0.00 | 41 (40 to 43) | 6 |

At the boundary the six taxes reach 0.9 replaced in about 41 to 50 years (the two bracketing points; not interpolated), the fund fails on no path, and both reserves fill in year 6 (P10 5, P90 8) at every x. Every x of the run (1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 10) is in `tables.md`.

## Seeds compared

The three single-seed boundaries are 2.323 (the 217c seed, 20261118), 2.214 (20261125) and 2.239 (20261202): SD 0.057, against a bootstrap SE of 0.048 for one 1,000-path boundary. At each of the nine x the three seed shares agree (chi-square, 2 d.f., p from 0.21 to 0.90; none below 0.05; summed chi-square 13.1 on 18 d.f.). The SD of the three shares averages 1.04 points against a binomial SD of 1.15 for one 1,000-path share. So the seed-to-seed spread is path noise, not a separate seed effect, as far as three seeds can say. The 217c seed's 1,000 paths are a fresh draw, not an extension of its 200 (`ar1_paths` draws all paths year by year), so seed 1 is not special.

## 200-path points against the 217c table

The driver reproduces the 217c household points exactly at 200 paths and the 217c seed: 0 differences in 6 of 6 points (`repro217_points.json`), so the wiring is the 217c wiring. Against the pooled 1,000-path values, with a 217c count taken as unusual if its exact binomial p is below 0.05 under the pooled share:

- Political success: **8 of 8** points agree (E0 x = 1, 2, 3, 4, 5, 10; E1 x = 1, 2); smallest p 0.14 (x = 1: 99.0 against 99.7), the largest gap 3.8 points (x = 3: 54.0 against 57.8, p 0.28).
- Fund failure: **8 of 8** agree; smallest p 0.08 (E0 x = 4: 1.0 against 0.23).
- T six 0.9 median year: 8 of 8 within one year (equal in all 8).

The test treats the pooled share as exact (it has 3,000 paths of its own), so it is slightly lenient.

## E1, the limit case, at x = 1, 1.5 and 2

Political success is 0% at all three x and all three seeds, as in 217c (every E1 path ends in political failure). Fund failure is 8.8% pooled at each x (95% 7.8 to 9.9; seeds 8.4 to 9.1), all of it refunds left unpaid; the six taxes reach 0.9 replaced at a median of year 8, 2.6 to 2.8% of paths never do. The 217c 200-path figure was 6.5% (13 paths); 1,000-path value 8.8% is within its noise (p 0.32). The fund failure share stays far under the 75% closure line (a share above 25% would fail it).

## Size and time

Two workers on 2 cores. Per point (one `core_run` and the 217c, 231c and 233c series): mean 7.7 s, range 7.1 to 8.7 s over 36 points. Per seed (12 points): 47, 46 and 48 s. Whole run 141 s. The analysis (`analyse.py`) takes about 20 s.

Files, 2.7 MB in all (limit 10 MB): `boundary_points.json` (settings, aggregate measures, seconds), `boundary_paths.npz` (a reduced per-path set: political, fund, refund, fill, pause and T records, float32, all 36 points), `boundary_series.npz` (per point, p10 / median / p90 by year for the 217c, 231c and 233c series; the three flag shares as shares; the 233c first-event scalars). The full per-path series are thinned: only the point x = 2.5, E0, seed 20261118 keeps them, every 10th path (100 paths, `full/` keys); no other point keeps per-path series. Per-path series for another point need a rerun (about 8 s).

## What this does not say

- **One schedule** (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), `median_mid`, n 3, p 0.75, o 20 bp. The boundary moves with each: 217c found o = 55 bp pulls x = 2% below 75% (74% at 200 paths), so the boundary is below 2% at that o and above it at 5 bp. 237c may change the calibration; the rerun is 141 s.
- **The interval is sampling error only** (market-return paths, 3,000 of them). It carries no schedule, calibration or model uncertainty, and the household arm is approximate as 216c labels it.
- The three seeds share one model and one calibration; they test path noise, not whether the model is right.
- The grid is 0.5 points wide at the boundary and the crossing is read by interpolation; PCHIP and linear agree to 0.002, but a point at x = 2.25 would pin it directly.
- Political success is over the whole 100 years and "no unmet committed replacement in any year"; it is a screening line (75%), not an acceptable level (`swf-redesign.md` section 11).
- Legacy arm, other schedules and other p, n, o not run (out of scope).

## Reproduce

```
export NPY_DISABLE_CPU_FEATURES=X86_V4
python -I results/239c-boundary/boundary.py --repro --workers 2    # wiring check against 217c, 6 s
python -I results/239c-boundary/boundary.py --workers 2            # the run, 141 s
python -I results/239c-boundary/analyse.py                         # tables.md, boundary.json
```
