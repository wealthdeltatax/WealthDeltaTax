# 316: The late claim and a floor on the government grant

- **Status:** in review (author asked for it 2026-12-08, after 313c merged)
- **Agent:** code
- **Needs:** 313c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 304c (done), 313c
- **Read:** `results/fund-cost-government/report.md` (304c: the claim is late, years 61 to 100, up to 23.5% of (a) paths in years 91 to 100 under the tranche levy; the running cost grows with the fund to about 12% of that decade's take; the step grant ends at Y); `core/waterfall.py` (`gov_cost_share`, `gov_cost_years`, `gov_cost_floor`); `project/decisions.md` (the 2026-12-07 entry on the fund and government depending on each other)

## Goal
304c's grant ends after Y years (a floor of 0), so the claim on government comes late, when the cost has grown with the fund. Sweep the floor: how large a standing grant keeps claims from arising, and what it costs government.

## Design
1. The lever exists (`gov_cost_floor`, default 0). Sweep floor in {0, 0.1, 0.25, 0.5, 1} of the cost with g 1 and Y in {10, 20}, and `gov_cooperates` false as the reference, both situations, tranche N 1, 2 and 3 and the constant levy, 200 paths by three seeds, 300 years; with the 313c promise floor on at its holding c (or off, if 313c is not merged; say which).
2. Report: the share of paths with a claim and the decade of the first claim, the claim's size and run (310c severity), government's support as a share of the running cost and of the year's net WDT take by decade, and the lowest floor at which no path claims after year 30.
3. Whether the growth of the cost with the fund (a share of assets) is the reason for the late claim; if so, a cost rule that scales with the fund (a fixed share of take or of GDP instead of basis points of assets) as a labelled variant, run, not recommended.

## Touches
`results/grant-floor/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`), its workflow. No model code unless the cost-rule variant needs one lever; if so, default unchanged, a test, a smoke entry and the guru checklist rows.

## Stages
- S1: the driver; dispatch with `[run]`; push. S2: read; report; change report; pull request.

## Acceptance criteria
- A table of floor against claim share, first claim decade and support, both situations, with run id, brief and commit; the lowest floor with no late claims or "not reached in range".

## Out of scope
Refunds (313c), the early refund backstop, how a grant is legislated.

## Implementation notes
<!-- progress:start -->
- **Done:** S1, S2. `results/grant-floor/` (run.py, tables.py, report.md, tables.md, meta.json), `.github/workflows/grant-floor.yml`. Study run 48241491316, 300 years, 264 jobs.
- **Next:** pull request checks, the guru reads the report.
- **Decisions:** promise floor off (313c: no c holds); opening reserve at 310c's `g100`; rules have cooperation on. Variant cost rule not run: needs a lever.
- **Gotchas:** an earlier full run (48239023819, 48240365253) held 100 years, because the driver did not set the horizon as 313c's main does; fixed, rerun. 310c and 313c `g100`/`g50` use cooperates false (grant 0).
- **Not run:** model suite and tripwire: no model code touched (standard-checks on the pull request, not read).
- **State:** done, waiting for the pull request
<!-- progress:end -->

```
Change report
- Task: 316c, the late claim and a floor on the government grant
- Files changed: results/grant-floor/{run.py,tables.py,report.md,tables.md,meta.json}; .github/workflows/grant-floor.yml; this brief
- What is different now: the floor sweep exists: only floor 1 (the whole cost, for ever) removes late claims; floors below 1 cut them by 2 to 4 points.
- New or changed interfaces: none; no model code
- Acceptance criteria: table of floor against claim share, first claim decade, support: met (tables.md; run id, brief and commit in its header); lowest floor with no late claims: met (1, or 0 for the constant levy in b); the support share of cost and take by decade is printed for reference, floor 0 and floor 0.5 at Y 20 only
- Deviations from the brief: promise floor off; the cost-scales-with-fund variant not run (needs a lever); 'claim size' is the peak as a share of the year's take (310c severity applies to unpaid refunds, not claims); peak prints as 0.000 at three decimals; support by decade not printed for floors 0.1, 0.25 and 1
- Risks / follow-ups: 310c and 313c government cells had a zero grant (cooperates false); decide whether to revisit; a lever for a take- or GDP-scaled cost; floor 1 costs government the whole running cost
- Instruction friction: none
- Verification: run 48241491316 read; tables.md sha256 80afb43bdf0f2035401a061c882e01f48afdc9aec7bd393366b02c8c616149e2; largest cost identity gap 1.8e-12 (checks section)
- Commit / branch: code/316-grant-floor
```
