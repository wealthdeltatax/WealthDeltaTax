# 540: Apply the speedups

- **Status:** ready; agent 4 (author, 2026-12-28); S1 code and proof driver on `code/540-speedups`; the proof runs now, ahead of 508c's rerun
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-28
- **Depends on:** 537c (PR 348)
- **Read:** `project/progress/537c.md` (on `code/537-walk-cost`); its two entries in `project/brief-suggestions.md`; `.github/workflows/study-reusable.yml`; `results/508c-new-design/run.py` (on `code/508-new-design`, read only)

## Goal
The next full study costs a fraction of 508c's runner time, with the same numbers.

## Design
1. **Prove 537c widely.** Before and after, byte for byte, at 1,000 paths: the end-point arm, a heavy-loss scenario with many refunds, and the one-lever cells that change what is held (`route_d_timing annual`, refunds today, cap `received`, units off). One scenario is not a proof.
2. **Fix the batched walk.** Under `refund_cap_shares lower` it drops the share updates, so runs of up to 150 paths give other numbers. Add a batched-equals-unbatched test. A published figure that this moves is named.
3. **Memory.** A new-arm cell peaks at 10.7 GB, so a runner holds one worker. Find what holds it and get two workers on a runner, results unchanged.
4. **Sizing.** From measured seconds and memory, say the jobs, cells per job and timeouts a full rerun needs, and what that costs in runner-hours and clock time. Put it where the next study driver will be copied from.

## Touches
`model/model_v3/`, `tests/model/model_v3/`, `results/540c-speedups/`, `project/github/study-caller.yml.template` (point 4 only), a workflow named `540c-*`, `project/progress/540c.md`.

## Stages and session budget
- S1: points 1 and 2, on `code/537-walk-cost`. Push.
- S2: points 3 and 4. Pull request.

## Acceptance criteria
Identical outputs for every cell listed, apart from any point 2 corrects, shown separately. Peak memory and seconds before and after.

## Checks to run
`standard-checks` and `timing-check`.

## Out of scope
508c's branch and runs; coarse-to-fine (538c); the council target (539c). (2026-12-28: the pull request merges as soon as the proof passes; 508c's rerun waits for it.)

## Open questions
None.
