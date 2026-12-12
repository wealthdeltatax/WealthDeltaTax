# The proactive council: design note (brief 364c, stage 1)

Written by `code`, 2026-12-12, for the author and the guru. No model change in this stage. Everything marked **assumption** is a choice the brief left to code and is open to the author's word; none changes the brief's rulings.

## 1. What the council sees and does

The control is one signed pace `f_t x`, with `x` the swept cap (5, 10, 20, 30 a year) and `f_t` a level of the menu in [-1, 1]. Positive: a planned cut as today, scaled by `f_t`. Negative: a reinstatement of retired taxes at `|f_t| x`. Zero: hold.

**Information.** The year's observation, taken in step 4 of the waterfall after the short reserve is restored and before the replaced revenue is paid, is three numbers: the cash the year's receipts leave `c_t`, the long reserve `L_t`, and the council's own record `D_t` (revenue of taxes already cut). The council has no other input: not the growth rate, not the asset return, not the situation label, not the path ahead. Test: two runs that agree on `(c, L, D)` up to year `t` and differ afterwards have the same levels up to year `t`.

**Runway** (years `L` covers the structural gap). `gap_t = D_t - mean(c over the last k observed years)`, `R_t = L_t / gap_t` when the gap is above 1e-9, else `R_cap` (200 years); `R_t` is clipped to `R_cap`. `k` is swept (1, 3, 5).

**Lag.** The level of year `t` is chosen from the runway observed in year `t - lag` (`lag` 0, 1, 3). Before year `lag` there is no observation and the council reads `R_cap` (nothing is retired then: the fill rule has not started the cuts).

**Smoothing** (anti-oscillation 2). EWMA of the lagged runway, `alpha = 2 / (e + 1)`, first value the first observation; `e` = 1 is off (the runway as seen, bit for bit).

**Menu and bands.** `levels` odd (3, 5 or 9), `h = (levels - 1) / 2`, level index `j` in `-h .. h`, `f = j / h`; 0 always present. With `R_low` 10 and `R_high` 30 (the 382c lead times: runway under 30 fires before the breach in every late-breach path, under 10 about 10 years ahead; both swept in the study) the signal is
`sigma = clip(2 (R - R_low) / (R_high - R_low) - 1, -1, 1)`.
**Dead band** (anti-oscillation 1): half-width `dead` in [0, 1); `sigma' = 0` when `|sigma| <= dead`, else `sign(sigma) (|sigma| - dead) / (1 - dead)`; `dead` 0 is off. The raw band level is `j* = sign(sigma') floor(|sigma'| h + 1/2)` (half rounds away from zero).
Hand case, 5 levels, no dead band, `R_low` 10, `R_high` 30: `R <= 12.5` gives -2 (full reversal; so does every `R <= R_low`); `12.5 < R <= 17.5` gives -1; `17.5 < R < 22.5` gives 0; `22.5 <= R < 27.5` gives +1; `R >= 27.5` gives +2 (the top; so does every `R >= R_high`). With `dead` 0.5 the zero band is `15 <= R <= 25`.

**Limits** (anti-oscillation 3 and 4), applied in this order to `j*`:
1. *Step limit* `step` (levels a year, None is off): `j = clip(j*, j_prev - step, j_prev + step)`. The first level is `j*` unlimited.
2. *Minimum dwell* `dwell` (years, 0 is off): a **direction change** is a year in which the level's sign is the opposite of the last non-zero level's sign (passing through 0 is not one). After a direction change in year `t`, the level is held in years `t + 1 .. t + dwell`.

**Effect of the level.** `f > 0`: the planned step of the rule with `x` replaced by `f x` (every order, pace and carry setting as today). `f < 0`: `Q = |f| x S_m` pounds, `S_m = sum of m_k b_k(t)` over the phase-one taxes and the phase-two taxes with `phi_k > 0` (the pounds a forward step of the same size takes), capped at `D_t`; spread **pro rata to each tax's retired receipts**, so `phi_k` falls to `phi_k (1 - Q / D_t)` (**assumption**: no tax is reinstated before another, so an ascending order is undone in proportion, not in reverse). The reinstated receipts come back **at the original rate at once** (**assumption**, the author's): the reversal is made in the same year, before `D_t` is paid, so the fund pays that much less this year; a cut, as before, bites from the next year. A reversal is never held back by the pause rule (it asks the fund for nothing). Phase two closes again when `Phi_six` falls below `theta`, by the rule's own test.
Extra cuts (cases E1 to E3) and the fund cap (`fund_cap`) add speed the control cannot cap: with the control on the extra-cut case is E0 whatever the input row says (recorded) and `fund_cap` must be off (an error otherwise). The 288c point runs both off.

Off: no `council_control` key in the lever, every number as before (the spec default is `None`, the hook's `observe` returns at once, `x` stays the python float).

## 2. Stable

Per path and year, `ok_t` = the cuts have started and the level equals its band level (`j_t = j*_t`: the runway sits inside the band of the level the council holds). **Stable from year T**: for `w` consecutive years from `T` (default `w` = 10; 5 and 20 read from the same series) the level is one value `c` and `ok` holds. The first such `T` is the stable year; none within the horizon is **right-censored** at the horizon, never "never". Reported with the level `c` (top: still cutting; 0: holding; negative: giving back) and the retired share `phi*` (six and nine) at `T`.
A stable window can be a quiet stretch of a path that later moves. So a second read, **settled from year T**: `ok` and an unchanged level in every year from `T` to the horizon, with at least `w` years of it (a level that last changed in the final `w` years is right-censored, not settled; added by code after the first study read, which counted a change in the last year as settled). The settled year is the stronger statement; both are in the study.
Hand case (`w` 3): levels `0 0 1 1 1 1 -1 -1 -1`, bands `0 1 1 1 1 0 -1 -1 -1`, started from year 1: `ok` is `1 0 1 1 1 0 1 1 1`; the run of equal level with `ok` ends year 2 at 1, year 5 at 3: the stable year is 3 (window 3 to 5), the settled year is 7 (years 7 to 9 are `ok` and unchanged; year 6 is not).

## 3. Records and outputs
Per path: the level, the raw band level, the smoothed runway, the runway as observed, the pounds reinstated, each year. From them: share of started years at each level (esp. the top); years reversing; revenue reinstated (total, % of GDP-years); level changes and direction changes per path; flip rate = level changes per started year; max L/GDP and max gap as in 288c; stable and settled year, time from launch and from the start of replacement, share stable by 100 and 300; `phi*`. Every cell sits beside 288c's unreactive cell for the same case (run 8). No setting is chosen; the result is the frontier retired share against time to stable and reversal effort, not the failure share (a council that can reverse always can retire nothing).

## 4. Stages
S2: the lever `council_control` (`levers.json`, register, `pace.md`), `Replacement.observe` and the call in `waterfall_fund` (a `hasattr` test, so `NoHook` and every other hook are untouched), tests of each part, the smoke entry, the budget row, the tripwire re-pin if only `levers_sha256` moves. S3: study driver over the 288c grid (x 5, 10, 20, 30 by N1 to N3, both situations, lag 0/1/3, `levels` 3/5/9 and the anti-oscillation settings as one-at-a-time rows from a base control), on Actions.
