# 538: Run future studies coarse first, then refine

- **Status:** ready; agent 2; S1 after 539c S1; S2 may start (508c is merged)
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-28
- **Depends on:** none (S2 uses 508c's results as the baseline)
- **Read:** OA-20261228-01 (`project/inbox/from-openai/`); `results/488c-confirmation/` and `results/489c-tails/` rows and drivers; `results/508c-new-design/run.py` (on `code/508-new-design`, read only)

## Goal
508c's data will be produced again whenever assumptions or sources change. The next run should cost much less for the same conclusions: a coarse pass, finer runs only where needed, data built up from there.

## Decisions (author, 2026-12-28)
508c is the baseline. Nothing here edits or stops it. Later the same day the author ruled that 508c applies the speedups and reruns in full (508c S3): S2 uses the rerun rows.

Ruled on S1's report section 5, before 508c's rows were read: **option B** for the core cells; its thresholds for when a lever moves the result; tails from the worst six of every arm, ten seeds each. **No automated driver yet:** S2 is the backtest on 508c, and a driver only if the author asks after it.

## Design
1. **Levels.** Say what coarse and fine mean on each axis: paths, seeds, scenarios, lever values. Every level adds to the one before; nothing is run twice.
2. **What refines.** Rules fixed before a run: near a decision boundary, a difference from the comparator above a stated size (compare cells on the same seed), seeds that disagree, any rare outcome. A list of cells always run in full. Tails chosen from every arm.
3. **Store.** Each cell and seed is kept with what produced it (code, parameters, data), so a changed assumption reruns only the cells it touches. State what cannot safely be reused.
4. **Backtest.** Apply the rules to existing full results and count what they would have missed or changed: 488c and 489c first, 508c when it lands.
5. **Proof.** The method passes if it reaches the full run's conclusions (ranking, the recommended policy, the worst six, which levers move the result). Report the cost of each.

## Touches
`results/538c-coarse-to-fine/`, `project/progress/538c.md`, `project/brief-suggestions.md`. No model change.

## Stages and session budget
- S1: seed spread and backtest on 488c and 489c; proposed levels and thresholds. Push and stop for the author to rule on the thresholds.
- S2: after 508c, the backtest on it with the ruled rules unchanged. Report, pull request.

## Acceptance criteria
Thresholds are written before the 508c backtest is read. Every claim of a saving shows what would have been missed.

## Checks to run
`check_agent_docs.py`, `build_lane_plan.py --check`, the driver's smallest case.

## Out of scope
Editing 508c or its runs; a full study run; speeding up the model (537c).

## Open questions
The thresholds (end of S1).

## After 508c's rerun (guru with the author, 2026-12-28)

Test against the rerun's rows. A full run now takes hours, not days: state the saving against the new cost.

## Released 2026-12-29: order and conflicts (author, with the guru)

- S2 reads rows only and needs few runners. It may be read on the rerun's core rows once they are complete, but reports only with the tails in.
- No code conflict: no model change.
