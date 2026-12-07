# 294c tables

The full tables are stored with their runs; this file lists where each is.

| table | file | run |
|---|---|---|
| S1 grid: M2 by shape, ran/not ran, probe | `stage1-run47669906431/tables.md` | 47669906431 |
| Tau_0 that gives each target M2; ceiling versus the bound; probe; pace and the 75% line; adversary | `stage2-run47671677247/tables2.md` | 47671677247 |
| Decile table, erosion, replacement times at x 10 and 20, both phase-two multipliers | `stage3-run47700724647/a/tables3.md` | 47700724647 (stage3a) |
| Same as S2 for `tau_m` 1.25 and 1.5; the I1 stand-in check | `stage3-run47700724647/b/tables2.md`, `checks3.json` | 47700724647 (stage3b) |
| Break probe on `arm.py` as on main | `stage4-run47772428539/tables4.md` | 47772428539 |

## Ceiling per `tau_m` (M2, % of start-of-year wealth a year; lower bounds, box edge)

| tau_m | regime | a | b | bound (tau_m x 4.3%) |
|---:|---|---:|---:|---:|
| 0.7 | taxation of gains | 3.52 | 4.02 | 3.01 |
| 0.9 | taxation of gains | 4.39 | 4.93 | 3.87 |
| 1.0 | taxation of gains | 5.02 | 5.51 | 4.30 |
| 1.1 | redistribution of wealth | 5.46 | 5.91 | 4.73 |
| 1.25 | redistribution of wealth | 6.14 | 6.47 | 5.38 |
| 1.5 | redistribution of wealth | 7.10 | 7.30 | 6.45 |

## The 75% line, situation a, `tau_m` 1.0, mid shape (x at which success falls under 0.75; S2, 1,000 paths by 3 seeds)

| target M2 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|
| 75% line x | 22.0 | 36.8 | 64.8 | 68.7 |
