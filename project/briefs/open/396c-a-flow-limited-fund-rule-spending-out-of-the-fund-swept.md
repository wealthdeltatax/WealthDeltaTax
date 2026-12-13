# 396: A flow-limited fund rule: a cap on what the fund pays out each year, beside the stock cap

- **Status:** hold; after 391c is read (the stock cap comes first); a design decision for the author
- **Agent:** 5
- **Needs:** 391c
- **Length:** 3
- **Asks:** After 391c: which flow rule, if any, to build (a share of the fund, a share of GDP, or a smoothed average); whether it replaces or sits beside the council runway signal
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 383c (done: why L grows); 391c (the stock cap); 364c (the council); `project/inbox/from-openai/` and `research/notes/OA-20261127-03-drawdown-smoothing-and-protection.md`
- **Read:** `results/fund-size/report.md`; `results/proactive-council/design.md`; `results/failure-archetypes/report.md` (the slow late drain, runway); `research/notes/OA-20261127-03-drawdown-smoothing-and-protection.md`, `OA-20261127-01-fund-caps-and-excess-release.md`; `model-specs/pace.md`; `model/model_v3/core/waterfall.py`

## Goal
The stock cap (391c) limits how big the fund gets. The failures in run 8 are a slow late drain: L peaks around year 100 to 120 and then runs out of runway, so the question a flow rule answers is how fast the fund may be spent. This brief builds the flow rule and sweeps it beside the stock cap and the proactive council.

## Design (proposed; the author chooses after 391c)
A flow cap limits what the fund pays toward the replaced taxes in a year to a share of either its own size (an endowment rule, say 2 to 6%), of GDP, or of a smoothed three- to five-year average of its balance (a smoothing rule, as in the drawdown note). The remainder of the shortfall in a capped year is a gap that the council sees as lost runway; the proactive council reads it as it already reads D. Cells: the flow rule off and on at three levels per form, the stock cap off and at the 391c values the author keeps, the proactive council at its base and lag 1, situations (a) and (b), the 288c grid points x 10, 20 and 30 at N1. Read on the three failure axes against the unreactive baseline and the 391c cells.

## Touches
`model/model_v3/core/` (a spending-rule module and its hook in the waterfall), `levers.json`, `model-specs/lever-register.md`, `runner.py`, `conftest.py` layer table, `architecture.md` rows and totals, the tripwire baseline, a study driver and caller workflow, tests (the Touches checklist in `brief-template.md`).

## Stages
- S1: the design note (forms, interaction with the stock cap and the council, what a capped year does to the gap), accepted by the author. Checkpoint: pushed
- S2: the lever, tests, the identity (rule off equals 364c's cells), the tripwire re-pin
- S3: the study on Actions (one part first), `results/flow-limited-fund/report.md`

## Acceptance criteria
- With the rule off, the cells equal 364c's and 391c's for the same paths.
- The report reads every cell against the unreactive baseline and the stock cap, names the interaction with the council, and chooses no setting.

## Checks to run
The lever tests, the identity, the tripwire, the Actions run.

## Out of scope
Choosing a rule or level; an equity allocation of L; the threshold control (386c).

## Open questions
The Asks. S1 stops for the author's reading before S2.

## Next in this agent's plan (guru, 2026-12-12 night)
This is the last brief on your list tonight. When it is finished (PR open, checks read, progress block set), wait on your runs by the Automated schedule in `AGENTS.md` (Modes) and read them, then write what you would do next in the progress block and stop.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 (design note, rulings in section 9), S2 (PR #190: the lever, waterfall hooks, council R1, tests, tripwire), S3 (this PR #192): driver, workflow, two probes (49111089137, 49113092576), the matrix 49115515481 (six jobs, green), identity check (the flow-off rows equal 391c's driver re-run on main, run 49119743029, every column), report `results/flow-limited-fund/report.md`, data in `results/flow-limited-fund/data/`.
- **Next:** the author and the guru read the report. Read this first: a flow ceiling makes breach years by construction; in no cell does it take a failing council to a non-failing one; with the proactive council every ceiling adds breach years, and R1 (reading the ceiling) lowers severity and persistence but not ever-breach. No setting chosen.
- **Decisions:** the author's six rulings (design note section 9); gdp levels 5, 10, 20 % of GDP set from the second probe (author may move them).
- **Gotchas:** 389c (pack rebase) merged between the 391c data and this run, so the 391c report's numbers moved (a x10 unreactive 15.1, not 15.8; proactive with 5 x GDP 72.1, not 69.5); the 391c driver on main reproduces the new numbers. `share` and `smooth` give the same tiers. Retirement shares rise under the ceiling with R0 because the council is blind to it (cuts on an unpaying fund).
- **Resume:** Mode: Automated. Nothing left to run for 396c.
- **Not run:** nothing planned; a 364c re-run on the new pack was not done.
- **State:** review (S3)
<!-- progress:end -->
