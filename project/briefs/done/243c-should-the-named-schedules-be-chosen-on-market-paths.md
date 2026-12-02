# 243: Should the named schedules be chosen on market paths? (decision first, then a rerun)

- **Status:** done; decided by default 2026-12-02 (option 1: schedules chosen on fixed gains, shortfall reported under market paths; revisit after 238c and 239c)
- **Agent:** none
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** run 4 (0 of 3 points met their target), 221c (the feasibility map)
- **Read:** `results/final-run/2026-12-02-run4/run-record.md`; `model/model_v3/runner/` (the split run's plan job: feasibility map, named schedules); `results/household-headline/part-b.md`; `model-specs/outputs.yml` (S_low, S_central, S_high)

## Goal
The named schedules (S_low, S_central, S_high) are found by a feasibility map. Run 4 shows 0 of 3 points meeting their targets against 2 of 5 under fixed gains (run 3): consumption tax reached 0.149 of a 0.250 target at median_mid; income tax on gains 0.069 of 0.075. The guru's earlier note: the map is built on fixed gains in both settings, so with market paths the schedules no longer reach their stated targets. Decide what the schedules mean when risk is on.

## Design
Question for the author, with the guru's read: **(1)** keep the schedules chosen on fixed gains and report "target not met" with the shortfalls under risk (what run 4 shows; the schedule is a design intent, the market-path run measures how well it holds); **(2)** choose the schedules on market paths at the median path, so the named schedule is the one that reaches its target in the typical market path (the headline then compares like with like, but the schedule is a different design from the fixed-gains one); **(3)** choose on a stated quantile (for example the schedule that reaches its target in 75% of market paths), tying the schedule to a risk appetite. The guru leans to (1) for now (nothing is lost, run 4 already reports the shortfall), and (3) as a later design brief after 239c and 238c show where the boundary is.

## Touches
Nothing until the author decides; then `model/model_v3/runner/` and a rerun.

## Acceptance criteria
- The author's choice recorded in `project/decisions.md`; if (2) or (3), a code brief is written from it.

## Checks to run
None.

## Out of scope
Any code until decided.

## Open questions
None (decided by default, 2026-12-02: option 1; see below).

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** author
<!-- progress:end -->


## Decision (default, 2026-12-02)
The author had too little context to choose and asked for defaults. **Default: option 1.** Keep the named schedules chosen on fixed gains and report "target not met" with the shortfall under market paths (what run 4 does). Reasons: nothing is lost (the shortfall is in the file), the schedule stays a design intent that other results are compared to, and the choice between (2) and (3) is better made after 238c (commitment brake) and 239c (boundary at 1,000 paths) show how the political-failure boundary moves with the schedule. Revisit then; a code brief only follows if the author picks (2) or (3).
