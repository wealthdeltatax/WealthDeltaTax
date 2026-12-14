# 413: The fund return and the asset base

- **Status:** ready; assigned to agent 6 (author, 2026-12-14), Automated mode; waits only on its Needs line
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** 401c; 392c; 408c
- **Read:** `results/` for 401c (the size-dependent return); `model-specs/returns-method.md`, `model-specs/returns-gap.md`; the 408c report; research notes on returns in `project/inbox/from-openai/`; OA-20261214-11 (actuarial sizing), OA-20261214-13 (sovereign balance sheet) in `project/inbox/from-openai/`

## Goal
The fixed 4.74% real return on a fund of about 18 times GDP (a) or 31 times (b) by year 100 is the model's weakest assumption (401c: breaches of 0.8 to 17% at the 1.46% floor). Replace the fixed return with a model of the asset base the fund holds, so the return falls with size for stated reasons, not by a stress.

## Design
Write first: how large a fund is against the investable asset base (listed, private, housing, global), what share it must own at 18 and 31 times GDP, and the return that implies by holding and by the price effect of its own size. Then a lever on top of 401c: asset base growth and the fund's share, with the return derived. Off by default. Sweep the continuous fund-return axis (2.5 to 5.5%) as run 10 needs, and the wealth-growth axis (0.5 to 3%).
Report where the answer changes (the breach, six and nine) against the return, and the fund size at which the model's conclusions fail.

## Touches
`model-specs/returns-method.md`; `model/model_v3` returns lever (the 407c Touches checklist); `results/fund-return-asset-base/` (new); a workflow caller.

## Stages and session budget
- S1: the written asset-base argument, no code. Checkpoint: pushed; the guru reads it.
- S2: the lever and its neutral test.
- S3: the sweep and report.

## Acceptance criteria
A map of the conclusions' break points against the return and the asset base, with the fund-to-asset-base share at each.

## Checks to run
`standard-checks`; the neutral test; the run on Actions.

## Out of scope
Forecasting returns.

## Open questions
Whether the research lane (OpenAI) should source asset-base sizes first; the guru will ask the author at S1.

## Implementation notes
Progress and change reports: `project/progress/413c.md` (the agent's file, 407c).
