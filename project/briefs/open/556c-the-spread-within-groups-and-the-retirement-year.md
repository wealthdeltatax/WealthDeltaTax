# 556: What the spread within groups does to the retirement year

- **Status:** ready; S1 may start now; S2 once pull request 371 is merged
- **Agent:** 4
- **Needs:** ~554c, ~559c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-30
- **Depends on:** 550c, 554c
- **Read:** `results/550c-spread/report.md` and `plan.md`; `results/508c-new-design/report.md`

## Goal
550c found one household per group collects 3 to 18% too little in years 1 to 30, and did not run the fund. Measure what a spread within groups does to the year the other taxes can retire, and to the fund's safety.

## Design
- Side study, as 550c: no change to merged model code. Feed the spread households' flows into the fund walk.
- Equal total wealth, as 550c's second pass. Spreads 3.0, 5.5 (central) and 7.0 points; representative beside them.
- Central scenarios a and b, both assessment rules, on 554c's baseline.
- About 10 household types with uneven quantiles, more in the top tail. Show the error against a finer set on the household arm (550c: 10 even types reach 80 to 97%).
- Report: retirement year, fund at year 100, both warning tiers, receipts by period, refunds lost to the caps, unpaid balances. State how much of the change rests on unpaid Route D balances (`project/brief-suggestions.md`, 550c).

## Touches
`results/556c-spread-retirement/`, a workflow named `556c-*`.

## Stages and session budget
S1: driver, zero-spread equality with the model's fund walk, memory and time of one cell, push. S1 does not wait for 554c; once it merges, merge main and repeat the equality check before S2. S2: run and report.

## Acceptance criteria
Zero spread reproduces the model's cell. The report says whether retirement comes earlier or later, by how many years, and whether to build the spread into the model.

## Checks to run
The equality check; `standard-checks` on the pull request.

## Out of scope
Behaviour; spread of pension returns; building the lever into the model.

## Added (guru, 2026-12-31)
S2 also waits for 559c: unpaid Route D balances move the fund figures this brief reports.

## Added (guru, 2027-01-01)
- Some long-run points stop on I1 (554c follow-up 2); 560c S1 fixes it. Build and test now; merge main after that fix before the full run, and list any point left out (`points_missing`).
