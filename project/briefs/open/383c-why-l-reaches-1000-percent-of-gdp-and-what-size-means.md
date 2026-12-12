# 383: Why L reaches 1,000% of GDP, and what a fund of that size means

- **Status:** review (S1 to S3 done)
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (the 288c read)
- **Depends on:** 288c (done); 361c (done); 384r (the evidence on size and influence); 364c (the response)
- **Read:** `results/final-run/2026-12-11-run8/run-record.md` and `tables.md`; `results/fund-cap-fix/report.md`; `results/fund-cap-trace/report.md`; `model-specs/pace.md`; `model/model_v3/core/waterfall.py`; the fan file on branch `results/288c-48854526971-chunk-1000`; 384r when it exists

## Goal
At slow pace the median L is 180% of GDP at year 25, 1,730% at year 100 and 186,520% at year 300 in situation (a) (run 8). The author is worried by that and asks two questions: why does it grow, and at what size does the fund stop being an influence on the government it funds and become, in all but name, its controller (about 10% of GDP, influence without control; 1,000%, control).

## Design
Part 1, the growth. Decompose L's path at the point and the grid cells where it passes 100%, 300% and 1,000%: opening stock, return on the stock, receipts above the cost of the cuts that go into L, releases, the cost, with the share of each by decade, and which paths and settings do it (x, N, situation). Say whether it is the return on a growing stock, surplus the rule does not release (the cap is off, a labelled choice), or the pause rule holding the cuts back, and the year each threshold is first crossed. Part 2, size against influence. For the same paths compute the fund's size against: GDP, total household wealth, the equity market if the fund is in equities (the allocation is an assumption, marked), government receipts, government debt, and the council's annual spending. Table the year each of 10, 30, 100, 300 and 1,000% of GDP is passed and the matching shares of those bases. 384r supplies the evidence for where influence begins; the thresholds are read from it, not set here. Part 3, what a response would do: what an upper-runway rule (364c: speed the cuts up when the runway is long) does to L's size, added when 364c's study exists. The result is a size and influence map, not a verdict.

## Stages
- S1: the decomposition of L's growth (a report)
- S2: the size against influence table, with 384r's thresholds
- S3: after 364c's study, the response (a short addendum)

## Touches
`results/fund-size/` (new: report, a script, csv).

## Acceptance criteria
- Each decade's contributions sum to L's change (the stock identity exact to rounding).
- Every share has its base and its source; the allocation assumption is marked.
- No threshold is chosen without a source from 384r.

## Checks to run
`python3 project/tools/check_agent_docs.py`

## Out of scope
Any model change; choosing a cap or a limit; the flow-limited cap design (a separate author decision).

## Open questions
Whether the equity allocation of L is the model's A2 allocation (the agent reads the model and says).

## Guru update 2026-12-12 (new information)
364c's study has started on its branch (agent 6 reads, times and reports in S3). The S3 addendum waits on that report; use the three failure axes and the 342c bracket as the baseline beside every reactive result.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 and S2 (merged, PRs 154, 158). S3: the response addendum in `results/fund-size/report.md` (section S3) and `reactive_L.csv`, read from 364c's merged cells (run 48984589706): the response leaves L untouched where nothing failed (x 5, 10) and raises it where the unreactive fund was drained (x 30: year-100 median 0% against 190 to 298%).
- **Next:** none.
- **Decisions:** nothing run (S3 reads 364c's committed cells); no threshold set; the payment axis of S2 is not repeated for the reactive council (not in 364c's cells).
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** nothing needed.
- **State:** review
<!-- progress:end -->

