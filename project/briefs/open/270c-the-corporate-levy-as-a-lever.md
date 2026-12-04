# 270: The corporate levy as a lever: yield, timing and who bears it

- **Status:** ready
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 255c (corrected inputs), 246c (the six, corporation tax among them); read 260c's report if it has landed, do not wait
- **Read:** `data/input-register/inputs.json` rows I-D7a (levy yield 2.82% of GDP, range 2.77 to 2.88, a judgement row: "M1b reads this as a constant share of GDP; v2's per-window derivation from the equity price return is not ported, brief 071g"), I-D7b (corporation tax retired 3.37% of GDP), I-D7c (levy as a share of corporation tax retired, 0.82 to 0.85, central 0.84), I-T3f; `model/model_v3/core/revenue.py` (the levy argument of the run lines, M1b); `research/notes/094r-kernel-map-and-household-accounts.md` (the levy is a constant share of GDP; "firms: returns and cash yields are exogenous"); `research/notes/104r-parameter-map-design.md` (the levy `lev` is an external receipt entering the fund as cash); `research/model-audit/synthesis.md` (the levy is its own line; the 5.43% baseline is 2.88 levy plus 2.55 individual WDT); `project/decisions.md` 2026-11-16 and 2026-11-19; the `levy_off` ablation (`model/studies/wealth-ratio-diagnostic/`); the levy page the ledger names (025w)

## Why
The author's question (2026-12-04): has the corporate levy been accounted for, or just matched to corporation tax? What the repo shows: it is **matched, and fixed**. M1b is a constant 2.82% of GDP, which is 0.84 of the corporation tax the six retire (I-D7c, 3.37% of GDP), the same every year in every path, from year 0, with a register range of 2.77 to 2.88 that is only a rounding band. It is not a lever, is not swept beyond that band, does not move with corporate profits or equity returns (the v2 derivation was not ported), and, according to the 094r audit, does not reduce anyone's return: firms are not closed, so a levy of any size costs the household arm nothing. That makes it the largest steady receipt line after year 25 (M1a falls to 0.7 to 1.1% of GDP while M1b stays at 2.82), so any result about L, the boundary or the replacement time leans on a number that is held fixed and free. Make it a lever, and give it an incidence so that raising it is not free.

## Design
1. **Confirm the treatment (read-only first).** From the code and the run records: what the levy is each year, when it starts (from year 0, or when corporation tax is retired), whether it falls when corporation tax is retired, how it enters the fund (cash, split by `safe_share`), whether it reaches any household's wealth or returns, whether it is in M2 or the income-tax-equivalent (it should not be). State the share of total receipts it is by decade (M1b over M1a + M1b + M1c) at the base point. If the 094r reading is out of date, say so.
2. **Sweep the yield:** 0 (the `levy_off` ablation), 1.4, 2.82, 3.37 (all of corporation tax), 4.2 and 5.0% of GDP, so also expressed as a share of corporation tax retired (0, 0.42, 0.84, 1.0, 1.25, 1.5). Corrected inputs (255c: 1.1% and 2.1% growth, net financial and pension reading, s of 68.64% and 98.17%), household arm, `median_mid`, the 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118, 200 paths, x of 2, 3, 4, 5, 6, 8; then 1,000 paths at the points near the boundaries.
3. **Sweep the timing:** (a) constant from year 0 (today); (b) phased in as corporation tax is retired (the levy is the replacement for the retired tax, so it appears step by step with the retirement, not before); (c) growing with GDP at a stated elasticity to profits (0.5, 1.0); (d) the v2 form tied to the equity price return, if it can be ported without a model change (say if not).
4. **Incidence (so the sweep is not free):** a share b of the levy borne by shareholders, taken from the household arm's net financial return (b of 0, 25, 50, 75, 100%, by the 0.84 ratio's meaning: how much of the corporation tax it replaces is borne by capital, I-D6c and I-D6j give the decile shares of corporation tax incidence for orientation). Implement as a driver override that lowers the net financial class gain by b times the levy over the net financial wealth of the economy (document the formula), not as a model change; the household arm's growth, then, falls with b. Report the realised growth of payer wealth over GDP with each b so the reader sees the offset.
5. **Report:** for each case the boundary x (95% interval), years to replace a tax, fund failure, political success, P14a to P14d, L over L* by decade, the replacement time of the six, the receipt lines by decade, and the levy as a share of receipts. **Headline summaries as p10, median, mean and p90.** State the break-even: the levy yield that gives the same boundary as 1 point of extra wealth growth; the levy that is needed so that the six replace at x 5 (about 19 years) at 1.1% growth; and what incidence b would cancel the gain from a higher levy. Say what the sweep cannot show: base erosion, relocation and the effect on investment (261c's literature will size those), and that a levy at or above 100% of corporation tax is outside what the register supports.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/corporate-levy/` (driver, tables, report, csv, workflows). Nothing under `model/`; a change that cannot be done by driver is listed with the exact lines as a proposal.

## Acceptance criteria
- The current treatment confirmed or corrected, with the levy's share of receipts by decade.
- Yield sweep at six values, four timing forms (or three, with the fourth's reason), five incidence shares, at both growths.
- The boundary and p10, median, mean and p90 for each; the break-even statements.
- The levy at 0.84 of corporation tax, constant, b of 0 equals the 255c point (count of differences, expected 0).

## Out of scope
Base erosion or relocation modelling; the design of the levy's legal base; papers; the register (a changed range is proposed, not edited).

## Report back
Change report as in `AGENTS.md`, with the Actions run ids.

## Implementation notes
<!-- progress:start -->
- **Done:** step 1 (`results/corporate-levy/treatment.md`); driver `levy.py` (yield, timing a, b, c, incidence by `council_two.DELTA`; the levy path passed through a run-time stand-in for the scalar `levy`, nothing edited under `model/`), `tables.py`, workflow `corporate-levy.yml`; a reduced local run: both checks 0 (the constant levy equals the 255c point: 0 leaves differ; the array route equals the scalar route: 0 arrays differ)
- **Next:** read the study run with a `-read` workflow, write `results/corporate-levy/report.md` and the change report, merge when `standard-checks` is green
- **Decisions:** timing d (v2 equity-price form) not run: the derivation is not in the repo to port; timing c is L x GDP^(eps - 1), eps 0.5 and 1.5 (eps 1.0 is the constant form); timing b iterates 3 passes from the constant-levy retirement years; incidence uses the Round 8 net financial wealth 1,915 bn over gdp0 (0.866) as a constant ratio; passive rule P0, scenario none
- **Gotchas:** the levy over M1a + M1b + M1c can exceed 100% when M1c is negative, so the gross share M1a + M1b is reported too
- **Resume:** branch brief/270-corporate-levy
- **Not run:** rough, model suites (nothing under model/)
- **Runs:** corporate-levy study 47415419120 (20 cases, 2 growths; 200 and 1,000 paths), started, not read; artifact `corporate-levy-results`
- **State:** study run 47415419120 started, not read; the report and change report are written after it is read
<!-- progress:end -->

