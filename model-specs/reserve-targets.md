# The reserve targets as the council's pace lever (320c)

Brief 320c (parked 2026-12-07, run at the author's request 2026-12-09). Sources: `swf-redesign.md` sections 2 to 4 and 6, `pace.md`, 313c's `promise-floor.md`. Nothing here chooses a setting.

## What the targets are
- `A`, the reserve unit (a pound amount a year): `I-D8d` A1 the positive part of this year's net receipts, A2 its mean over the last `I-D8e` = 5 years (central), A3 the mean refund. New (320c): lever `reserve_unit_gdp` = g, A = g percent of GDP in every year (off by default).
- Short reserve `S* = s A` (`I-D8f`, s = 3 central). Long reserve `L* = max(l A, n (D_t + Delta_t))` (`I-D8h` l = 3, `I-D8l` n = 3 central): `D_t` is the revenue already replaced a year, `Delta_t` the next planned step. A step pauses when L is below `p L*` at year end (`I-D8q`, p = 0.75).

## What grows with what
- `D_t` is a share of GDP (the tax's receipts) times the share retired, so the part of `L*` that the replacement drives (`n (D + Delta)`) grows with GDP and with the pace; the floor `l A` follows A, which is the receipts under A1 and A2 and GDP under the new lever.
- `S*` follows A only. It is not tied to GDP unless A is.
- Under A2 the receipts are the WDT's own net receipts: they are not GDP, they fall as a share of GDP while the base is retired (`swf-redesign.md` section 2) and they grow when the stock tax grows.

## What each reserve covers
- S: the year's refunds, paid first and never diverted. A refund scales with the payers' wealth that fell and with the rate at that wealth (`kernel.refund_cap`, `promise_cover`), not with GDP.
- L: the second line for S when S is empty, and the replacement of revenue if WDT receipts fall: the cut taxes' receipts the fund has taken over. That need scales with GDP times the share retired.
- So the author's reasoning (shocks scale with GDP, so the reserves must) holds for L and is tested here for S: the study compares A from the receipts with A tied to GDP at the same average size.

## The lever (320c)
`reserve_unit_gdp` in `levers.json`: `off` (default; today's run, byte for byte) or a number g > 0, percent of GDP. `waterfall.unit_setting` reads it; `waterfall_fund` sets `A = g / 100 x gdp` (it refuses a given A or no GDP); `runner.py` refuses it without the waterfall fund. The run record carries `reserve_unit_gdp` when it is on. A is the same share in every year, so the floor `l A` and `S*` rise one for one with GDP.

## Study
`results/320c-reserve-targets/run.py`: n {0.5, 1, 2, 3, 5} x p {0.5, 0.75, 0.9, 1} x s {1, 3, 6} x A {receipts, GDP}, situations a and b, the 268c council, 200 paths by three seeds, 300 years, tranche levy net 3% of GDP, corporate levy constant, `fund_cost: government` (the lever file's defaults), `promise_cover` 2. Base: n 3, p 0.75, s 3, A from the receipts. g per (situation, seed) is the median over paths of the mean over years 1 to 50 of A2 / GDP on the base cell, so the two arms start at the same size.
- Two readings of the brief: `s` is a multiple of A (the grid of `swf-redesign.md` section 3: s = m / 12 for m months), not months of the refunds; and 313c found no c that holds where c = 0 fails, so "its holding c" does not exist and c = 2, the grid top, which cost the pace least, is used.
- The measures: years saved against the base for the six and the nine, never-share, political failure, paths with an unpaid refund or an unpaid cost, S + L and L* as percent of GDP, the share of started years paused.