## Change report
- Task: 383c S1, why L reaches 1,000% of GDP (the decomposition of L's growth).
- Files changed: `results/fund-size/run.py` (driver: the headline cells, the stock identity per path and decade), `tables.py`, `report.md`, `crossings.csv`, `median_L.csv`; `.github/workflows/fund-size.yml` (study caller); this brief.
- What is different now: L's growth is decomposed. In (a), x 10, N1 the stock fills from receipts to about 130% by year 20, then its own return (median 4.77% a year against GDP growth 1.57%) is 81% of each decade's change by year 40 and above 100% from year 91; no release exists (cap off) and the pause is 0% of path-years in years 11 to 110. Year each path reaches 100, 300 and 1,000% of GDP is tabled for all 24 cells.
- New or changed interfaces: none (a study driver and its workflow only).
- Acceptance criteria: each decade's contributions sum to L's change (met: per path, residual at most 7.5e-8 % of GDP over all cells); every share has its base and source (S1 shares are of the run's own GDP, the bases of S2 are not yet in: S2); no threshold chosen without a source from 384r (met: none chosen; 384r not yet done).
- Deviations from the brief: S1 only (S2 needs 384r, S3 needs 364c's study); the decomposition is of the median statistics and three named paths, not the mean; the workflow file is outside Touches.
- Risks / follow-ups: one seed, 1,000 paths a cell; the equity allocation of L (the brief's open question) is not read yet and S2 needs it; the first full run's tables step failed on my quote error (fixed).
- Instruction friction: none.
- Verification: smoke run 48949329929 (green, read); full run 48951332647 (study green, tables red, read); full run 48951777468 (all 8 jobs green, read); `check_agent_docs.py` and lane plan `--check` rc 0 locally; no local study run. Final `standard-checks` on the report commit: started, not read.
- Overview sections likely needing an update: none until S2.
- Commit / branch: `code/383-fund-size`, PR 154.

### Change report (S2)
- Task: 383c S2, the size against its bases.
- Files changed: `results/fund-size/run.py` (the bases and payments measures), `tables.py`, `report.md` (section S2), `bases.csv` (copied from the run's log tables), `.github/workflows/fund-size.yml` (print list), this brief.
- What is different now: L is read against household wealth (the run's own path), receipts (41.2% of GDP, pack), expenditure (36.82%), an assumed UK listed market (84.1% of GDP) and the fund's payments as a share of receipts, at each of 10, 30, 100, 300 and 1,000% of GDP and at years 25 to 300, for all 24 cells. In (a), x 10, N1 the stock passes all household wealth between years 50 and 70, and the payments reach 55% of receipts at a median year 177 (90% of paths), with a ceiling of 76.4%.
- New or changed interfaces: none.
- Acceptance criteria: every share has its base and source (met; the bases' sources are in the report; the OA figures are as reported, unverified); the allocation assumption is marked (met: the model has none, the listed-market axis is labelled); no threshold chosen (met).
- Deviations from the brief: no government debt (not in the model or the pack); no separate council spending series (the pack's total expenditure stands in); the workflow file is outside Touches.
- Risks / follow-ups: the run's household wealth at year 1 is 5.65 x GDP against I-D4a 6.14; the OA note's external figures are unverified.
- Instruction friction: none.
- Verification: run 48955843252 (8 jobs green, read); `check_agent_docs.py` and lane plan `--check` below; `standard-checks` on the final commit started, not read.
- Overview sections likely needing an update: none until S3.
- Commit / branch: `code/383-fund-size`, a new PR.

### Change report (S3)
- Task: 383c S3, the response addendum.
- Files changed: `results/fund-size/report.md` (section S3), `reactive_L.csv` (the L columns of 364c's `cells_grid.csv`, unchanged values), this brief.
- What is different now: the report says whether the response council changes L: it does not where nothing failed (identical to the unit at x 5 and 10) and raises it where the unreactive fund was drained (x 30 (a): 0% against 190, 224, 298% at year 100); L's growth at slow pace is the return compounding and the response is silent on it.
- Acceptance criteria: unchanged and still met (no threshold chosen; each figure is read from a named file).
- Deviations from the brief: none; S3 reads 364c's merged cells and runs nothing.
- Risks / follow-ups: the payment share of receipts is not in 364c's cells; limiting L is the author's cap decision (out of scope).
- Instruction friction: none.
- Verification: `check_agent_docs.py` and the lane plan check rc 0 locally; nothing run. `standard-checks`: started, not read.
- Overview sections likely needing an update: none.
- Commit / branch: `code/383-fund-size-s3`.
- Verdict: READY TO MERGE (diff inside Touches).
