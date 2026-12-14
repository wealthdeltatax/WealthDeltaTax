# 400: Searching the council rule parameters for policies that survive the shocks

- **Status:** ready; S1 starts on the merged levers (pace, threshold, schedule), the 399c instrument joins when PR 194 merges
- **Agent:** 3
- **Needs:** none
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

## Guru update 2026-12-13 (evening)
Do not wait for 399c. S1 now: fill the design for the levers on main (pace x, the threshold path and level from 385c and 386c, the schedule levers `tau_0`, `tau_m`, `k_ln`, `schedule_family` from 397c, the proactive council's lag and the fund cap release of 391c), write the driver on 385c's `path_features`, run the identity, and put the cost table to the guru. The 399c rate multiplier is added as one more parameter when PR 194 has merged (the driver takes the parameter list from a table, so it is a row). Read `results/schedule-authority/report.md` first: `k_ln` and the threshold move the breach share most, `tau_m` least, so start the search with those two plus x and the council lag, and add the rest only if a screen says they matter. **Add a second objective:** the years until the six first-retired taxes are replaced (the author wants about 20; x of about 34 or more is needed on the plain schedule, `results/headline/run9-grid-proposal.md` section 4). Report the front of (breach share, severity, years to replace six) on fresh seeds, and say which settings reach 20 years with a breach share under 5% in a and b. No steps. No policy is chosen.

## Guru ruling on the S1 design (2026-12-13, night)
The design (`results/council-search/design.md`, PR 204) is approved with these answers to its five questions:
1. **Budget: the full table (about 27 job-hours), staged.** Run the screen first (about 1.6 job-hours) and read it; the design stage and the refinement are sized from what the screen keeps. The author wants the whole space, so do not take the lean option unless the screen leaves fewer than four parameters that matter.
2. **Parameter table: approved** with the reference rule (x 34, lag 1) and tau_m capped at 1 (no tau_m above 1). **Add one row now:** `rate_control` (399c, merged in PR 194), screen role, range and reference from 399c's S2 note and `levers.json`. The 399c instrument order is not searched; it is the council as 399c built it.
3. **"About 20 years": from launch is the headline** (the author's aim is that the taxes are replaced within 20 years of launch); from the start of replacement is written beside it.
4. **Refinement: random restarts, numpy only.** CMA-ES only if the non-dominated set after the design stage has fewer than 10 points.
5. **Keep all 14 cells in every stage.** The worst cell is part of the score and the shocks are the point; a screen on the no-shock cells would hide exactly the rules that fail under them. The cost is already in the table.
Next: S2 (the identity run, then the screen), after PR 204 has merged. Mode: Manual; push, write the run ids "started, not read", end the chat.

## Next in this agent's plan (guru, 2026-12-12 night)
This is the last brief on your list tonight. When it is finished (PR open, checks read, progress block set), wait on your runs by the Automated schedule in `AGENTS.md` (Modes) and read them, then write what you would do next in the progress block and stop.

## Finish list (guru, 2026-12-14): read this when your long run finishes
Run 9 (`results/headline/run9-report.md`) changed what the search is about: the proactive council already ends the breach in every cell to x 70 (a 0.03%, b under 1%), so breach is no longer the quantity that separates rules at the reference. Treat **breach share at or under 5% in both situations on the 14 cells** as a constraint, and search the front of the remaining objectives: **years to replace the six from launch** (the author's aim is about 20), **never reaches nine** share and **payers at year 100** (386c: the threshold gives payers away; 399c: a rate that lowers revenue costs retirement). Report whether any rule reaches the six in about 20 years with breach at or under 5%, and at what cost to the nine and the payers. The rate multiplier is ruled (399c): range 1.0 to the cap, it only rises; use that, not 0.75. Steps: (1) read the design run (`scores.csv`, `cells.csv`) and the non-dominated set on (breach share, years to six, never nine); (2) refinement, random restarts about 200 rules, CMA-ES only if the set has fewer than 10 points; (3) `fresh` seeds check of the front; (4) the report with the plot of the front, and the six answers to the S1 ruling in one table; (5) progress block, State `done`, READY TO MERGE. Dispatch only what the next step needs, wait on your own runs by the schedule (Mode: Automated), push after each stage. No new briefs. Run 10 (to x 100) is the author's later plan and not part of this brief; say in the report which parameters the front says run 10 should vary.

## Implementation notes
<!-- progress:start -->
- **Done:** finish list steps 1 and 2: design and refinement read (run 49250883347, 320 rules, no failed cell; `data/refine_cells.csv`). On the search seed 240 of 586 rules keep every cell at or under 5% breach; the fastest replaces the six in 12 (a) and 11 (b) years (cap about 1x GDP, k_ln near 4). Step 3 started: 36 rules (`data/fresh_rules.csv`, `select.py`) re-scored with never-nine and payers.
- **Next:** read fresh run 49291726348 (4 parts); compare its search-seed rows with `data/*_cells.csv` (main's headline driver changed for run 9); front on (years, never nine, payers) under the 5% limit; report with the plot and the S1 answers table (the ruling lists five); which parameters run 10 should vary (x and k_ln sit on their upper bounds); State done.
- **Decisions:** the limit is read on the worst of the 14 cells, the 7-cell mean written beside; refinement ran on the earlier breach-and-years scores (the finish list landed after), with CMA-ES since the set had 3 points; rate_control not searched, its ladder now starts at 1.0.
- **Gotchas:** never-nine and payers exist only for the fresh run's 36 rules, so that front is over them, not all 586.
- **Resume:** Mode: Automated; branch `code/400-finish`; `python project/tools/decode_read.py` reads the printed files.
- **Not run:** the report and plot.
- **State:** hold; fresh run 49291726348 started, not read (commit c3f9fbfb).
<!-- progress:end -->

### Change report: 400c S1 (2026-12-13)
- Task: 400c S1, on the levers on `main` without waiting for 399c.
- Files changed: `results/council-search/run.py` (new, the driver); `.github/workflows/council-search.yml` (new, caller); `results/council-search/design.md` (rewritten); this brief (notes).
- What is different now: the rule search has a driver with identity, screen, design and fresh stages, and a design with its cost for approval. No search has run.
- New or changed interfaces: `run.py --stage identity|screen|design|fresh [--sobol-m --extra --rules --parts --part --workers --out --smoke --list]`; workflow "council search (400c)".
- Acceptance criteria: fresh-seed front beside search front: not met (S2). Pace-only council and unreactive baseline on the same plot: not met (in the design rules; no plot yet). No rule chosen: met. Identity that a rule at the default equals its cell: written, run started, not read. Cost table in design.md: met, as estimates.
- Deviations from the brief: started before 399c (the guru's instruction); no report, tables or plot yet; local refinement not written until the method is picked.
- Risks / follow-ups: the identity run is the driver's first execution and may fail on an attribute or shape; the cost table is an estimate until its wall times are read; full plan about 27 job-hours.
- Instruction friction: none.
- Verification: `check_agent_docs.py` exit 0; `build_lane_plan.py --check` exit 0; `ast.parse` of the driver and YAML load of the caller, ok. Study run 49165490206 (commit c8de0d8b), started, not read; no artifact sha256 yet.
- Overview sections likely needing an update: none.
- Commit / branch: c8de0d8b, `code/400-search-driver`, PR 204.

### Change report: 400c S2, identity and screen start (2026-12-13)
- Task: add the `rate_control` row; S2 identity run, then the screen.
- Files changed: `results/council-search/run.py` (the row, the rate context wrapper, a fifth identity, passes and unsettled columns); `.github/workflows/council-search.yml` (`[screen]` push marker, 2 parts); `results/council-search/design.md` (row, measured cell times, the guru's answers); `project/brief-suggestions.md` (one entry); this brief.
- What is different now: rules can turn on 399c's rate multiplier; the screen is running.
- New or changed interfaces: `PARAMS` row `rate_control`; push marker `[screen]`.
- Acceptance criteria: identity that a rule at the default equals its cell: met (run 49167189811, five of five, array by array). Fresh-seed front, pace-only and unreactive on one plot: not met yet (S2 continues). No rule chosen: met.
- Deviations from the brief: S2 runs on the branch before PR 204 merges (the screen starts by push marker); `main` was merged into the branch.
- Risks / follow-ups: rate-control and controlled-threshold cells cost about 7 to 14 plain cells; the rate control cannot be searched together with the descents.
- Instruction friction: none.
- Verification: `check_agent_docs.py` exit 0, `build_lane_plan.py --check` exit 0 (before the identity commit); identity runs 49165490206 (c8de0d8b) and 49167189811 (2fbbbbaa) read, success; `standard-checks` 49167194226 success; screen 49169249689 and `standard-checks` 49169256152 started, not read.
- Overview sections likely needing an update: none.
- Commit / branch: eddaa7e4, `code/400-search-driver`, PR 204.

### Change report: 400c S2, screen read and design start (2026-12-14)
- Task: read the screen, start the design stage.
- Files changed: `results/council-search/screen.md` and `data/screen_scores.csv`, `data/screen_cells.csv` (new); `.github/workflows/council-search.yml` (`[design]` push marker, 3 parts, larger print limit); `design.md` (the design stage); this brief.
- What is different now: the screen is read; five screen parameters are kept; the design stage is running.
- New or changed interfaces: push marker `[design]`.
- Acceptance criteria: identity met (run 49167189811). Pace-only council and unreactive baseline: in the design's reference points; no plot yet. Fresh-seed front: not met yet. No rule chosen: met.
- Deviations from the brief: none.
- Risks / follow-ups: the design samples 80% of rules with a cap and 80% with a descending threshold, so many will be dominated; the take's volatility does not depend on the council settings.
- Instruction friction: none.
- Verification: screen run 49169249689 read, success, decoded files match their printed sha256; `check_agent_docs.py` and `build_lane_plan.py --check` exit 0 before the commit; design 49222128091 and `standard-checks` 49222134711 started, not read.
- Overview sections likely needing an update: none.
- Commit / branch: 759183a8 (on `main` with PR 204); this note on `code/400-search-driver`.

### Change report: 400c S2, design read and refinement start (2026-12-14)
- Task: read the design stage, start the refinement.
- Files changed: `results/council-search/design-read.md`, `data/design_cells.csv` (new); `run.py` (`--stage refine`); `council-search.yml` (`[refine]` marker, `cma` pin); `design.md`; this brief.
- What is different now: the design is read and the CMA-ES refinement is running.
- New or changed interfaces: `run.py --stage refine --parts 4 --gens N [--hours H]`.
- Acceptance criteria: identity met. Pace-only and unreactive reference points scored; no plot yet. Fresh-seed front: not met yet. No rule chosen: met.
- Deviations from the brief: none.
- Risks / follow-ups: the zero-breach end of the front sits on the x bound (70), so the range may be binding.
- Instruction friction: none.
- Verification: design run 49222128091 read, success, decoded files match their printed sha256; `check_agent_docs.py` and `build_lane_plan.py --check` exit 0; refinement 49250883347 started, not read (all four parts still running 10 minutes in).
- Overview sections likely needing an update: none.
- Commit / branch: 0b9299ab, `code/400-design-note`, PR 209.
