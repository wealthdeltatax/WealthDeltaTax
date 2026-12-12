# 386: The threshold as a second control for the proactive council

- **Status:** ready; 364c is merged (the author released it 2026-12-12); S1 with the threshold reversible
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (the exemption-threshold discussion; the author's answers 1 to 4)
- **Depends on:** 364c (S2 merged); 385c (the threshold grid, read); 382c (the runway signal); 298c and 317c (the threshold path lever)
- **Read:** `project/briefs/open/364c-*.md` (the design as built); `model/model_v3/core/threshold.py`; `model-specs/phased-threshold-plan.md` (the triggered rule); `results/failure-archetypes/report.md`; `results/threshold-map/report.md`; 385c's report

## Goal
The author wants the threshold as a second instrument of the proactive council (2026-12-12): when the runway is short the council can lower the threshold, adding payers and receipts, instead of or as well as slowing or reversing the replacement of taxes. The trade is political: a lower threshold widens the payer base; a reversal reinstates a tax. The map shows what each instrument buys and what the two together do.

## Design
The council's second instrument: a discrete menu of threshold steps (the 317c ladder, down one step at a time) read from the same runway signal as the pace (the runway is the only information, never the situation), with the same anti-oscillation parts (dead band, smoothed runway, a limit of one step a year, a minimum dwell). Whether the threshold can also be raised again is the S1 question: one-way (down only, the 317c trigger), or symmetric with a limit; S1 writes both with a hand case and marks the political asymmetry (a raised threshold removes payers; a reversed tax reinstates one), and the guru brings the choice to the author. Stability now needs the threshold to have stopped moving as well as the pace. Outputs: time to stable and the retired share at stability as in 364c, the threshold level at stability, the payer share, the number of threshold steps, and the split of the council's effort between the two instruments (years reversing, years stepping the threshold). Each result beside the 288c unreactive cell and 364c's pace-only cell for the same case. The levers off are byte for byte 364c.

## Stages
- S1: the design note with both threshold options and a hand case each; no model change
- S2: the lever, spec, tests, tripwire re-pin; default byte for byte 364c
- S3: the study over the 385c grid's reference cells, read, `results/proactive-council-threshold/report.md`

## Touches
`model/model_v3/core/threshold.py`, `core/replacement.py` (the control), `levers.json`, `model-specs/lever-register.md`, `model-specs/pace.md`, tests, `results/proactive-council-threshold/`, the tripwire baseline.

## Acceptance criteria
- Every lever off is byte for byte the 364c result; budget and tripwire pass.
- The control reads only information available that year, never the situation label (a test).
- The study reports each result beside the unreactive and pace-only cells, with no chosen setting.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the model tripwire; the budget and lever-register tests; the model suite.

## Out of scope
Choosing a threshold path or a setting; the cap; behavioural responses to the path.

## Open questions
Whether the threshold can be raised again (S1, then the author).

## Guru update 2026-12-12 (new information)
Inputs now available: the three failure axes (severity, persistence, runway from year 50), the 342c bracket, and the 385c grid (three seeds, joint pace x threshold). The threshold path levers are `fixed`, `descending` (298c) and `triggered` (317c). S1 question for the author remains: whether the threshold can be raised again once lowered. Stays held on 364c.

## Author ruling 2026-12-12 (reversible)
The threshold is a true two-way control: it can be lowered and raised again. S1's question is answered. Design the path lever and the control so a raise is a first-class move (with the same anti-oscillation rules as the pace levels: dead band, smoothed runway, step limit, minimum dwell). Stays held on 364c.

## Next in this agent's plan (guru, 2026-12-12 night)
The author is away; the guru merges only when the author asks, so do not wait for a merge. When this brief is finished (its PR open, its checks read, its progress block set to review), start the next brief on the list at once and keep going down the list:
1. 399c multi-instrument council (`project/briefs/open/399*`)
Rules for the run of work: (1) If the next brief's Needs are not merged yet, stack: branch from your own open PR's branch, and say so in the PR; if the Need is another agent's, do the part of the next brief that does not need it (its S1 design note or reading), push it, and go to the one after. (2) Stop at any stage that says it stops for the author or the guru (a design note to be accepted, a grid to be approved, a ruling): push it, set the progress block to say what waits and for whom, and move to the next brief. (3) Poll your own runs to the end and read them (the author lifted the no-polling rule for this session for each agent). (4) Update every brief's progress block as you go; if all remaining briefs are blocked, write what blocks each in your last progress block and stop.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 design note; S2 the `controlled` threshold path (`core/threshold.py`, runner passes `_controlled`, watch mode in `council.py`/`replacement.py`/`fund_switches.py`), `levers.json`, register, `pace.md`, `lever_smoke.json`, tests, budgets, tripwire re-pin; local rough runs of the lever pass.
- **Next:** S3: read the study (core and variants, run started by the [run] commit), write report.md and tables.md, change report
- **Decisions:** two-way per the author's ruling; defaults are assumptions (bands 20/40, ladder 4 to 0.5, 6 steps); `runner.py` is outside the brief's Touches and is needed for the passes.
- **Gotchas:** the threshold of year t reads runway through year t-1; cost is passes times a run; the study hooks (`results/headline/run.py`) inherit `Replacement`, so `r['repl']['runway']` reaches the passes.
- **Resume:** none.
- **Not run:** the study at full size (started); smoke of the driver passed (50 paths, 30 years).
- **State:** working
<!-- progress:end -->
