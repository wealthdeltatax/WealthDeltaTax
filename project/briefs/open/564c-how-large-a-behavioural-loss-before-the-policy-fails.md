# 564: How large a behavioural loss before the policy fails

- **Status:** ready; S1 done (pull request 392); S2 waits for the rating rule and 539c's run
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2027-01-01
- **Depends on:** 496c, 560c
- **Read:** `results/496c-behaviour/report.md` and its driver; `results/475c-behaviour-design/design.md`; `results/560c-baseline/`

## Goal
496c swept behavioural responses and none broke the policy, so it does not say how much loss the policy can take. Find that point on the model of 560c.

## Decisions (author, 1 January)
The policy fails at a point if more than 5% of paths are short by over 0.5% of GDP, or more than 10% of paths have not retired all nine taxes by year 300.

## Design
- 560c's recommended policy on its two central cases, and the low-return and 1929 scenarios 496c used; 3 seeds of 1,000 paths. State first where the control already stands against both thresholds (496c's low-return case had 4% unfinished).
- Push each loss upward until a threshold is crossed or the loss is total, one at a time: base lost from launch; base lost growing with the rate; migration of the top band. Then the two largest together.
- 496c's loss arms cut receipts only and left households' wealth as if they had paid in full. Make a lost base leave households' wealth, the fund and the council consistent, or show what the difference does to the answer.
- Report the crossing size for each, which threshold was crossed, and the year. A size not reached is said so. No claim that any size is likely.

## Touches
`results/564c-breaking-point/`, a workflow named `564c-*`; `model/model_v3/` only for the household-side loss, behind a lever off by default.

## Stages and session budget
- S1: design and cost, driver, hand case for the household side, push.
- S2: runs, jobs of about an hour or less, at most 19 at once.
- S3: report in plain words.

## Acceptance criteria
With no loss, byte for byte 560c's cells. Each line of loss has a crossing size or "not reached" with the largest size run.

## Checks to run
Model tests for any lever; `standard-checks` on the pull request.

## Out of scope
Estimating which loss is realistic; changing rules or defaults.

## Open questions
None.

## Added (guru, 2027-01-02)
- 560c is merged and its recommendation holds under area, end-point and peak. The rating rule is ruled after 565c: S1 builds the driver for all three and stops; S2 runs the ruled rule.
- S2's runs come after 565c's and 539c's (large runs one at a time).

## Added (guru, 2027-01-02): S1 read; the two questions answered (read this last)
- **The two largest:** the two lines that cross a threshold with the least base actually lost (`taxed_base_pct_gdp_*`), since ladder sizes of different lines are not comparable. If fewer than two cross, fill with the line that moves the nearer threshold most. Run them together at a quarter, half and three quarters of each crossing size, as proposed.
- **Launch as departures:** build it, as an extra arm beside the launch line: a share of holders gone at launch, out of households, units and council alike. The existing line shrinks each holder, which also lowers their rate, so it is not comparable with the other losses.
- The provenance rows outside `Touches` are accepted. Add the lever to `model-specs/lever-register.md` and `effects.md`.
- After these, open the pull request for S1 and stop. S2's order is unchanged.
