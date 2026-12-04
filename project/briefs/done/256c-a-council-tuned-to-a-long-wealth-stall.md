# 256: A council tuned to a long wealth stall

- **Status:** done; retired 2026-12-04 (PR 46; stall rules S1 to S5 reach 0.00% fund failure at both growths but the 5-year detector fires in ~100% of paths, so completion is 2 to 4 times slower; S3 partial)
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 255c (retired; `results/council-corrected/`, `results/headline-corrected/`), 253c (rules G1 to G5), 254c (the corrected reinvestment)
- **Read:** `results/council-corrected/report.md` and its driver; `results/council-two/report.md`; `project/inbox/from-openai/OA-20261203-01-two-reinvestment-headlines-and-proactive-council.md` on the `inbox/openai` branch; the author's design decision (decisions.md 2026-12-03): a long stall is designed for as a graceful slowdown, not required to meet 75%

## Goal
255c: the pace governor G1 beats the passive case in 18 of 18 pairs (3.7 to 11.4 points) but, in a 20-year zero-growth stall (A1), holds the 75% line only at the slow pace (1.1% growth, x 2), and fund failure is not zero (0.2 to 1.3%). G2 (slope) and G3 (target and pause level) did no better than passive. The author's hypothesis is that a proactive council can keep WDT sustainable; 255c tested only rules that react to the fund. Test councils that react to the cause, a stall in wealth growth, and to the slope of receipts, with the aim: fund failure at zero and clean pauses in every stall scenario, and as little lost replacement as possible.

## Design
Reuse the 255c wrapper and drivers (corrected s of 68.64% for 1.1% and 98.17% for 2.1%, net financial and pension reading), household arm, `median_mid`, the 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118, 200 paths first, then 1,000 paths for P0, G1 and the best new rule at the three x nearest each boundary (x of 3, 4, 5 at 1.1%; 4, 5, 6 at 2.1%). New rules, each acting only on information up to the year (no look-ahead beyond the trailing window):
- **S1 stall detector:** growth of payer wealth over GDP, trailing 5 years, below 0.5% a year holds all new steps and raises the target n by one year of D; resumes after growth is back above 1% for 3 years. Alone and with G1.
- **S2 receipts slope:** hold new steps while net M1 (receipts less D) falls for 3 years running and L over L* is under 1.5; resume when it has risen for 2 years. Alone and with G1.
- **S3 reserve first:** during a detected stall, pay refunds and running costs from L only, freeze phase two (m to 0) and stop new cuts; releases in the order phase two last.
- **S4 combined:** G1 plus S1 plus S3.
- **S5 smoothed pace:** the planned step is x times a factor that halves for each year of the stall signal and doubles back (never above x), a continuous form of S1.
Scenarios: none, A1 (zero growth years 30 to 49), A2 (30% valuation fall, year 40), plus **A3** (growth 0.5% a year from year 20 to year 59, a 40-year slow stall) and **A4** (two 20% valuation falls, years 30 and 60). For every case report fund failure (must be reported to two decimals; the target is zero), pauses (orderly count), reversals, delivered replacement (phi6 at years 30, 50, 100 and years to complete the six), P14a to P14d, L over L* at its lowest point and recovery, success against 75%, and the share of paths in a stall where the rule never resumes. Say for each case whether the aim is met, what it costs in delayed replacement, and what a stall detector gets wrong (false alarms in the none scenario: share of paths where the detector fires with no stall).
The cap of mu stays 1.111; no rate-cut rule (249c, 253c found they lower the boundary), except as a documented comparison if cheap.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow to print the artifact in a log), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green. Nothing under `model/` changes unless the brief says so.

## Touches
`results/council-stall/` (driver, tables, report, csv) and its workflows under `.github/workflows/` (outside the usual Touches, approved as for 249c). Nothing under `model/`.

## Acceptance criteria
- Five new rules (alone or combined as listed) at both growths, four adverse scenarios, 200 paths, then 1,000 paths for the best.
- Fund failure, pauses, reversals, delivered replacement and false-alarm share beside every success figure.
- A plain statement: does any rule bring fund failure to zero in A1 to A4, at what delay, and what remains unshown.
- With the council neutral each rule equals the passive base (0 differences), as in 253c.

## Out of scope
Reversing replaced taxes; a model of the council's own calibration; a recommended pace; the register.

## Report back
Change report as in `AGENTS.md`, with the Actions run ids.

## Progress

