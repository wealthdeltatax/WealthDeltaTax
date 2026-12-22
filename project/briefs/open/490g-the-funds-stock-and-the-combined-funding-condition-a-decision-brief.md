# 490g: The fund's stock and the combined-funding condition: a decision brief

- **Status:** hold; agent 5 (author, 2026-12-22); written 2026-12-22, waits for the council-design policies (486c) to show whether the fund still compounds far past any size needed
- **Agent:** 5
- **Needs:** 486c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-22
- **Depends on:** 442c (run 11, retired: the fund-size range), 436c (the break-even fund), OA-20261221-03 (the proposal)
- **Read:** `results/442c-run11/report.md` section 3; `results/486c-*/` report; `model/model_v3/core/{fund_gap,council_policy}.py`; `project/inbox/from-openai/OA-20261217-03-hybrid-funding-break-even.md`, `OA-20261217-04-cfbe-receipts-correction.md`, `OA-20261221-03-assessment-new-model-and-briefs.md` (section 5); `project/decisions.md` (2026-12-22)

## Goal
The author can rule on two things: what the fund is for once it can fund the replaced taxes (a stock to hold, or a flow to pay with), and whether a size condition belongs in the design. A short document with a recommendation, not a study.

## The problem
Run 11: at year 300 the median fund is 480 to 620% of GDP (situation a) and tens of thousands of percent (situation b) at paces from x 30. This is compounding at a 4.74% return against slow growth, not a size anyone would hold. The break-even fund is `F*_t = max(D_t - T_t, 0) / p_t` (spendable WDT receipts T, commitment D, sustainable distribution rate p): it falls as T rises, so a fund-only threshold is stricter than needed. No size condition is set today.

## The work
`results/490g-fund-boundary/decision.md`, at most four pages:
1. **What the runs now show.** From 486c: the fund against F* and against GDP with and without the release and the targets (T0, T1, T2). Does a policy stop the compounding, and what does it cost in speed or breach?
2. **The combined-funding condition** `T_t + p_t F_t >= D_t`: define T, D and p from the model's own flows (no legacy-arm take), and say which of them the runs already record and which need an extraction.
3. **The options**, each with what it needs in code and what it risks: (a) no size rule, report the range; (b) release above a target into cuts (481c's `fund_release`); (c) cap at a multiple of F*; (d) release above F* to government or households, which is a new use and a new claim for the papers.
4. **A recommendation** and the questions only the author can answer.

## Acceptance
Every figure names its run, brief and commit; every claim about code cites a file and line; no model change; `check_agent_docs.py` passes.

## Out of scope
New runs, the papers, behavioural responses (475c).

## Open questions
None until 486c is read.
