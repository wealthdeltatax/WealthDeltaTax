# 305: The end state for stylised households: do they pay more or less than today?

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 2
- **Needs:** none
- **Length:** 3
- **Asks:** none; the author reads the table
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 296c, 300c, 303c (done)
- **Read:** `model-specs/metrics.md` (M4a, M16, M17); `model-specs/inputs.md` (the I-H1 rows: total tax paid per household by income decile, direct and indirect; the gaps note on income by wealth band: Round 8 Table 2.6 wealth quartiles by income decile, inverted, no published joint distribution; I-D9 rows); `results/transition-burden/report.md`; `results/beneficiary-bloc/report.md`; `model/model_v3/core/support.py`; the schedule `tau(W)` in `core/` and `model-specs/phased-threshold-plan.md`

## Goal
The author's claim, unproven: at the end state (all adults pay WDT, 100% of the retired taxes replaced) a household on minimum wage pays less total tax than today, because it saves VAT, employee NI and employer NI (borne as lower pay) and pays little or no WDT. Test it, and find which households it does not hold for.

## Design
1. **Stylised households.** Five: (i) minimum wage, no wealth; (ii) minimum wage, owns a home at the median value for its wealth band; (iii) asset-rich, income-poor pensioner; (iv) median earner at the median wealth for its income decile; (v) high earner at the median wealth of its decile. Each is a point (income decile, wealth) read from the joint the pack can give: Round 8 Table 2.6 inverted (named an approximation; say so in the report). Do not assume independence silently: show the independent reading beside it for the same five.
2. **Today's tax** from the I-H1 decile rows (direct and indirect), plus the pound figure for the minimum wage case taken from the same decile, labelled as the decile's mean.
3. **End state.** Tax saved: the decile's pounds of each retired tax times the share replaced (M4a, as in M16). WDT: the schedule at the household's wealth at the end threshold of £150,000 (swept 75k to 600k) and in the fixed and a descending path. Net position = saved minus WDT, in base-year pounds a year and as a share of today's total tax. Report at years 30, 60, 100 and 200, 100% replaced (the limit) and at the replaced share the run reaches.
4. **Pace and path.** Along the central descending path and fixed, at the median pace of the 299c base cell, both situations, 200 paths: the median household's net position by year; the share of paths in which it is worse off.
5. **Verdict table:** for each household, better, same or worse off than today, at each year, with the pounds.

## Touches
`results/stylised-households/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`), `.github/workflows/stylised-households.yml`. No model code; if a helper is needed it goes in `run.py`.

## Stages
- S1: the five households and the joint, the table of today's tax; push.
- S2: the end-state net positions; dispatch with `[run]`; push.
- S3: read it; report with the verdict table, change report, pull request.

## Acceptance criteria
- The five households, the joint source and its approximation named; independent reading beside.
- The verdict table for fixed and one descending path, both situations, with run id, brief and commit.
- The report says which households are worse off at the limit and why (wealth above the end threshold, low decile saving).
- Nothing under `model/` changes; `standard-checks` green.

## Out of scope
Behavioural response, rebates for the worse off (a later brief if the table shows a group), the rest of the income-by-wealth data work.

## Open questions
None: if the joint cannot be built from Table 2.6, say so and give the independent reading only.