- **Done:** driver `results/council-stall/stall.py` (imports the 253c hook and the 254c wrapper; rules S1 detector with n raised to 4, S2 receipts slope, S3 reserve first on the S1 detector with phase two frozen five years after the stall clears, S4 = G1 + S1 + S3, S5 smoothed pace; S1 and S2 also with G1; scenarios none, A1 to A4; s fixed at the 255c values 68.64% and 98.17%), `tables.py`, workflow `.github/workflows/council-stall.yml`. Neutral check (each rule set never to bind against P0, both growths, x 5): 0 differences in all ten. Smoke runs at 20 paths only (driver debugging; no suite run).
- **Runs, started, not read:** council-stall study (run id in the final message of the session, on the branch push).
- **Decisions and deviations to state in the report:** (1) the detector reads payer wealth over GDP (237c's R) and receipts for rows up to the year, taken from the household run that the hook is built from (frame lookup in `Stall.__init__`; no model change). (2) The 5-year growth uses three-year means at both ends (smoothing); a smoke run showed the plain trailing-5-year growth has a p10 of -1.5 to -5% a year, so the 0.5% threshold fires on market noise in every path at least once; an added 10-year variant (S1L, S1LG1) is run beside it. (3) S3's 'refunds and running costs from L only' needs a change to the waterfall's draw order (`model/`), so it is NOT implemented; S3 is the stop of new cuts plus the phase-two freeze. (4) Calibration not repeated (255c's s). (5) The 'best new rule' for stage 2 is chosen by the driver: fewest fund failures summed over A1 to A4 at the x nearest each boundary, ties by success.
- **Next (restarted agent, when green):** add `council-stall-read.yml` modelled on `council-corrected-read.yml` with the run id (push-triggered), read `tables.md`, `table_all.csv`, `results.json`, then write `results/council-stall/report.md` (all rules at both growths; fund failure to two decimals; pauses; reversals; delivered replacement; false alarms; never-resume share; does any rule bring fund failure to zero in A1 to A4, at what delay; what remains unshown), the change report, and open or update the PR.
- **State:** run read, report written; PR 46 NEEDS THE AUTHOR (S3 partial; deviations below)

## Implementation notes

Results: `results/council-stall/report.md`.

- Fund failure 0.00% in all five scenarios (none, A1 to A4) at both growths for S4 at 1,000 paths (30 of 30 cells) and under about 0.5% for S1, S1G1, S3, S5, S1L, S1LG1 at 200 paths; P0 has 0.1 to 3.2% and G1 0.0 to 2.0% in the adverse scenarios; S2 changes nothing.
- Cost: time to complete the six taxes is about 2 to 4 times passive (1.1%, x 3: 34 passive, 75 under S4; 2.1%, x 5: 20 and 42), phi6 at year 30 0.23 and 0.51 against 0.74 and 1.00. Success near 100% is the absence of missed commitments, not delivered replacement.
- The 5-year detector fires in about every path in the none scenario (false alarms about 100%); S4's detector is still on in year 100 in 37 to 50% of paths.

```
Change report
- Task: 256c, a council tuned to a long wealth stall
- Files changed: results/council-stall/ (stall.py driver, tables.py, report.md, table_all.csv, boundary.csv, tables.md); .github/workflows/council-stall.yml and council-stall-read.yml; this brief
- What is different now: rules S1 to S5 (and S1L, S1LG1) tested against passive and G1 at both corrected growths in none and A1 to A4; report and tables in results/council-stall/
- New or changed interfaces: none (study and read workflows only)
- Acceptance criteria: five new rules at both growths, four adverse scenarios, 200 paths, 1,000 paths for the best (S4): met, with S3 partial (below). Fund failure, pauses, reversals, delivered replacement and false-alarm share beside every success figure: met (table_all.csv). Plain statement on fund failure at zero, the delay and what is unshown: met. Neutral rules equal passive: met, 0 differences in ten checks.
- Deviations from the brief: (1) S3's "refunds and running costs from L only" not built (needs the waterfall's draw order, model/); S3 is the stop of new cuts plus a phase-two freeze. (2) S1's 5-year growth uses three-year means at the ends; a 10-year variant (S1L, S1LG1) added. (3) The 1,000-path x at 1.1% are 2, 3, 4 (nearest the passive boundary 3.17), not 3, 4, 5. (4) Only S4 at 1,000 paths. (5) Hook reads payer wealth and receipts from the household run by a frame lookup in stall.py (no model change).
- Risks / follow-ups: detector false alarms about 100% make S1-family rules run slow in nearly every path; a detector that tells noise from stall is the open design question. One seed. PR 34 (247c) and PR 40 (254c) still await the author.
- Instruction friction: none logged. Read workflows still must be push-triggered with a hardcoded run id (dispatch cannot run before a workflow is on main).
- Verification: check_agent_docs.py and build_lane_plan.py --check exit 0; no test run locally except 20-path driver debugging runs. Study run 47327672594 (read through 47332482575); standard-checks 47327688122 green on the first push, the second (47332495242) not waited for. Report figures checked against table_all.csv. Nothing under model/ changed.
- Overview sections likely needing an update: the council results (253c, 255c) and the OA-20261203-01 status
- Commit / branch: see PR 46, brief/256-council-tuned-to-stall
```
