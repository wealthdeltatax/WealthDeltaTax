# A flow ceiling on the long reserve's draw: the study (brief 396c, stage 3)

Written by `code`, 2026-12-13. Study run 49115515481 (six jobs, all green; peak memory 2.4 GB a job; numerics pinned `NPY_DISABLE_CPU_FEATURES=X86_V4`); gdp levels from the probe 49113092576 (and 49111089137). Data: `data/` (rows `cells_*.csv`, `tables.md`, metas, the probe). The report chooses no setting; every reading is against the unreactive baseline and the stock cap, and the design is `design.md` with the author's rulings (section 9).

## Read this first

**A flow ceiling creates breach years by construction.** A year in which it binds leaves part of the replaced revenue unpaid, and the failure axes count a year with a gap above 0.01% of GDP as a breach. So "ever breach" rises wherever the ceiling binds and reaches 98 to 100% for the GDP-form levels at 5 and 10% of GDP (79 to 100% at 20%); the useful reading is the severity, persistence and runway tiers beside it, and what the council does with the carried remainder.

**The headline:** in no cell does a flow ceiling take a council that fails to a council that does not.
- *Unreactive council.* The ceiling does not cut the ever-breach share (a x20, stock cap none: off 59%, `share` 6% 60%, 4% 62%, 2% 77%, `gdp` 100%), and it makes failures worse once they happen (severity 20+: off 33%, `share` 6% 59%). It only lowers "lowest runway under 5 years" (59% to 22% at `share` 2%), and that is the same failure moved earlier: the fund is no longer emptied because it is no longer paying, and the gap shows from the first capped year.
- *Proactive council (R0, the council as built).* The proactive council without a ceiling is 0 to 1% ever-breach in every cell with no stock cap. Every ceiling tested adds breach years (a x20: `share` 6% 60%, 4% 62%, 2% 77%; b x20: 45, 52, 72%).
- *Proactive council reading the ceiling (R1).* Reading the ceiling cuts what the ceiling costs: severity 20+ and persistence 100+ both fall against R0 (a x20 `share` 4%: severity 56% to 42%, persistence 49% to 19%; a x30 `share` 4%: 76% to 60%, 70% to 28%; `share` 6% at x 30: persistence 0% in both). It does not change ever-breach (the first capped year is a breach under both), and it never reaches the proactive council with no ceiling.
- *With the 5 x GDP stock cap (391c).* The ceiling does not rescue it. With the proactive council the cap alone is 72% (a x10) and 73% (b x10) ever-breach, then 3% (a x20), 7% (b x20), 0% (a x30) and 1% (b x30); every flow row with the cap is at 81 to 100%. Under the unreactive council the cap alone is already 100%. The one change a ceiling makes is a lower "runway under 5 years" share in the x 10 cells (a x10 proactive: 84% to 0 to 6% at the tight levels), the same move from empty fund to chronic gap.

## What the cells are (and one check)

Situations a and b, x 10, 20 and 30, levy N1, 1,000 paths, 300 years, seed 20261118 (the 288c grid, as 364c and 391c). Per cell: control (unreactive, proactive R0, proactive R1) x stock cap (none, 5 x GDP, release `replace`) x flow rule (off; `share` 2, 4, 6% of L; `gdp` 5, 10, 20% of GDP; `smooth` k5 2, 4, 6% of the mean closing L; `smooth` k3 4%): 64 settings. R1 has no flow-off row (it equals R0 there).

**Levels.** The `gdp` levels come from the probe (the draw toward the replaced taxes as a share of GDP): zero for about the first 30 years, then 10 to 25% of GDP in later years (started-year P50 0 to 16%, P75 8 to 30%, path maximum 31% = the full replaced revenue). 5, 10 and 20% of GDP sit at about the started-year P40, P50 and P70 of the proactive cells. The author may move them.

