# 433: The pension-gain lien on by default

- **Status:** unassigned; ready (Needs none); the author names the agent
- **Agent:** none
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-16
- **Depends on:** 421c; 425c
- **Read:** `results/pension-lien/report.md` (425c); `results/receipts-trace/report.md` (421c); `model-specs/household-arm-paths.md` (N18); `model/model_v3/levers.json` (`pension_gain_lien` and its note); `runner/switches.py`; `core/kernel.py` (`assess`); `project/progress/done/425c.md`; `project/briefs/open/427c-the-base-and-the-pins-before-run-10.md`

## Goal
Author's ruling 2026-12-16: **the lien is on by default.** 421c found 42% of the assessed gain tax (63% with the threshold in pounds) on pension lines with no units on any route was charged to no route; 425c collects it as a lien settled at death, up to the pension (138c). With the switch on: receipts x1.42 (gdp_pc), x1.03 (asset), x2.32 (none); fund +1.1, +0.05, +3.1%; breach -0.6 to 0 points; lien stock 34.5% of GDP at year 100 (one seed, situation a, x 10). Make it the base, with every consequence of a changed default stated and every changed pin recaptured, and trace the one thing 425c left open: why the assessed gain tax falls with the switch on (699.1 to 625.1 bn in the first cell; 1,278.2 to 1,012.7 with the threshold in pounds).

## Decisions (author, 2026-12-16)
On by default. The author's word recaptures the pins that this change moves and **only those**; any other change to a pin stops the work and is reported. Spouse transfers and defined-benefit schemes stay out of scope ("we model that the lien gets collected"). Model focus only.

## Design
1. **S1: trace the assessed-tax drop.** In the 425c cell (none, `gdp_pc`, x 10, 1,000 paths, seed 20261118) compare off and on per line: the line's wealth path, its later gains, and its assessed tax by year. Say whether the drop is a mechanism the model should have (the lien's carrying changes the line's later wealth) or an error (double-counting, a lost line). Report one table. If it is an error, stop and report to the guru before S2.
2. **S2: flip the default.** `pension_gain_lien: "on"` in `levers.json` and the code default; keep `off` as a labelled arm (a run can still set it) so 421c's world is reproducible. Update the lever register, the note in `levers.json` ("a scenario, not the author's default" is now false), `household-arm-paths.md` N18, the 427c switch table row, and any report text that says "off by default".
3. **S3: pins and checks.** List every smoke entry, tripwire row, equality test, budget row and 20-path number that moves; recapture only those, naming each with before and after; confirm the arms that do not read the household arm are byte-identical. The neutral cell counts (212/2 a, 184/0 b) and the 423c cells (15.1% a, 0.5% b) will move if they run the household arm: report the new values and which are household-arm cells.
4. **S4: the base restated.** One short table of the headline numbers before and after (breach, fund at year 100, receipts, years to six and nine) on the run 9 cells that matter, from a single Actions run (`[dry]` then `[run]`), three seeds, situations a and b, x 10 and x 34.

## Touches
`model/model_v3/levers.json`, `runner/switches.py`, `core/kernel.py` only if S1 finds an error, `lever_smoke/`, `model-specs/lever-register.md`, `household-arm-paths.md`, the tripwire and equality pins named in S3, `results/pension-lien-default/` (new: driver, report, workflow `433c lien default`).

## Stages and session budget
- S1: the trace. Checkpoint: pushed; the guru reads before S2.
- S2 and S3: the flip and the pins. Checkpoint: PR green.
- S4: the restated base. Checkpoint: pushed.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
With the switch off, reproduce 425c's off cells (assessed 699.1, to nothing 294.0, breach 22.7%) before any change; stop if not.

## Acceptance criteria
The assessed-tax drop is explained with a table; the default is on in code, register and docs; every moved pin is named with before and after, and none other moved; the lien arm off still reproduces 421c; the restated headline table names the tree and run ids.

## Checks to run
`test_budget.py`, the lever smoke, the tripwire and equality tests on the pull request (full path, not a gate skip); the S4 run on Actions.

## Out of scope
Spouse transfers; defined-benefit schemes; changing the lien's rate, recourse or settlement rule (138c); any other default; political and practical implementation.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/433c.md`.
