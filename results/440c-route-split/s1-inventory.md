# 440c S1: the route mix and what it touches (read only)

Nothing in this file was run. Every number is from `results/428c-declaration-thorough/sweep.md` (428c, rough: 200 paths, one seed, unreactive council, x 10, N1) or the register.

## 1. How the code uses the mix

- The register rows I-D13a to d (A 50, B 25, C 8, D 17, judgements) are read once in `core/base.py` (`build`, the `mix` line). They must sum to 100. `Base.V0` is `{route: wealth x share / 100}` per line (millions of pounds per adult).
- In the household arm the mix applies to **non-pension wealth only**. Pension wealth is not routed.
- `V0` goes into `kernel.Book` (through `burden.py`, `revenue.py`, `support.py`). The routes are not alike:
  - A: paid on the true price, no declaration.
  - B: paid by sale of the asset, valued by a professional (I-D13e `sale`).
  - C: self-declared, verified at a hazard (I-D14a), declared value is the opening basis.
  - D: self-declared, auctioned at the declared value (I-D14b).
- Honest declaration: the routes differ only through payment mode, so the mix moves the tax through B (sale, not cash) against A, C, D. 428c found that: more B gives more tax in years 1 to 30 (honest, situation a, 4.15 to 5.08% of GDP across the mixes), less later.
- The declaration lever (`levers.json` `declaration`, 428c) acts only on C and D, so the mix also sets how much wealth can misdeclare.
- The 428c sweep patches `V0` through `R.shaped`. The model default and register do not move in this brief.

## 2. Outputs the mix touches (from the 428c sweep, honest declaration)

| Output | Moves with the mix? | 428c evidence |
|---|---|---|
| Tax, years 1 to 30 | Yes, most | a 2.84 to 5.08, b 4.28 to 7.15 (% of GDP); the all-self-declared mix is the low end |
| Tax, years 31 to 100 | Yes, the other way | a 3.55 to 4.50, b 9.29 to 11.00 |
| Nine's completion year | Barely | a 228 to 230, b 192 to 195 (200 paths, one seed: not settled) |
| Fund at year 100 | Not read yet | in the sweep's columns, not tabulated |
| Breach (borrowing), unpaid | Not read yet | in the sweep's columns, not tabulated |
| Block (434c, the LDW block) | Unknown | 434c says its results are provisional until the mix is calibrated; the household-arm driver `results/434c-ldw-household/run.py` reads the base |
| Tolerant zone (428c) | Yes: it needs the declaration lever on each mix | 428c's zone is for the UK "business" mix only |

## 3. Mixes to run

f = fungible share (A + C) of non-pension wealth; sC, sD = share of the fungible, and of the non-fungible, wealth that is self-declared (C, D). A = f(1-sC), B = (1-f)(1-sD), C = f sC, D = (1-f) sD.

| Mix | f | sC | sD | A / B / C / D | Source for f |
|---|---|---|---|---|---|
| Register (default) | 0.58 | 0.138 | 0.405 | 50 / 25 / 8 / 17 | I-D13a to d, a judgement |
| UK household survey | 0.22 | 0.138 | 0.405 | 19.0 / 46.4 / 3.0 / 31.6 | ONS WAS 2020-22: financial 14 of non-pension 64 |
| UK with business wealth | 0.33 | 0.138 | 0.405 | 28.4 / 39.9 / 4.6 / 27.1 | Wealth Tax Commission paper 1, Table 1, 2016-18: (financial 1.7 + business 1.0) / 8.3 |
| UK, little self-declaring | 0.33 | 0.10 | 0.10 | 29.7 / 60.3 / 3.3 / 6.7 | same f; sC and sD are a bracket, no UK data |
| UK, all self-declared | 0.33 | 1.0 | 1.0 | 0 / 0 / 33.0 / 67.0 | same f; the opposite bracket |

- The register's sC and sD (8/58, 17/42) are derived from the register, not measured.
- **Self-declaration sweep:** with f at 0.33 (and one run at 0.22), sC = sD at 0, 0.1, 0.25, 0.5, 0.75, 1.0, plus the register's take-up. This gives a curve rather than three points. (My proposal; the brief says "as a sweep".)
- **ONS caution:** ONS has suspended accredited status for the 2020-22 round. Counting all business and financial wealth as fungible (the Commission's 33%) is generous, as a sole trader's assets may not be. Both are in 428c's note.

## 4. Cells and cost

- Brief: the household arm, lien on, situations a and b, x 10 and 34, three seeds, 1,000 paths, honest declaration first, then the self-declaration shares.
- Count: 5 named mixes + about 6 sweep points (some overlap, so about 9 distinct) x 2 situations x 2 x x 3 seeds = about 108 cell-seeds at honest declaration. The tolerant zone per mix needs the declaration lever as well: 5 mixes x 2 x 2 x 3 seeds x (honest + 4 alphas) = 300 more.
- Cost: not measured. 427c's grid was 2,730 cell-seeds in about 10 hours across parallel jobs, which would put about 400 cell-seeds under 2 hours. The S2 driver's `--plan` will give the real figure. (Estimate from a different grid, to be checked.)

## 5. Questions for the guru before S2

1. **Council setting.** The brief says "council at its current setting". 428c's sweep and the 428c study used the **unreactive** council, and 434c's block is computed there. The proactive council (lag 1) ends the breach (run 9). Which is the base: unreactive, or lag 1? I plan on the base 427c verified for run 10, unless told otherwise.
2. **x 34.** The headline points elsewhere are x 10 and x 40 (428c S4). I take x 34 as the brief says, and I need to know it is on the base grid and not a typo for 30 or 40.
3. **The block.** Is "the block" 434c's household-arm LDW block (`results/434c-ldw-household`), which is parked? If so, S2 must call its driver, and its definition then sets the work.
4. **Tolerant zone on each mix.** Add the declaration lever to the four UK mixes and the register (about 300 more cell-seeds), or give the zone for the UK business mix only as 428c did? The brief lists the zone as a headline, so I plan the first.
5. **Fund size and breach.** Both are headlines or inputs? The brief names "the fund" and "the breach" in S1; I will report both beside the four headlines unless told otherwise.

Stop here for the guru's approval.
