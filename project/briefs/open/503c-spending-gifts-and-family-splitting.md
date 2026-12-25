# 503: Spending, gifts and family splitting: what revenue is left

- **Status:** ready; agent 6 (author, 2026-12-25); PR 324
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** none
- **Read:** `OA-20261224-04` sections 2.6, 3.2, 3.9, 4.3; `results/496c-behaviour/report.md`; `model/model_v3/core/kernel.py` (`step_death`, `assess`)

## Goal
How much revenue, refunds and fund remain when rich households spend their returns, spend capital, or split wealth among others.

## Decisions (author)
Donor refunds on a real gift are accepted; the recipient is taxed on what is received. Spending that circulates wealth is a success of the design, not a loophole. This brief measures; it proposes no rule.

## Design
1. **S1, read first:** what the model can already represent (consumption, the 496c saving arms, one heir per generation) and what a gift needs. Reproduce the reviewer's two examples (10m to nine heirs; a 1m gift from a 100m holder to someone with 0.3m) and say why they differ. Report before building.
2. **S2:** arms on the recommended policy (two centrals, 3 seeds of 1,000 paths): top holders spend all, or half, of each year's return; spend down capital; give to 1, 3, 9 recipients once or repeatedly, to low and high wealth. Control as 488c.
   Run S2 after 505c's lever is on main, under both rules. S1 does not wait.
3. Read out: receipts, refunds, fund, retirement year, unfinished, concentration of wealth.
4. List, without modelling, where a transfer is not real (kept control, circular gifts, trusts).

## Touches
`results/503c-spending-gifts/`, a workflow named `503c-*`; for any lever `model/`, its tests, a smoke file and `model-specs/` rows.

## Stages and session budget
- S1: read, hand cases, `--plan`. Push. S2: levers, run, report, pull request.

## Acceptance criteria
- Control equals 488c's rows. Levers off byte-identical.
- The two examples reproduced or the difference explained.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
New rules on gifts or spending; the papers.

## Open questions
None.