## Implementation notes
- **Done:** S1 (`today` stage: households, Table 2.6 reading, today's tax, lines) and S2 written: `run.py` stage `core` (16 cells: situation a, b x fixed and `w5m_n40_log_linear` x end 75k, 150k, 300k, 600k; x = 299c's `x_solved`; 200 paths, horizon 200), `tables.py` (verdicts, independent reading, sweep, decile-1 variants), `.github/workflows/stylised-households.yml`. The study is started by the `[run]` commit of S2.
- **Next:** read the second run (`gh run view <id> --log > run.log`, `python -I project/tools/decode_read.py run.log outdir`); check that the early check is ~0 and `failed` empty, that the nine-tax saving is plausible against each decile's bill; then write report.md, tables.md (verdict table, fixed and descending, both situations; run id, brief, commit), the change report, the pull request.
- **Decisions:** minimum wage = income decile 2 (decile 1 shown as a variant); (ii) home = GBP 300,000 (pack median house price), (iii) = decile 1 P75 of Table 2.6 (GBP 376,600), (iv) and (v) the decile medians; a household takes the WDT of the model line nearest its wealth (ln distance); the independent reading = the mean WDT of all households; "same" = within 0.1% of the decile's gross income of zero. The threshold is per adult (1.93 adults a household).
- **Gotchas:** the model's incidence of a tax with no published decile split is gross-income-proportional, so the VAT and NI saving of the low deciles is the model's, not the ETB's indirect tax by decile; the report must say so. 299c's driver (`results/phased-design/run.py`) is imported, as 299c imported 293c's.
- **Not run:** the study is the only run; nothing run locally. The descending path keeps 299c's start multiple of the end threshold (start 5m = 33.3 x GBP 150,000) when the end threshold is swept, as 299c's one-at-a-time sweep did.
- **State:** branch `code/305-stylised-households`. Run 47817772573 (commit b54cb14) read and superseded: its early check failed (independent reading missed M16 `net_gbp` by 5.4e3 to 6.1e4 pounds, growing with the end threshold: refunds on never-payer lines were counted, M16 counts only flagged lines) and the today table's nine columns repeated the six (names from `ctx.rec`). Driver fixed (flag as M16; nine names and incidence from the run's hook); second study run 47897585699 (brief 305c, commit of the fix, 200 paths, horizon 200): started, not read.
- **Resume:** branch `code/305-stylised-households`, first action `git fetch origin main`, then S2 as in Next.

### Change report

```
Change report
- Task: brief 305c, the end state for stylised households
- Files changed: results/stylised-households/run.py, tables.py (driver and tables), report.md, tables.md, table26.csv (Table 2.6 extract); .github/workflows/stylised-households.yml (study caller); this brief's notes
- What is different now: the claim is tested for five households in both situations, fixed and one descending path. It holds for the no-wealth minimum-wage household in every cell; ii (owner), iii (asset-rich pensioner) and in (b) iv are worse off at the limit for years in the middle of the horizon, more as the end threshold rises; at year 200 all are better off
- New or changed interfaces: study workflow stylised-households.yml (dispatch or [run] commit); no model change
- Acceptance criteria: (1) five households, the joint (Table 2.6, an approximation) and the independent reading beside it: met. (2) verdict table, fixed and descending, both situations, with run id, brief, commit: met (report.md). (3) which households are worse off at the limit and why (wealth above the end threshold, low decile saving): met, the cause is read from the numbers, not isolated by a test. (4) nothing under model/ changed: met. standard-checks green: not yet read
- Deviations from the brief: minimum wage read as income decile 2 (decile 1 as variant); nearest of 14 lines for each household; the first study run (47817772573, commit b54cb14) failed its own early check and was rerun after a driver fix that changes the numbers (independent reading as M16's flagged-lines mean; nine-tax table from the run's hook)
- Risks / follow-ups: the nine-tax saving of deciles 1 to 9 exceeds the ETB bill because the model's incidence of income tax, NICs and VAT is proportional to gross income (report.md, capped reading); a decile-specific incidence for these taxes would change the sizes, not the sign for household i
- Instruction friction: none new (gh run download refused by the proxy: read.yml / log decode used)
- Verification: study run 47897585699 (commit cf96e277): read, 16 of 16 cells, failed none, early check 1.2e-10 pounds; meta.json sha256 024bb223004c8a9a9128df39058598a135501979e8ed5138073bc79b34b303d8, tables.md sha256 f93c20391f2743ae1f7a2924562c555b56453c9d4faedc5f14bd551d32b77feb. First run 47817772573 (b54cb14) superseded. standard-checks on the pull request: started, not read. check_agent_docs.py: exit 0
- Overview sections likely needing an update: the end-state reading of M16/M17 (report.md of 305c)
- Commit / branch: branch code/305-stylised-households
```
