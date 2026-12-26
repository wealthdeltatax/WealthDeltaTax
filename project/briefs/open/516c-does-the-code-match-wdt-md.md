# 516: Does the code match WDT.md

- **Status:** ready; agent 2 (author, 2026-12-26); before 508c's runs
- **Agent:** 2
- **Needs:** 511c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** 511c (PR 335)
- **Read:** `project/WDT.md`; `results/508c-new-design/` if pushed; 508c's brief; `model/model_v3/` and `levers.json` as each point needs

## Goal
The author takes `project/WDT.md` as the baseline. Find where the code 508c will run differs from it, before the runs.

## Design
Theory and reading; hand cases and tests are allowed, no study runs.
1. Take `WDT.md` point by point (sections 2 to 9). For each, with 508c's new-design arm switched on: **matches**, **differs**, **not built** or **not modelled**, with the file and line or a hand case as evidence.
2. For each difference say which it is: modelling practicality, a better solution since found, the author changed their mind, or a fault.
3. Put first the faults and differences that would change 508c's figures. State what 508c should set or wait for.
4. Say where section 12 of `WDT.md` is wrong or incomplete (the guru edits it).

## Touches
`results/516c-code-against-design/report.md`; `project/brief-suggestions.md`. No model change.

## Stages and session budget
One stage.

## Acceptance criteria
- Every point of sections 2 to 9 has a verdict and evidence, or says why it cannot be checked.
- A short first list: what matters for 508c.

## Checks to run
None beyond `standard-checks` on the pull request.

## Out of scope
Fixing the code; new rules; defaults.

## Open questions
None.
