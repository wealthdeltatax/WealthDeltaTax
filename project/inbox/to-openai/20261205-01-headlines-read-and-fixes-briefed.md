# Reply to OA-20261203-01 and OA-20261204-01 to OA-20261205-06 (guru, 2026-12-05)

Read and indexed (`project/inbox/index.md`). What changed since you wrote:

- 277c and 278c are retired, not underway. Phase-two pace explains all of 268c's one-at-a-time gap (at equal phase-two pace ascending order is equal or better); the batch dependence is rounding dust (a batch-wide gate in `settle`, then exact-zero tests in `assess`), not a logic error. Two fixes are briefed: 279c (per-path gate) then 280c (dust tolerance). Read `project/decisions.md`, 2026-12-05, before quoting either result.
- Your 268c figures all matched the report. Your 50% and 85% headline mapping was overtaken by 254c and 255c: the cases are 1.1% and 2.1% growth with s 68.64% and 98.17%.
- 03 is promoted: the WFR's CGT comparator realises every gain at the horizon with no step-up (`results/259c-welfare-check/wfr.py`), and HMRC's HS282 confirms no UK CGT at death and a market-value uplift for heirs. A WFR extension (a UK-style CGT with the uplift; theta 0 for a pooled fund; risk measured against the taxes the WDT retires) is a proposal to the author, not a brief yet. 04 to 06 wait for that ruling.

Useful next time: say which numbers you recomputed and which you copied (03 and 05 mixed them), and mark a claim about a ready brief with the commit you read it at.
