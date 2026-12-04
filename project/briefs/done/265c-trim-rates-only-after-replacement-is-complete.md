# 265: A council that trims rates only once replacement is complete (the author's hypothesis, tested in the right order)

- **Status:** done; retired 2026-12-04 (PR 50; hypothesis not shown: L stays above 10 times target after year 80; late stall worse)
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 249c and 253c (the rate rules that failed), 255c
- **Read:** `results/council-rule/report.md` (a stylised rate rule that cuts when L is high lowered the boundary from 2.24 to 1.7 to 1.9 and did not settle L; the cap of mu is 1.111); `results/council-corrected/report.md`

## Hypothesis
The author expects L to grow without limit once replacement stops being added, and the council to cut the rate slowly until L stabilises. 249c cut rates while replacement was still being added, which lowers the receipts the later steps need, so it did not test this. Test it in the right order: no rate cuts until the planned replacement is complete or paused; then trim.

## Design
Corrected inputs (255c, net financial and pension, 1.1% and 2.1%), household arm, the 217c schedule, 200 paths, x within the boundary (x of 2, 3 at 1.1%; 3, 4, 5 at 2.1%) so replacement completes in most paths. Rules: **T1** after phi6 reaches 1 and L over L* exceeds 3, the rate multiplier falls by a fixed share a year (2% and 5%) down to a floor of 0.25 and returns up to the cap 1.111 if L over L* falls below 1.5; **T2** the same but the multiplier is set to hold L over L* in a band of 1.5 to 3; **T3** T1 with the cut applied only to the top of the schedule (tau_m), the base rate unchanged. Against P0 and G1. Measure: does L stabilise (the band of L over L* by decade), the time until it does, the multiplier path (the rate the council ends at, as a multiple of today's, and as a mean wealth-tax equivalent and income-tax equivalent), how often it runs dry afterwards (the share of paths with L at zero after year 60), unmet commitments, fund failure, and what the cuts cost in refunds or the fund's capacity to meet a later stall (A1 and A2 applied after year 60). Headline summaries are reported as **p10, median, mean and p90** over paths (the author, 2026-12-04), with the share of paths where a measure is never reached beside them.
**Falsify:** if L still grows without bound with the rule on (the median L over L* after year 80 above 10 at any x in range), or if the rule's cuts make a later stall fail where the passive base survives it, say so. State the equilibrium rate the council reaches, with p10 and p90, so the author's hypothesis can be read as a number.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/rate-trim/` (driver, report, csv, workflows). Nothing under `model/`.

## Acceptance criteria
- Three rules and two bases at both growths, each with the L band, the final rate multiple and the stall robustness.
- A plain verdict on "L grows and the council trims until it stabilises": the equilibrium reached, how long it takes, and whether it is stable under a late stall.
- Rule neutral equals the passive base (0 differences).

## Out of scope
Pace rules (263c, 256c); phase two (260c); the register.

## Report back
Change report as in `AGENTS.md`, with the Actions run ids.

## Progress

- **Done:** driver `results/rate-trim/trim.py` (imports the 256c and 253c drivers and the 254c wrapper; the 249c truncated replay gives the multiplier year by year), `tables.py`, workflow `.github/workflows/rate-trim.yml`. Corrected shares of 255c (68.64% and 98.17%), 200 paths, x of 2, 3 at 1.1% and 3, 4, 5 at 2.1%, bases P0 and G1 (and each base with no rule beside it), rules T1 (2% and 5%), T2 (proportional to the distance from the 1.5 to 3 band), T3 (2% and 5%, the cut on the part of the marginal rate above the base rate tau_0), scenarios none, A1L (zero growth years 60 to 79) and A2L (30% fall, year 70). Neutral check (a trim that never moves against the passive base, four cells): 0 differences; fixed point of the replay: 0 cells in the smoke runs. Smoke runs at 20 paths only.
- **Choices to state in the report:** the rule starts when a path's phi6 reaches 1 (complete; 'paused' is not used); T1 also returns up (to the cap 1.111) when L/L* is under 1.5, as the brief says; the wealth-tax equivalent is receipts over payers' wealth (the M2 reading), the income-side figure is receipts over GDP (M1a), because no income-tax equivalent is computed in the run; stabilisation is 10 years in the 1.5 to 3 band.
- **Run:** started on the push of this branch, not read (run id in the final message).
- **Next (restarted agent, when green):** add `rate-trim-read.yml` modelled on `council-stall-read.yml` with the run id, read `tables.md`, `table_all.csv`, `compare.csv`, write `results/rate-trim/report.md` (the plain verdict: the equilibrium multiple with p10, median, mean, p90, the time to it, the stall robustness; the falsifier: median L/L* after year 80 above 10), the change report, update the PR.
- **State:** run read, report written; PR 50 NEEDS THE AUTHOR (falsifier met)

## Implementation notes

Results: `results/rate-trim/report.md`.

- **Verdict:** the hypothesis is not shown. Without a trim the median L/L* after year 80 is 20 to 41; with any rule on it is 10.9 to 46.1 in all 50 cells (the falsifier, above 10, is met). The multiplier reaches the floor 0.25 in most paths (5% rules, T2) and is still falling in the rest (2% rules); no equilibrium rate within 100 years; if there is one it is below a quarter of today's schedule. Only 3.5 to 21% of paths spend 10 years in the 1.5 to 3 band.
- **Late stall:** the trims leave L lower when it comes, so more paths run dry (cells with more L-at-zero after year 60: nearly all) and at 2.1% fund failure rises (A2L 3.0 to 4.2% against 1.75% with no trim). The 2% rules and T3 hurt least.

```
Change report
- Task: 265c, a council that trims rates only once replacement is complete
- Files changed: results/rate-trim/ (trim.py driver, tables.py, report.md, table_all.csv, compare.csv, tables.md); .github/workflows/rate-trim.yml and rate-trim-read.yml; this brief
- What is different now: the author's hypothesis tested in the right order (no trim until phi6 = 1); report and tables in results/rate-trim/
- New or changed interfaces: none (study and read workflows only)
- Acceptance criteria: three rules (T1 and T3 at 2% and 5%, T2) and two bases at both growths, each with the L band (years 91 to 100 and after year 80), the final rate multiple (p10, median, mean, p90) and the stall robustness: met, except that L/L* by decade is in the artifact's results.json (not read) and is not in the report tables. Plain verdict (equilibrium, time, late stall): met. Neutral rule equals passive: met, 0 differences in four checks.
- Deviations from the brief: (1) no income-tax equivalent is computed in the run: receipts over GDP stands in. (2) T2's form (proportional to the distance from the band) is my choice. (3) 'Paused' is not a start condition; the rule starts at phi6 = 1. (4) The late stalls are A1L (years 60 to 79) and A2L (year 70). (5) The 1,000-path stage was not asked for.
- Risks / follow-ups: 200 paths, one seed. The floor 0.25 binds in most paths: a lower floor or a faster cut is the obvious next test (not in this brief's design). The read workflow had to be fixed once (it printed boundary.csv, which this study does not write). PR 34, 40, 46 still await the author.
- Instruction friction: none logged.
- Verification: check_agent_docs.py and build_lane_plan.py --check exit 0; no test run locally except 20-path driver debugging runs. Study run 47340781847 (read through 47404372239); standard-checks 47340787934 green on the first push. Report figures computed from table_all.csv and compare.csv by script. Nothing under model/ changed.
- Overview sections likely needing an update: the council results (249c, 253c, 255c, 256c) and the OA-20261203-01 status
- Commit / branch: see PR 50, brief/265-trim-rates-after-replacement
```
