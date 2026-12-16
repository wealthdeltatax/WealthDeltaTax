# 415: Run 10 (provisional): a viability map

- **Status:** hold; Held until refined (author, 2026-12-14): the author wants every open brief finished and 407c done before any of this starts. Staged after 407c. Nothing here is released until the guru says so. Provisional: the author expects more to be added before it is released.
- **Agent:** none
- **Needs:** 408c, 409c, 410c, 411c, 412c, 413c, 414w, 421c, 423c, 424c, 425c, 426c, 427c, 431c, 433c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** 392c; 399c; 400c; 408c to 413c
- **Read:** The reports of 408c to 413c; `results/headline/run9-report.md`; `project/next-phase.md`

## Goal
One full run of the viability map, on the levers and findings of the briefs before it. Provisional: axes and arms are the list below, and the author will add more before release. No rush (author, 2026-12-14).

## Design (provisional)
- Pace x to 100, with a few cells beyond (to about 150) so the upper end is implausible or a constant failure and shows the boundary of the investigation (author, 2026-12-15).
- Continuous wealth-growth axis 0.5 to 3% and fund-return axis 2.5 to 5.5%, with the size-dependent return (413c) as an option.
- Proactive council (lag 1); rate only rises (399c); the 400c front schedule; levy size and threshold.
- The 409c two-phase council, the 410c required-tax reduction (assumed, with a zero arm), the 411c corporate burden arm as arms; the 412c top-up, the cover switch and the productivity effect are parked (`project/parked-levers.md`); a fund-size arm from 426c, beside the unconstrained fund; the pension lien (425c) in every arm.
- The two-phase council as a wide sweep: the cap `p2_f` 0.1 to 0.75, the switch year 5 to 60, the fast-phase pace x 20 to 100; coarse first (two seeds, 500 paths), then refined where it matters. How extreme is a council judgement; a wide sweep is a better start than none (author, 2026-12-15).
- Three seeds for every arm (author, 2026-12-15); the per-path council and shape outputs stored, so "which paths" can be answered (408c; author, 2026-12-15); the arms on the post-389c base (212 and 184 at the neutral cell), not the 268c counts.
- Axes ruled by the author (2026-12-15): add all of these as labelled arms: the threshold indexation switch (lever in 424c; GDP per head, as now, against asset values; both shown, labelled: which one is a council decision, not the model's), the 410c required-tax cut R (zero, 5, 10), the 411c corporate coupling, the 413c size-dependent return (z 0.2, 1, 5). The 409c two-phase arm is added when its sweep is read.
- Report breach, years to six, years to nine and payers, for each, with the predictions written before dispatch (the 392c pattern: predictions file, `[dry]`, then `[run]`, tolerance 1e-8 relative).

## Touches
`results/headline/` pattern (new `results/run10/`); a workflow caller named `415c run 10 viability map`.

## Stages and session budget
- S1: the design and predictions, ruled by the author. Checkpoint: pushed.
- S2: `[dry]`, then `[run]`. Checkpoint: report pushed.

## Acceptance criteria
Every arm has its prediction scored in the report; the map names where the model's conclusions hold and where they fail.

## Checks to run
`standard-checks`; the dry run; the full run on Actions.

## Out of scope
Papers; political and practical implementation.

## Open questions
None open on axes (ruled 2026-12-15); the threshold indexation switch needs a lever if none exists (check `threshold.py` first).

## Implementation notes
Progress and change reports: `project/progress/415c.md` (the agent's file, 407c).
