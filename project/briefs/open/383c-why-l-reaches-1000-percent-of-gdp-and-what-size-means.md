# 383: Why L reaches 1,000% of GDP, and what a fund of that size means

- **Status:** underway (priority set by the author and the guru, 2026-12-12): first for agent 3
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

## Implementation notes
<!-- progress:start -->
- **Done:** S1 driver `results/fund-size/run.py` (the headline cells, the stock identity per path and decade), `tables.py`, workflow `.github/workflows/fund-size.yml`; the smoke run is started, not read.
- **Next:** read the smoke run; then the full run (8 jobs: situations a and b x pace 5, 10, 20, 30, levies N1 to N3, 1,000 paths, 300 years); write `results/fund-size/report.md` (S1).
- **Decisions:** one seed (20261118), 1,000 paths a cell; the decomposition is per path (P10, P50, P90 by L/GDP at year 100) so it adds exactly, with the median over paths beside it (not additive); terms are % of the GDP of the year before the decade.
- **Gotchas:** none yet.
- **Resume:** read the run ids in the change report; tests and studies run on Actions only.
- **Not run:** the full study; S2 (needs 384r) and S3 (needs 364c's study).
- **State:** underway
<!-- progress:end -->
