# 309c: the cost of stopping

Brief 309c. Study run 47905438729 (commit e75bd5c0; legs `smoke` at 40 paths and `core` at 200 paths, both green; every figure below is from `core`, the table `tables.md`, `run-47905438729/cells.csv` and `meta.json`). The first run (47904257668, commit 3d95142) ran the driver to the end (8 cells in 6 to 7 s each) and failed only in `tables.py` (a slip of mine: `rows` unassigned); the driver is unchanged since, so the numbers are those of that run. Analysis only; nothing under `model/` changes and no accessor was added. Definitions and the code they read: `model-specs/cost-of-stopping.md`.

Setting: the 268c council at the scenario `none`, tranche levy net 1% of GDP, x solved per situation (a: 18.6, b: 39.8), end threshold GBP 150,000, 200 paths, seed 20261118. Paths: `fixed`, and log-linear descents from GBP 10m over 100 years (w10m_n100), 2m over 100 (w2m_n100) and 1m over 20 (w1m_n20). N is the year the WDT halts; everything is in per cent of that year's GDP.

## What is measured

- **(a) The promise to keep: `liab30`.** The carried unpaid refund plus the claim if every payer line's wealth fell 30% (A2's fall; `liab20` for A4's 20% is in the table). The code keeps no refund stock, so the claim is derived from the refund rule (`tau x loss`, capped by what a line has paid) and is *at most*: the cap uses cumulative net WDT paid, an upper bound of the kernel's pooled cash envelope. A1 and A3 are not falls in wealth and give no refund by the rule.
- **(b) Coverage.** The fund (S + L, closing) over `liab30`; the share of paths where the fund covers it.
- **(c) The tax to restore: `D`**, the revenue of the taxes already cut.
- **(d) Households that have paid:** lines that were payer lines in some year up to N (a line is a representative household of a band).
- **(e) Carry:** gross WDT receipts over `D` in year N.
- **Check:** the lines' payer share equals the model's `B1a` to 4e-14 percentage points in every cell.

## Answer: does the high start shrink (a) and (c)?

**(a), the promise: yes while the WDT is young, no by year 100.** Mean `liab30`, `fixed` against w10m_n100 (situation a; the interval of the difference is in `tables.md`, all well clear of zero):

| N | fixed | w10m_n100 | w2m_n100 | w1m_n20 |
|---:|---:|---:|---:|---:|
| 1 | 2.77 | 0.53 (-81%) | 0.74 (-73%) | 0.88 (-68%) |
| 5 | 12.73 | 2.33 (-82%) | 3.40 (-73%) | 4.39 (-66%) |
| 10 | 19.82 | 3.58 (-82%) | 5.49 (-72%) | 9.16 (-54%) |
| 20 | 22.24 | 3.57 (-84%) | 6.27 (-72%) | 21.97 (-1%, not clear of zero) |
| 30 | 24.34 | 3.86 (-84%) | 7.05 (-71%) | 27.91 (+15%) |
| 50 | 35.84 | 10.07 (-72%) | 19.45 (-46%) | 38.69 (+8%) |
| 100 | 121.85 | 212.94 (+75%) | 186.18 (+53%) | 128.32 (+5%) |

Situation b has the same shape: w10m_n100 -79% at N = 1, -81% at 10, -84% at 20, -56% at 50, then +121% at 100 (443 against 982); w2m_n100 -71%, -71%, -74%, -27%, +81%; w1m_n20 -66%, -47% at 10, then +13% at 20, +18% at 30, +9% at 50, +7% at 100. So the slow, high descents (w10m, w2m over 100 years) hold the promise 70 to 85% below `fixed` for the first 30 years and still 27 to 72% below at year 50; the fast descent over 20 years (w1m_n20) shrinks it only to year 10 and then costs more than `fixed`. At year 100 every descent owes more than `fixed` (+5% to +121%): by then 90% to 100% of adults are payers on any path and the descents' lines carry more untaxed wealth (the 307c finding for N60), so a fall costs more.

