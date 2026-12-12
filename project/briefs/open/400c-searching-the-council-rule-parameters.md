# 400: Searching the council rule parameters for policies that survive the shocks

- **Status:** hold; after 399c
- **Agent:** 3
- **Needs:** 399c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 399c; 364c; 342c (the effects bracket); 382c (the failure axes)
- **Read:** the 399c report and design; `results/proactive-council/report.md`; `results/headline/run.py` (the shock set)

## Goal
Rules set by hand (bands, gains, lag, menu size, dwell, instrument order) only show the points the author thought of. This brief searches those parameters to find which rules survive unforecastable shocks, so the author sees the whole space of what a council could do, not a picked rule.

## Design
Parameters: the council's rule parameters of 399c (runway bands, EWMA smoothing, dead band, step limit, dwell, lag, menu size, instrument order, each instrument's range). Objective: not one number; the Pareto front over the three failure axes (the share failing, the 100+ year persistence, the runway under 5 years), the retired share and time, and the council's own movement (changes per path, the take's volatility). Method: a space-filling design (Latin hypercube) first, then local refinement of the front (CMA-ES or random restarts, whichever is installed or pip-installable; S1 says which). Robustness: score each rule across the situations a and b, the stall shocks and the 342c effects bracket, and take the worst case beside the mean. Guard against overfitting: search on one seed set of paths and report the front on fresh seeds. The report shows the front and, for a few chosen points on it, what the rule does; it chooses no rule.

## Touches
`results/council-search/` (new: driver, report, tables, caller workflow); no model file.

## Stages
- S1: the search design, its cost and the guard; the guru approves. Checkpoint: pushed
- S2: the search on Actions (parts, one first), the front on fresh seeds, the report

## Acceptance criteria
The fresh-seed front is reported beside the search front; the pace-only council and the unreactive baseline are points on the same plot; no rule is chosen.

## Checks to run
The Actions run; the identity that a rule at the 399c default equals its cell.

## Out of scope
Any model change; choosing a rule; the paper.

## Open questions
None.

## Next in this agent's plan (guru, 2026-12-12 night)
This is the last brief on your list tonight. When it is finished (PR open, checks read, progress block set), poll your runs to the end and read them (the author lifted the no-polling rule for this session), then write what you would do next in the progress block and stop.

## Implementation notes
<!-- progress:start -->
- **Done:** the part of S1 that does not need 399c: `results/council-search/design.md` (method, scoring, fresh-seed guard, the identity, the cost as a formula; optimizer availability: `scipy` 1.18.1 present, `cma` 4.6.0 pip-installable).
- **Next:** blocked by 399c (not written or merged: it waits for 397c and 386c, agent 6). When 399c exists: fill the TBD(399c) parts (parameters, ranges, shock set), write the driver and caller (`results/council-search/`), run the identity, put the cost table in design.md, ask the guru to approve S1; then S2.
- **Decisions:** the search design is a note only; nothing is built or run.
- **Gotchas:** the cost in design.md is a formula until the scenario list is fixed; a 14-scenario rule at 300 paths is 4.2 weight, so the search needs about eight parts or a base-case screen.
- **Resume:** branch `code/400-council-search`; read the 399c report and design first.
- **Not run:** everything but the reading.
- **State:** hold (blocked by 399c; design note pushed; `standard-checks` on PR 182, run 49034888668, read: green)
- **What I would do next:** once 399c merges, read its report and design, fill the TBD(399c) parts of design.md, write the driver on 385c's `path_features`, run the identity, and put the cost table to the guru; if 399c's rule space has more than about eight parameters, run the base-case screen first.
<!-- progress:end -->
