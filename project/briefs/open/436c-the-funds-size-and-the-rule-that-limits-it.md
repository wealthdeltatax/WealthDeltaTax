# 436: The fund's size and the rule that limits it

- **Status:** hold; waits for 427c (the base and the pins), then a free agent
- **Agent:** none
- **Needs:** 427c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-17
- **Depends on:** 336c; 360c; 361c; 391c; 426c; 431c; 433c
- **Read:** `model-specs/fund-cap.md`; `results/fund-cap/`, `results/fund-cap-trace/report.md`; `results/headline/run9-report.md` (the 391c cap arms); `results/fund-size-rule/report.md` and `report_s3b.md` (426c); `results/architecture/report.md` and `model-specs/refund-architecture.md` (431c); `model-specs/pension-lien-default` is not a file: see `results/pension-lien-default/base-tables.md` (433c)

## Goal
The fund's size is the author's main worry: the year-100 median is 4 to 16 times GDP (2.0 to 32 cell by cell) at x 10 to 70, compounding, above the endowment identity (about 1.9 to 3.4 times GDP), and by year 300 it is not physical. Four studies limited it by a rule: the cap (336c, 391c; 360c and 361c its trace), 426c's actuarial rule (failed: it releases early surplus and cannot rebuild), and 431c's gate (retention m 0, 0.25, 0.5 gives 4.5, 5.9, 8.4 times GDP at x 34, bought with more paths that never finish the nine). No one study ran them side by side. **Which rule, if any, brings the fund near what the gap needs without breaching or stalling the replacement, and what does each cost?** Which rule is a council decision; the model shows each.

## Decisions (author, 2026-12-17)
Run the rules side by side and against the endowment identity. The fund is reported as a multiple of GDP and of the asset base in every cell.

## Design
1. **S1: the inventory and the grid (read only).** What each rule's lever is and its default (`fund_cap_gdp` and its release modes `replace`, `replace_safe`, `rebate`; the 431c gate's tolerance, retention and commitment; architecture A, B or C; 426c's `fund_size_rule` and `commit_basis`); which combinations are legal; the endowment identity as the model computes it; the cost of the grid. Stop for the guru's approval before S2.
2. **S2: the arms**, on the same paths (situations a and b; paces x 10, 34, 70; the proactive council lag 1; fund return 3.5, 4.74, 5.5% since the fund's size depends on r - g; the pension lien at its default; three seeds, 1,000 paths):
   - **Uncapped** (the reference);
   - **the GDP-form cap** at 3, 5 and 10 times GDP, release `replace` (and `replace_safe` at 5);
   - **the gate** at tolerance 1.00, 0.90, 0.75, retention 0, 0.25, 0.5, commitment `step` and `completion` (architectures A, B and C as one gated arm unless S1 finds a reason to separate them: 431c found them nearly equal);
   - **426c's rule** as built, a reference cell only;
   - **cap with gate** at one cell, to show the interaction.
3. **S3: the run** (Actions; `[dry]` then `[run]`), predictions written first.
4. **S4: the report.** Per arm and cell: the fund at years 50, 100 and 300 as a multiple of GDP and of the asset base (listed equity about 40 times GDP, 413c), against the endowment identity; breach; years to six and nine; the share of paths that never finish the nine; years the gate is shut; reversals; the cap's release and what it buys (years saved); unpaid refunds and the Treasury claim. Say which settings bring the fund within a stated multiple of the identity without breaching, and which stall the nine.

## Touches
`results/fund-rules/` (new: driver, report, tables, workflow `436c fund rules`); no model change.

## Stages and session budget
- S1: inventory and grid. Checkpoint: pushed; the guru approves before S2.
- S2 and S3: the arms and the run. Checkpoint: pushed.
- S4: the report. Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
The state of `main` after 427c. Early check: the uncapped cell reproduces 433c S4's lien-on base and 431c's fund figures (4 to 16 times GDP) with all rules off; stop and ask on any difference.

## Acceptance criteria
Every rule is reported on the same paths with the fund against GDP, the asset base and the identity; the report names the settings that hold the fund near the identity without breaching, and what each costs in time and in never-finished paths; no default is chosen.

## Checks to run
The driver's test, `check_agent_docs.py`, `build_lane_plan.py --check`, `test_budget.py` on the pull request; the run on Actions.

## Out of scope
Choosing a rule (a council decision); a new rule (a later brief if this shows a gap); backstop credibility; changing a default; political and practical implementation.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/436c.md`.
