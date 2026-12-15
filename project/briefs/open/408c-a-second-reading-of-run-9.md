# 408: A second reading of run 9: what the data already says

- **Status:** ready; assigned to agent 2 (author, 2026-12-14), Automated mode; waits only on its Needs line
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** 392c; 399c; 400c; 406w
- **Read:** `results/headline/run9-report.md`, `run9-predictions.md`, the run 9 cell outputs under `results/headline/`; `results/findings-digest.md`; the 399c and 400c reports once merged

## Goal
The author thinks run 9 is not fully explored. Read the data already on disk with no new run: find what the report did not look at, so run 10 is designed from what is known.

## Design
No model run; analysis scripts over the stored run 9 cell outputs, plus the 399c and 400c results. Answer, each as a short table or figure with the numbers:
1. Cell by cell, which of the 14 cells and which paths drive the council's remaining slowness (nine, six), and in which decade the failures start.
2. Why the schedule curve and `k_ln` moved the breach far more than predicted (flat 0.1 b x20 +28 points; `k_4` a x20 −35): the mechanism, with the paths where it acts.
3. Where the fund return exceeds the take in a at every x years 21 to 300: what share of the fund's growth is return on the fund itself, by decade (the identity L/GDP ≈ (D − take)/(r − g)).
4. The six flattening near 22 to 25 years: the floor 6×ceil(100/x) against the observed times, cell by cell, and what a pace above x 70 would add.
5. Any pattern in the 14 predictions that missed.
Report what is surprising and what it implies for run 10's axes. No new levers.

## Touches
`results/headline-second-reading/` (new): scripts, `report.md`. No model code.

## Stages and session budget
- S1: the five questions. Checkpoint: report pushed; check: every number traces to a stored run 9 file.

## Acceptance criteria
Each of the five questions has an answer or a stated reason it cannot be answered from the stored outputs.

## Checks to run
`standard-checks` on the PR.

## Out of scope
New model runs; changes to the failure definitions; the papers.

## Open questions
none

## Guru ruling (2026-12-14): build the complete run 9 table first
The canonical run 9 `arms.csv` (`results/288c-49184342133-chunk-1000`, `results-out/headline-results-1000/arms.csv`) has 450 data rows; the six rows of the two rerun cells (`schedule_397:b:x10` and `x20`, `flat_0.1_end_300k`, three seeds each) are in `results/288c-49251464422-chunk-1000`, `arm_rows.json` (OpenAI note OA-20261214-12, checked by the guru). Before question 1, join them on the full key (arm, situation, x, levy, seed, shape), assert 456 rows and 456 unique keys, and write the joined file under `results/headline-second-reading/` with its source commits named. Do not change the run artifact. Read the report's own statement that 456 of 456 holds across the two files.

## Implementation notes
Progress and change reports: `project/progress/408c.md` (the agent's file, 407c).