**Identity (the acceptance check).** With the rule off, every column of the four flow-off rows of a x10 (unreactive and proactive, stock cap none and 5 x GDP) equals a re-run of 391c's own driver on current `main` (run 49119743029) and on this branch (49119745561), to every column. The rows differ from the 391c report's numbers, and so does the unreactive/proactive uncapped baseline against 364c's: a x10 unreactive ever-breach is 15.1% here against 15.8% in the 391c report, proactive 0.8% against 0.5%, 5 x GDP proactive 72.1% against 69.5%. The cause is not the flow code: 389c (the pack rebased to the real income-tax series, PR 178) was merged between the 391c data and this run, and the 391c driver on `main` gives the new numbers. **The 391c report's numbers are those of the pack before 389c**; the 391c reading does not change in kind (every cap breaks the unreactive council; only a large cap keeps the proactive council near its uncapped result), but its figures should be read from the new data where they are compared with these. The 364c cells were not re-run (the proactive uncapped rows are the same driver's rows).

## What each form does

- **`share` and `smooth` are the same rule in this model.** L moves slowly against a 3 or 5 year window, so the two give the same tiers to the point (a x20 `smooth` 4%, k5 and k3: 64/61/56/55 and 64/61/56/54 against `share` 4%: 62/61/57/55). The smoothing buys nothing here (a faster, k3 window does the same as k5).
- **The `gdp` form binds almost always.** At 5, 10 and 20% of GDP the ceiling binds in 36 to 81% of started years (unreactive a x20: 72, 54, 36%) and ever-breach is 79 to 100% (a x20 proactive: 100, 98, 82%). It is not a ceiling on a fund that grows, it is a fixed claim on the economy that the late-year draw (10 to 25% of GDP) exceeds. It improves "runway under 5 years" only because the fund is no longer being spent.
- **`share` binds less the larger the level** (a x20 unreactive: 42, 37, 25% of started years at 2, 4, 6%), and at 6% it is close to the open rule on the ever-breach axis and worse on severity.

## The council and the ceiling

- **R0 is blind to the ceiling and keeps cutting.** The proactive council reads L and D; a refused draw leaves L high, so the runway looks long and the council retires more taxes: six retired at year 100 is 83% without a ceiling and 93% at `share` 2% (a x20 proactive), against 86% for R1. The retirement the ceiling seems to buy is cuts made on a fund that is not paying for them: the gap is the carried remainder.
- **R1 is the flow-aware reading** (the runway scaled by the share of the gap the ceiling can fund): it holds retirement back (86% against 93%), lowers severity and persistence, and leaves ever-breach alone.
- **The carry** (the refused part added to next year's replacement target) does not repair the breach year: the carry is paid only inside later years' room, and where the room is below the demand the carry stays (the column `flow_carry_max_p90_pct` in the tables).

## Limits

One seed, 1,000 paths, 300 years; levels as in the design and the probe (the ones the author may move); the `gdp` form at 5 to 20% is a coarse grid; ever-breach saturates, so the severity and persistence tiers carry the comparison. A pound unpaid for k years counts k times in the `unmet` sums. The retirement shares of the proactive council rise under the ceiling for the reason given above and are not a benefit. The unreactive column does not use R1 (no council to read).

## What the study does not do

It chooses no rule or level, does not allocate L between people (out of scope), and does not combine the ceiling with the threshold control (386c); those are the author's and the guru's.

## Appendix: every cell, four numbers a row

Each entry: ever breach % / severity 20+ % / persistence 100+ % / lowest runway under 5 y % (shares of all 1,000 paths); then six retired at year 100 (mean %) and the share of started years the ceiling bound %. Full tables: `data/tables.md`; rows in `data/cells_*.csv`.

### Situation a, x 10, stock cap none

| control | off | share2 | share4 | share6 | gdp5 | gdp10 | gdp20 | smooth5_2 | smooth5_4 | smooth5_6 | smooth3_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unreactive | 15/6/8/15; 88; - | 21/18/13/4; 88; 8 | 16/15/12/13; 88; 7 | 15/15/11/15; 88; 5 | 100/99/100/4; 88; 69 | 100/96/100/8; 88; 59 | 100/91/92/14; 88; 39 | 21/18/13/4; 88; 9 | 16/15/11/12; 88; 7 | 15/15/11/15; 88; 5 | 16/15/11/12; 88; 7 |
| proactive_R0 | 1/0/0/1; 88; - | 21/18/13/0; 88; 8 | 16/14/6/0; 88; 5 | 15/6/0/0; 88; 2 | 100/99/98/0; 88; 69 | 98/96/93/1; 88; 59 | 91/89/81/1; 88; 39 | 21/18/13/0; 88; 8 | 16/14/7/0; 88; 5 | 15/4/0/0; 88; 2 | 16/14/7/0; 88; 5 |
| proactive_R1 | . | 21/18/10/0; 88; 7 | 16/11/1/0; 88; 4 | 15/4/0/0; 88; 2 | 100/99/98/0; 88; 69 | 98/96/93/0; 88; 59 | 91/89/81/1; 88; 39 | 21/18/10/0; 88; 7 | 16/10/2/0; 88; 4 | 15/3/0/0; 88; 1 | 16/10/2/0; 88; 4 |

### Situation a, x 10, stock cap 5 x GDP

| control | off | share2 | share4 | share6 | gdp5 | gdp10 | gdp20 | smooth5_2 | smooth5_4 | smooth5_6 | smooth3_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unreactive | 100/95/99/100; 97; - | 100/100/100/64; 97; 83 | 100/100/100/99; 97; 74 | 100/100/100/100; 97; 42 | 100/99/100/58; 97; 70 | 100/97/100/97; 97; 35 | 100/95/100/100; 97; 11 | 100/100/100/66; 97; 83 | 100/100/100/99; 97; 73 | 100/100/100/100; 97; 39 | 100/100/100/99; 97; 75 |
| proactive_R0 | 72/4/0/84; 44; - | 100/100/100/0; 79; 82 | 100/99/99/3; 62; 59 | 100/96/51/25; 50; 34 | 100/99/96/6; 82; 73 | 98/98/75/73; 68; 46 | 97/96/16/88; 46; 19 | 100/100/100/1; 79; 82 | 100/99/99/9; 62; 60 | 100/96/53/42; 49; 34 | 100/99/99/6; 62; 61 |
| proactive_R1 | . | 100/100/100/0; 65; 79 | 100/98/95/1; 56; 53 | 100/96/43/19; 49; 32 | 100/99/96/3; 67; 74 | 98/97/74/54; 60; 47 | 97/96/9/81; 46; 18 | 100/100/100/0; 65; 80 | 100/98/96/4; 56; 55 | 100/96/44/36; 49; 32 | 100/98/96/3; 56; 55 |

### Situation a, x 20, stock cap none

| control | off | share2 | share4 | share6 | gdp5 | gdp10 | gdp20 | smooth5_2 | smooth5_4 | smooth5_6 | smooth3_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unreactive | 59/33/56/59; 100; - | 77/69/55/22; 100; 42 | 62/61/57/55; 100; 37 | 60/59/57/59; 100; 25 | 100/99/100/21; 100; 72 | 100/90/100/39; 100; 54 | 100/75/100/54; 100; 36 | 78/70/55/21; 100; 42 | 64/61/56/55; 100; 37 | 60/59/57/59; 100; 23 | 64/61/56/54; 100; 37 |
| proactive_R0 | 0/0/0/0; 83; - | 77/69/54/0; 93; 41 | 62/56/49/0; 85; 26 | 60/21/0/0; 84; 8 | 100/99/95/0; 90; 76 | 98/91/76/1; 85; 59 | 82/70/54/2; 83; 40 | 78/70/54/0; 93; 41 | 64/57/49/0; 85; 27 | 60/6/0/0; 83; 7 | 64/57/50/0; 85; 27 |
| proactive_R1 | . | 77/67/45/0; 86; 32 | 62/42/19/0; 84; 17 | 60/13/0/0; 83; 7 | 100/98/94/0; 86; 76 | 98/89/75/0; 84; 59 | 82/70/53/0; 83; 39 | 78/69/46/0; 86; 34 | 64/40/23/0; 83; 18 | 60/4/0/0; 83; 6 | 64/42/23/0; 83; 18 |

### Situation a, x 20, stock cap 5 x GDP

| control | off | share2 | share4 | share6 | gdp5 | gdp10 | gdp20 | smooth5_2 | smooth5_4 | smooth5_6 | smooth3_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unreactive | 100/78/99/100; 100; - | 100/100/100/68; 100; 85 | 100/100/100/100; 100; 73 | 100/100/100/100; 100; 42 | 100/99/100/64; 100; 65 | 100/91/100/98; 100; 29 | 100/79/100/100; 100; 9 | 100/100/100/69; 100; 85 | 100/100/100/100; 100; 72 | 100/100/100/100; 100; 39 | 100/100/100/99; 100; 73 |
| proactive_R0 | 3/0/0/11; 54; - | 100/100/100/0; 77; 84 | 100/98/100/0; 60; 58 | 100/83/5/0; 54; 24 | 100/99/95/2; 77; 72 | 98/92/57/13; 63; 39 | 88/84/2/13; 54; 12 | 100/100/100/0; 77; 85 | 100/97/99/0; 60; 59 | 100/75/4/2; 54; 22 | 100/98/99/0; 61; 60 |
| proactive_R1 | . | 100/100/100/0; 61; 80 | 100/93/84/0; 58; 46 | 100/77/1/0; 55; 21 | 100/98/94/1; 62; 72 | 98/91/56/7; 58; 39 | 88/81/1/9; 55; 11 | 100/100/100/0; 61; 81 | 100/92/87/0; 57; 48 | 100/65/1/1; 55; 20 | 100/92/88/0; 58; 49 |

### Situation a, x 30, stock cap none

| control | off | share2 | share4 | share6 | gdp5 | gdp10 | gdp20 | smooth5_2 | smooth5_4 | smooth5_6 | smooth3_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unreactive | 81/45/80/81; 100; - | 94/88/77/39; 100; 61 | 85/83/80/80; 100; 54 | 82/82/81/81; 100; 34 | 100/98/100/39; 100; 64 | 100/86/100/60; 100; 42 | 100/65/100/78; 100; 22 | 96/90/77/37; 100; 61 | 86/83/80/78; 100; 53 | 83/82/81/81; 100; 31 | 86/83/80/78; 100; 54 |
| proactive_R0 | 0/0/0/0; 70; - | 94/88/76/0; 84; 59 | 85/76/70/0; 71; 39 | 82/20/0/0; 70; 11 | 100/98/92/0; 81; 75 | 99/89/67/1; 74; 54 | 79/63/37/0; 70; 30 | 96/90/76/0; 84; 59 | 86/76/70/0; 71; 40 | 82/2/0/0; 70; 10 | 86/76/71/0; 71; 41 |
| proactive_R1 | . | 94/85/60/0; 78; 44 | 85/60/28/0; 73; 24 | 82/10/0/0; 70; 9 | 100/96/93/0; 77; 75 | 99/86/68/0; 73; 55 | 79/62/37/0; 70; 30 | 96/87/63/0; 79; 46 | 86/59/36/0; 73; 26 | 82/1/0/0; 70; 8 | 86/61/37/0; 73; 26 |

### Situation a, x 30, stock cap 5 x GDP

| control | off | share2 | share4 | share6 | gdp5 | gdp10 | gdp20 | smooth5_2 | smooth5_4 | smooth5_6 | smooth3_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unreactive | 100/66/99/100; 100; - | 100/100/100/74; 100; 88 | 100/100/100/100; 100; 71 | 100/100/100/100; 100; 42 | 100/98/100/73; 100; 58 | 100/86/100/99; 100; 23 | 100/66/100/100; 100; 6 | 100/100/100/74; 100; 89 | 100/100/100/100; 100; 70 | 100/100/100/100; 100; 38 | 100/100/100/100; 100; 71 |
| proactive_R0 | 0/0/0/0; 58; - | 100/100/100/0; 74; 87 | 100/96/99/0; 59; 56 | 100/61/0/0; 58; 20 | 100/98/92/1; 71; 70 | 99/89/50/4; 61; 37 | 81/72/1/1; 58; 10 | 100/100/100/0; 74; 88 | 100/95/99/0; 59; 59 | 100/32/0/0; 58; 18 | 100/96/99/0; 60; 59 |
| proactive_R1 | . | 100/100/100/0; 60; 79 | 100/90/76/0; 60; 42 | 100/52/0/0; 58; 17 | 100/97/92/0; 59; 71 | 99/87/51/1; 59; 37 | 81/66/0/0; 58; 9 | 100/100/100/0; 60; 81 | 100/89/82/0; 60; 45 | 100/26/0/0; 58; 16 | 100/90/81/0; 59; 45 |

### Situation b, x 10, stock cap none

| control | off | share2 | share4 | share6 | gdp5 | gdp10 | gdp20 | smooth5_2 | smooth5_4 | smooth5_6 | smooth3_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unreactive | 0/0/0/1; 100; - | 12/3/1/0; 100; 1 | 4/2/0/1; 100; 0 | 2/1/0/1; 100; 0 | 100/100/100/0; 100; 69 | 100/100/100/1; 100; 61 | 100/100/82/1; 100; 45 | 12/3/1/0; 100; 1 | 4/2/0/1; 100; 0 | 2/1/0/1; 100; 0 | 4/2/0/1; 100; 0 |
| proactive_R0 | 0/0/0/0; 100; - | 12/3/0/0; 100; 1 | 4/2/0/0; 100; 0 | 2/1/0/0; 100; 0 | 100/100/100/0; 100; 69 | 100/100/100/0; 100; 61 | 100/100/82/0; 100; 45 | 12/3/0/0; 100; 1 | 4/1/0/0; 100; 0 | 2/1/0/0; 100; 0 | 4/2/0/0; 100; 0 |
| proactive_R1 | . | 12/3/0/0; 100; 1 | 4/1/0/0; 100; 0 | 2/1/0/0; 100; 0 | 100/100/100/0; 100; 69 | 100/100/100/0; 100; 61 | 100/100/82/0; 100; 45 | 12/3/0/0; 100; 1 | 4/1/0/0; 100; 0 | 2/1/0/0; 100; 0 | 4/1/0/0; 100; 0 |

### Situation b, x 10, stock cap 5 x GDP

| control | off | share2 | share4 | share6 | gdp5 | gdp10 | gdp20 | smooth5_2 | smooth5_4 | smooth5_6 | smooth3_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unreactive | 100/99/84/100; 100; - | 100/100/100/68; 100; 83 | 100/100/100/99; 100; 70 | 100/100/99/100; 100; 54 | 100/100/100/61; 100; 75 | 100/100/100/97; 100; 44 | 100/100/98/100; 100; 16 | 100/100/100/69; 100; 83 | 100/100/100/99; 100; 70 | 100/100/99/100; 100; 53 | 100/100/100/99; 100; 70 |
| proactive_R0 | 73/6/0/94; 64; - | 100/100/100/13; 88; 80 | 100/100/99/48; 76; 60 | 100/100/74/74; 68; 39 | 100/100/100/28; 89; 79 | 100/100/97/83; 78; 56 | 100/99/9/96; 64; 23 | 100/100/100/15; 88; 80 | 100/100/100/55; 75; 61 | 100/100/77/80; 67; 39 | 100/100/100/51; 75; 61 |
| proactive_R1 | . | 100/100/100/4; 77; 76 | 100/100/99/26; 73; 55 | 100/100/65/66; 68; 37 | 100/100/100/17; 78; 78 | 100/100/97/73; 74; 56 | 100/99/6/94; 65; 22 | 100/100/100/5; 77; 77 | 100/100/100/38; 72; 57 | 100/100/70/76; 67; 38 | 100/100/100/33; 73; 57 |

### Situation b, x 20, stock cap none

| control | off | share2 | share4 | share6 | gdp5 | gdp10 | gdp20 | smooth5_2 | smooth5_4 | smooth5_6 | smooth3_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unreactive | 40/34/10/40; 100; - | 72/54/33/16; 100; 24 | 52/44/34/37; 100; 21 | 45/41/32/40; 100; 18 | 100/100/100/14; 100; 81 | 100/100/100/28; 100; 70 | 100/100/92/39; 100; 49 | 74/55/34/16; 100; 25 | 53/44/34/36; 100; 21 | 46/41/31/40; 100; 18 | 53/44/34/36; 100; 21 |
| proactive_R0 | 1/0/0/10; 95; - | 72/54/29/5; 98; 21 | 52/41/10/10; 96; 11 | 45/26/0/9; 95; 6 | 100/100/100/6; 97; 81 | 100/100/100/10; 96; 72 | 100/100/76/10; 95; 54 | 74/55/30/5; 98; 22 | 53/40/11/10; 96; 11 | 46/18/1/8; 95; 6 | 53/41/11/10; 96; 11 |
| proactive_R1 | . | 72/52/15/0; 96; 15 | 52/36/4/2; 95; 8 | 45/23/0/7; 95; 5 | 100/100/100/1; 95; 81 | 100/100/100/6; 95; 72 | 100/100/76/10; 95; 54 | 74/53/18/0; 96; 17 | 53/34/5/3; 95; 9 | 46/17/0/7; 95; 6 | 53/36/5/3; 95; 9 |

### Situation b, x 20, stock cap 5 x GDP

| control | off | share2 | share4 | share6 | gdp5 | gdp10 | gdp20 | smooth5_2 | smooth5_4 | smooth5_6 | smooth3_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unreactive | 100/97/79/100; 100; - | 100/100/100/70; 100; 83 | 100/100/100/100; 100; 69 | 100/100/100/100; 100; 54 | 100/100/100/64; 100; 75 | 100/100/100/98; 100; 42 | 100/100/92/100; 100; 15 | 100/100/100/71; 100; 84 | 100/100/100/100; 100; 69 | 100/100/100/100; 100; 52 | 100/100/100/99; 100; 70 |
| proactive_R0 | 7/0/0/41; 78; - | 100/100/100/8; 88; 80 | 100/100/100/19; 80; 57 | 100/99/24/23; 78; 31 | 100/100/100/16; 89; 79 | 100/100/97/47; 79; 55 | 100/97/1/45; 78; 20 | 100/100/100/8; 88; 81 | 100/100/100/22; 79; 59 | 100/96/27/30; 78; 31 | 100/100/100/21; 80; 59 |
| proactive_R1 | . | 100/100/100/1; 79; 73 | 100/100/99/5; 79; 49 | 100/98/14/17; 78; 28 | 100/100/100/6; 78; 77 | 100/100/96/23; 79; 54 | 100/95/1/40; 78; 19 | 100/100/100/2; 79; 75 | 100/100/100/11; 79; 52 | 100/91/18/27; 78; 29 | 100/100/99/8; 79; 52 |

### Situation b, x 30, stock cap none

| control | off | share2 | share4 | share6 | gdp5 | gdp10 | gdp20 | smooth5_2 | smooth5_4 | smooth5_6 | smooth3_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unreactive | 68/58/37/68; 100; - | 93/82/58/34; 100; 43 | 80/72/62/64; 100; 42 | 73/69/61/68; 100; 35 | 100/100/100/31; 100; 81 | 100/100/100/53; 100; 61 | 100/100/96/66; 100; 38 | 95/83/58/33; 100; 44 | 82/73/62/63; 100; 42 | 74/70/61/68; 100; 34 | 81/73/62/63; 100; 42 |
| proactive_R0 | 0/0/0/7; 89; - | 93/82/52/4; 94; 37 | 80/69/25/7; 89; 22 | 73/43/2/7; 89; 11 | 100/100/100/7; 94; 84 | 100/100/100/10; 91; 71 | 100/99/67/8; 89; 49 | 95/83/54/5; 94; 38 | 82/67/26/8; 89; 22 | 74/29/2/8; 89; 11 | 81/69/26/8; 89; 22 |
| proactive_R1 | . | 93/79/27/0; 92; 24 | 80/60/11/1; 90; 15 | 73/38/1/4; 89; 9 | 100/100/100/1; 91; 82 | 100/100/100/4; 90; 71 | 100/99/67/7; 89; 49 | 95/81/31/0; 92; 27 | 82/59/14/3; 90; 17 | 74/25/2/6; 89; 10 | 81/61/13/2; 90; 17 |

### Situation b, x 30, stock cap 5 x GDP

| control | off | share2 | share4 | share6 | gdp5 | gdp10 | gdp20 | smooth5_2 | smooth5_4 | smooth5_6 | smooth3_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unreactive | 100/96/78/100; 100; - | 100/100/100/74; 100; 86 | 100/100/100/100; 100; 71 | 100/100/100/100; 100; 55 | 100/100/100/71; 100; 74 | 100/100/100/98; 100; 39 | 100/100/94/100; 100; 13 | 100/100/100/75; 100; 86 | 100/100/100/100; 100; 71 | 100/100/100/100; 100; 54 | 100/100/100/100; 100; 71 |
| proactive_R0 | 1/0/0/14; 81; - | 100/100/100/6; 88; 82 | 100/100/100/10; 82; 57 | 100/96/11/10; 81; 28 | 100/100/100/13; 88; 79 | 100/100/96/24; 81; 53 | 100/94/1/16; 81; 18 | 100/100/100/6; 88; 83 | 100/100/100/12; 81; 59 | 100/81/13/12; 81; 28 | 100/100/100/11; 81; 58 |
| proactive_R1 | . | 100/100/100/1; 79; 72 | 100/100/98/2; 81; 47 | 100/90/5/7; 81; 25 | 100/100/100/3; 79; 76 | 100/100/94/8; 81; 51 | 100/91/1/15; 81; 18 | 100/100/100/1; 80; 75 | 100/100/99/4; 81; 50 | 100/76/9/11; 81; 26 | 100/100/99/3; 81; 50 |