**The worst year** is N = 100 in every cell, by the mean and by the P90, for `liab30` and `liab20`: `fixed` 122 (P90 353) in a and 443 (892) in b; w10m_n100 213 (536) and 982 (2,090). These are percentages of year 100's GDP and are large because the payers' wealth is several times GDP; they are the "at most" claims. The robust read is the ratio below.

**(b), coverage.** The fund covers the 30% claim on at least 95% of paths on `fixed` at every N (a: 95% at N = 100; b: 95% at N = 2). The descents are lower in the middle years: situation b, N = 50: w10m_n100 76% and w2m_n100 86% against 98% for `fixed`; situation a, N = 100: 89% and 91% against 95%. The reason is that the fund is much smaller where the WDT collects less: b, N = 50, 101 against 911 (w10m_n100), 249 (w2m_n100) and 852 (w1m_n20). The median coverage ratio (paths with a claim) is higher on the descents early (a, N = 5: 4.4 against 2.2) and lower at the end (a, N = 100: 2.4 and 3.1 against 12.2). So a high start owes less, but also holds less against it, and in the late years holds less against more.

**(c), the tax to restore.** `D` is zero to N = 5 on every path (nothing is cut before the fund fills), 0.02% to 0.07% of GDP at N = 10, and grows from year 20. Against `fixed` the descents restore less in most late cells: a, w10m_n100 -45% at N = 20, -27% at 30, -22% at 50, -32% at 100 (22.6 for `fixed` against 15.5); w2m_n100 -22%, -32%, -24%, -17%. In b: w10m_n100 -5% at N = 20, -20% at 30, -60% at 50 (26.0 against 10.3), and +1.5% at 100 (31.4 for all four: every one of the nine taxes is cut by year 100); w2m_n100 0%, -8%, -34%, +1.5%. Exceptions: w1m_n20 in a is +13% at 20, +31% at 30 and +21% at 50; at N = 10 `D` is 14% to 23% above `fixed` on w10m and w2m and 12% to 27% below on w1m, all within 0.02 to 0.07 points of GDP. The high start shrinks (c) where the cutting is slowed by smaller receipts (w10m, w2m, years 20 to 50); at year 100 it does not.

**(d) and (e).** Households that have paid WDT by year N: `fixed` 50% from year 1 (13.5m households) rising to 94% (a) and 100% (b) at year 100. w10m_n100: 0 to year 10, 0.5% (128 thousand) at 20, 8% at 50 (a); 1% at 20 and 34% at 50 (b). w2m_n100: 1% (270 thousand, the top line) to year 10, 6% at 30, 27% at 50 (a). w1m_n20: 19% at 10, 52% at 20 (a). By year 100 every path has 90% to 100%. The carry (gross WDT over `D`) is large at N = 10 only because `D` is tiny (median 9 to 79), and from N = 20 the median is mostly 0.1 to 20: WDT receipts are a small part of what the replaced taxes bring in each year in most cells; stopping the WDT would end that part, and the levy and the fund would carry the rest.

## Limits

- The claim is derived, not read from a stock, and is at most: the cap and the 20%/30% falls applied to every payer line at once; `w0` is total wealth, the kernel assesses declared wealth. The level of year-100 claims is large for that reason; compare cells, not levels, at N = 100.
- 200 paths, one seed. Intervals in `tables.md` are bootstrap intervals of the paired difference over paths.
- The fund at year 100 reaches 1,000 to 5,600 per cent of GDP in some cells (b: w10m_n100 5,581). That is the fund the model produces; it is read as given and not checked here.
- Out of scope as the brief says: any rule for stopping or winding down, and the cost of political reversal.

## What was tried and verification

- The definitions were fixed before the driver (spec note, commit 51a8e30). The lines' payer share was checked against `B1a` in every cell (4e-14 pp). Not checked: the claim against a full run under A2 at year N (a counterfactual the code cannot do without a model change).
- Run 47905438729: `smoke` and `core` green; cells.csv sha256 5a874bc3... matches the log. A run on 65f6936 (an empty `[run]` commit) failed as the first did; the run on 691148a was skipped by the `[run]` rule.
