# The rough size: time and noise (brief 190c)

Typical lever change (median swing of the 2 tier 1 inputs with a nonzero swing, of 40, on M1 at S_central in the quick tornado): 1.260 points of GDP. **Rule proposed in the brief:** the rough path count is the smallest n where the standard deviation across seeds of every named output is under a quarter of that change. **Result: the standard deviation is exactly 0 at every path count and seed tried, so the rule is met at the smallest count and `rough` uses 20 paths.** The household arm does not read the level 1 path draws (every path gives the same value: P10 = mean = P90), so neither the path count nor the seed can move its numbers; the legacy arm does read them, so `rough` refuses `--arm legacy`.

## Time

| run | size | paths | workers | seconds |
|---|---|---|---|---|
| time-rough-serial | rough | 200 | 1 | 125 |
| time-rough-2core | rough | 200 | 2 | 96 |
| quick-central | quick | 1000 | 2 | 280 |
| final-rough-serial | rough | 20 | 1 | 96 |
| final-rough-2core | rough | 20 | 2 | 52 |

## Noise: standard deviation across two seeds (20261118, 20261119) of the named values at S_central, 20 paths; 200 paths at one seed gave identical values too (and so did quick, 1,000 paths)

| paths | seeds | O1_M1_mean | O1_M1_p10 | O1_M1_p90 | O1f_mean | O2_overall_mean | O2b_overall_10_mean | O2c_overall_25_mean | O3_mean | O4a_overall_mean |
|---|---|---|---|---|---|---|---|---|---|---|
| 20 | 2 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

Quick, central point, 1,000 paths, seed 20261118, same parts: O1_M1_mean 1.0686, O1_M1_p10 1.0686, O1_M1_p90 1.0686, O1f_mean 0.0000, O2_overall_mean 0.1860, O2b_overall_10_mean 6.2333, O2c_overall_25_mean 0.1000, O3_mean 18.9411, O4a_overall_mean 6.9148

## Rough against quick (difference of the mean of the rough seeds from the quick value, in noise sds of the rough runs)

| paths | O1_M1_mean | O1_M1_p10 | O1_M1_p90 | O1f_mean | O2_overall_mean | O2b_overall_10_mean | O2c_overall_25_mean | O3_mean | O4a_overall_mean |
|---|---|---|---|---|---|---|---|---|---|
| 20 | +0.0000 | +0.0000 | +0.0000 | +0.0000 | +0.0000 | +0.0000 | +0.0000 | +0.0000 | +0.0000 |

## Where the time goes (serial, one run each, split by wrapping the calls)

| paths | total | feasibility map (20-path tornado draws, 9 grid points) | level 1 (3 schedules) |
|---|---|---|---|
| 20 | 91.7 s | 55.8 s | 35.7 s |
| 200 | 149.3 s | 56.5 s | 92.6 s |

The map is the floor: 56 s whatever the paths. A run under a minute serial would have to take the named schedule from an earlier map (a different method; not done).

Not compared: the F1 closure share (OF1 is pending, so it is not in outputs.json) and `replacement time` (not an id in outputs.yml); the author should say which output that is. Tornado and O1e root are not run by rough (no named output needs them); the brief listed them as candidates.
