# 396: A flow-limited fund rule: a cap on what the fund pays out each year, beside the stock cap

- **Status:** underway: S1 merged (PR 185); S2 is PR 190 in checks
- **Agent:** 5
- **Needs:** none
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

## Next in this agent's plan (guru, 2026-12-13 afternoon)
When this brief is at the point where you are waiting for a run, for the author or for the guru, do the next item at once; do not wait idle. Your list from here:
1. 404c the pack lines still at the old forecast (`project/briefs/open/404c*`; start its S1 once 389c S2 is read; until then read OA-20261213-01 and prepare the table of Table A.5 figures)
PR 190 (396c S2) is in checks: read it, then wait for the run by the schedule or go on. Rules: stop at any stage that stops for the author or the guru (push it, say what waits); stack on your own open PR's branch if a Need is unmerged; update every progress block as you go; mode is the author's (`AGENTS.md`, Modes), Manual unless named.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 accepted (rulings in design note section 9). S2 on branch `code/396-flow` (391c is merged; main merged in): `core/flow_rule.py`, waterfall hooks (replacement and planned draws, carry), council R1 (`flow_aware`), runner plumbing, levers `flow_cap`, `flow_cap_level`, `flow_cap_k` (register, provenance md and csv, smoke), `test_flow_rule.py` (identity with the rule off or a ceiling above every draw, with the council and the stock cap; forms by hand; carry; refunds never limited; R1), budget rows, tripwire re-pinned (levers_sha256 only), pace.md section.
- **Next:** S3: a one-part Actions read of the uncapped draw as a share of GDP to set the `gdp` levels (author's ruling 1), then the driver, workflow and matrix. Needs the guru's reading of 391c (merge of #180) first; S3 not started.
- **Decisions:** the author's six rulings (design note section 9).
- **Gotchas:** A flow cap creates breach years by construction. A pound unpaid for k years counts k times in `unmet` sums.
- **Resume:** Mode: Automated. Read the PR's checks; then S3 when the author or guru gives the word.
- **Not run:** S3 (no study, no one-part read).
- **State:** review (S2)
<!-- progress:end -->
