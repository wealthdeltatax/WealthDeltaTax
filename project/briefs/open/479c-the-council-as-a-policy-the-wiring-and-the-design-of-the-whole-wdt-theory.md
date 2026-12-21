# 479c: The council as a policy: the wiring, and the design of the whole WDT (theory, no runs)

- **Status:** ready; agent 2 (author, 2026-12-21); a design brief: read code, write documents, run nothing; stops for the author after S1; Manual mode
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** the author after S1 (the council's action set: which levers the model lets the council move, and which stay set per scenario)
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 442c (run 11, retired); 450c and 456c (the cap and the gate, retired); 320c, 364c, 386c, 268c (the council briefs, retired); 475c (run 13: the behavioural side, held) reads this; 461c (run 12) does not wait for it
- **Read:** `model/model_v3/core/{council,replacement,waterfall,fund_gap,fund_size,levy,schedule,window,support}.py`; `model/model_v3/levers.json`; `model-specs/architecture.md`, `lever-register.md`; the retired briefs above and `results/442c-run11/report.md`; `project/decisions.md` (2026-12-21); `project/inbox/from-openai/OA-20261221-03-assessment-new-model-and-briefs.md`, `OA-20261217-05-sovereign-fund-gdp-comparisons.md`; `project/briefs/open/475c-*.md`, `461c-*.md`. The 417c findings (`project/audit/spirit/findings.md`) are on the branch `code/417-spirit-audit`, not on `main` until that PR merges: read them with `git show` for F1 to F19.

## What the author asked (2026-12-21)
The model has all its components (assessment windows, a proactive council, reserves, the fund cap, the threshold control, fund returns funding the retirement, the corporate levy) but they are tested one at a time and are not wired into one design. The author wants the WDT designed as a whole, theoretically first, before more runs: what the council is, what it sees and moves, what is swept as unknown, and what the outputs are. The model of record (438c) is not frozen until this is settled.

## The council, as the author describes it (the problem to wire)
- **Objective:** retire the taxes as fast as possible, **without breaking the refund promise** and without draining the fund; the fund has to grow to a target size, so its returns help fund later retirement.
- **Actions the council uses:** thresholds; rate parameters; the pace of retirement (including pauses and reversals); the fund target size and how fast to approach it; the corporate levy rates on unattributable and foreign-owned wealth.
- **Unknowns, swept (never one value):** the assessment windows (a weighted mix across the taxpayer base); the asset composition; GDP growth; the fund return.
- **Fixed rules (author, 2026-12-21):**
  1. **Strictly no breach.** In two tiers, both recorded: tier 1, the refund reserve S is drawn on and L covers it (a near-miss, already a very bad scenario, counted as a design failure); tier 2, L cannot cover it (the breach of the promise, the collapse case).
  2. **The council sees only the past.** Rules use observed signals and trailing averages only; no forecast of the world. The control lag is swept (1, 2, 3 years) as a stress dial. The council's own published schedule (the `ahead` steps of `fund_gap`) is its plan, not a forecast, and is allowed.
  3. Model focus only: the politics of changing the levers is out of scope.

## Stages
**S1: the inventory, the wiring and the gaps (documents, no runs).** Stop for the author after S1.
1. **A wiring diagram** (a table and a drawing): the observed signals (cash, S, L, D, receipts, the fund against its target, completion pace, realised shortfalls), the council rule, the actions, and the model state they change. Mark every link: in code (file and line), partly in code or off by default, missing. Start from what the guru read and check each claim: pace and lag are wired; the reserve targets as the pace lever (320c) and the threshold as a second control (386c) are wired; the fund cap is off and the version that follows the gap fails (450c); the corporate levy is a constant with no off value and no council control; a negative step reinstates pro rata; whether tier 1 is recorded apart from tier 2 is not known.
2. **The action set:** for each lever the author named and the ones listed below, say who sets it in the model today (the council rule, set once per scenario cell, or exogenous), what it moves, when, and in response to what signal. Candidates the author's list may be missing: the retired-tax order and the indexation rule; the verification and audit rate (417c F6: it decides whether understating loses); the fund's risk allocation (its return and volatility); the release of excess above the target to the Treasury; a backstop or Treasury draw in a stress year (`treasury_draw`; the default promise regime has no backstop); the opening fund or seed; the market response to the fund's size (Chen 2004 is in the source ledger); the route mix. Say which of these the model could take with a small change.
3. **The gap list with a size estimate** for each missing link (a lever to add, a reaction function to write, a flag to record), so the author can choose.
4. **The tier-1 flag:** is it recorded? If not, say where it would be recorded and the cost.
**S2: the design (documents, no runs).**
1. **The exogenous scenarios.** The window mix as a simplex of the 11 types of run 11 collapsed to three axes: the mean window length, the share synchronised (the bad corner: n2 synchronised raised the peak refund in all 30 cells), and the share staggered, with the pure arms as corners; asset composition; GDP growth; the fund return; the control lag. Add stress scenarios chosen to reach the rare events (low return, slow growth, a bad window mix together). State how many paths a claim of "no breach" needs: a 0 in 1,000 paths is consistent with a true rate up to about 0.3%.
2. **The policy classes to compare:** a small set of simple rules, each with few parameters, built only from observed signals and trailing averages (for example a proportional controller on the gap between the fund and its target; a pace that pauses when S falls below a share of S*; a threshold that follows the stall of completion). Never tuned to future knowledge. For each: the parameters swept, and the signal it reads.
3. **The stacked arm and the interaction plan.** Which operator levers belong in a stacked "full design" arm (the author decides after S1); the leave-one-out and add-one-in design (about 2k runs, not 2^k); the pairs expected to interact (synchronised windows against a fast pace; cap release against the reserve targets; the threshold raise against the block).
4. **The outputs, reconciled** against the author's specification and the run 12 list (R5 to R11, the burden pair, the block, the tolerant zone): what is missing. Include the headline the whole design needs, a **frontier of the speed of retirement against the tiers of breach, across the swept scenarios, with the worst case beside the median**, the time to reach the fund target, and the council's action count.
5. **A cost estimate and a staged run plan** (runner-hours against run 11's ~45), and where it would live (a later run, or inside run 12 or 13). No run is started by this brief.
6. **What the model of record should freeze** once the design settles: a short list for 438c.

## Done when
`results/479c-council-design/` holds `wiring.md` (the diagram and table, S1), `gaps.md` (S1), `design.md` (S2: scenarios, policy classes, stack and interaction plan, outputs, run plan); every claim about the code cites a file and line; the author has read S1's action-set question and answered it; `check_agent_docs.py` and `build_lane_plan.py --check` pass.

## Out of scope
Any run or model change; a forecast in the council; the politics of the council; the papers (we are building fresh); spouse transfers and database schemes; run 13's behavioural responses (475c: this brief only says where they would plug in).
