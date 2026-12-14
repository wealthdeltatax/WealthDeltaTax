# 399: The multi-instrument proactive council: pace, threshold and a rate multiplier managed together

- **Status:** review; S3 study (PR 210) and the ruled follow-up (branch `code/399-ruled`, PR opens after 210 merges) done
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 364c (done: the pace control); 386c; 397c; 259c (`lam`); 382c (the failure axes)
- **Read:** `results/proactive-council/design.md` and `report.md`; the 386c design; the 397c report; `model/model_v3/core/council.py`; `model-specs/lever-register.md` (council control)

## Goal
The author's view: the WDT only works with a proactive council that monitors conditions and guides it through unpredictable, unforecastable times; a balancing game. This brief builds the council that manages several instruments at once, and reads how much each is used and whether together they beat the pace-only and threshold-only councils.

## Design
The council reads cash, L and its own D only (never the situation, growth or the path ahead), exactly as 364c. Instruments, each with a signed level menu (symmetric, 5 levels default; 3, 5, 9 swept), lag 0, 1 or 3, and the same four anti-oscillation parts (dead band, smoothed runway, step limit, minimum dwell): (1) the pace f x (364c); (2) the threshold, reversible (386c); (3) a rate multiplier on the whole schedule (`lam`), bounded by what 397c shows is buildable and by the 100% cap; no step curves. Coordination: which instrument moves first when the runway shortens or lengthens is a swept ordering (rate first, threshold first, pace first, all three together), because the order is a policy choice, not a fact. Read, against the unreactive baseline, the pace-only council (364c) and the threshold council (386c): the three failure axes, the retired share at years 100, 200, 300, the time to replace the six and the nine, and the use of each instrument (years at each end of its range, number of changes, the take's path as M2). Shocks: the 288c situations, the stall shocks and the 342c effects bracket as a labelled sensitivity. No setting is chosen.

## Touches
`model/model_v3/core/council.py` and the instrument hooks, `levers.json`, `lever-register.md`, `runner.py`, `conftest.py`, `architecture.md`, the tripwire, a study driver and caller workflow, tests.

## Stages
- S1: the design note (instruments, ordering, interaction, how a rate move prices the cuts and the take), accepted by the author. Checkpoint: pushed
- S2: the control, tests, the identity (all instruments off equals 364c's cells), the tripwire re-pin
- S3: the study on Actions (one part first), the report

## Acceptance criteria
With every instrument but the pace off the cells equal 364c's; with the rate multiplier fixed at 1 they equal 386c's; the report reads every cell against the baselines.

## Checks to run
The control tests, the identities, the tripwire, the Actions run.

## Out of scope
Choosing a setting; stepped curves; search over rule parameters (400c); behavioural responses.

## Open questions
S1 stops for the author's reading before S2.

## Next in this agent's plan (guru, 2026-12-13 afternoon)
When this brief is at the point where you are waiting for a run, for the author or for the guru, do the next item at once; do not wait idle. Your list from here:
1. 399c S2 now (see the Guru update below), stacked on main
2. 405c the exact cell map of the Round 8 workbook (`project/briefs/open/405c*`), a self-contained job that needs no run
Rules: stop at any stage that stops for the author or the guru (push it, say what waits); stack on your own open PR's branch if a Need is unmerged; update every progress block as you go; mode is the author's (`AGENTS.md`, Modes), Manual unless named.

## Guru update 2026-12-13 (afternoon): start S2 now
386c is merged and 397c S1 (the knot curve form) is on main, so S2 need not wait for the 397c report. Build the instruments now: the pace and threshold hooks, the rate multiplier with its range as a parameter (default the 249c cap, 1.0 on the top rate, read from `levers.json`; the 397c report fixes the buildable range later and the default then moves in a small follow-up), the ordering sweep, the identities (all instruments off equals 364c's cells; the multiplier fixed at 1 equals 386c's). Stack on main. The S3 study waits for the 397c report so the multiplier's range is evidence. After S2, take 405c.

## Guru ruling on the rate default (2026-12-14)
**Option 2: the rate only rises.** The default range becomes **1.0 to the 249c cap** (no lowering side; six steps, launching at exactly 1). The evidence (report, findings 2 and 3): the lowering side gives revenue away, costs retirement and buys no failure protection; the rate adds nothing measurable on top of the pace; a rate that only rises is the least bad of the variants. The rate stays in the council as an available instrument (it is the author's lever) but is off in any default scenario, and no study claims it helps. The change is the one-line default and the labelled flag; the old 0.75 to cap range stays reachable as a lever setting. Run 9's `rate_control` arm used the old default (0.75 to the cap): label it so in the run 9 report; do not rerun it. Then: run the two sensitivities the S1 answers asked for (the stall shocks and the 342c bracket) on the chosen setting, one seed, a small run; update `report.md` with a short "ruled" section; finish. Mode: Manual.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 note; S2 merged (PR 194); S3 study (PR 210, core 72 + variants 40 cells, not touched by this follow-up). Follow-up on branch `code/399-ruled` (stacked on PR 210's branch, pushed, no PR yet): the ruled default (`RATE` m_lo 1.0, `m_hi` the cap, only rises; `{"m_lo": 0.75}` reaches the old range; `levers.json` rate_control still off; note, register row, `pace.md`, design.md, tripwire re-pin, a smoke entry for the old range); the study driver's `ruled` stage (42 cells, run 49251818324 green) and the "Ruled" section of `report.md`. timing-check (49251822890) green. Local: 48 model tests pass, check_agent_docs pass.
- **Next:** the guru merges PR 210; then open the follow-up PR from `code/399-ruled` (rebase on main if the merge makes it needed), read its standard-checks. The 392c run 9 report must label its `rate_control` arm as the old default 0.75 to the cap (the guru's ruling; not mine to edit).
- **Decisions:** ruled stage cells = unreactive, pace, all three together with the ruled rate (no stagger), reference x 10, 500 paths, scenarios none, A1 to A4, 342c up and adverse. The stall scenarios are the `adv` cell field; the bracket is `results/headline/selected_up.json` and `selected_adverse.json`.
- **Gotchas:** main's headline `run_cell` (392c) sets `ctx.rate` from the cell, so PR 210's driver as merged no longer switches the rate on (its results were produced before); the follow-up passes `rate=` in the cell. Artifact download is blocked: results come from `decode_read.py` on the run log.
- **Resume:** open the PR after 210 merges.
- **Not run:** a second seed; the standard-checks on the follow-up branch (no PR yet); the rate alone at the ruled range as its own cell.
- **State:** review
<!-- progress:end -->
