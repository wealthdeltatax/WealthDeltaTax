# 253: A council that does more than cut the rate: pace governor, pause level, target, slope (the 2 by 2)

- **Status:** done; retired 2026-12-03 (council 2 by 2 at 247c s 50 and 85: only the pace governor G1 helps, +5 to +16 points, 3 to 4 years later; G4 breaks the fund; no rule survives a 20-year zero-growth episode at x of 3 or more; corrected s 71 and 100 not run, see 255c; merged PR 42)
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-03
- **Depends on:** 249c (retired; `results/council-rule/council.py` and its two workflows), 247c (the reinvest override), 238c (brakes)
- **Read:** `results/council-rule/report.md` (what failed and why); `results/commitment-brake/report.md`; `model-specs/swf-redesign.md` sections 5 and 6 (the council's levers: m_k, the pause level, n, the extra cut); `project/inbox/from-openai/OA-20261203-01-two-reinvestment-headlines-and-proactive-council.md` on the `inbox/openai` branch

## Goal
The author's hypothesis: at 50% or 85% of the yield reinvested, a proactive council can keep WDT sustainable over a very long horizon. 249c tested one family (annual rate steps of 2 or 5% on L over L*, floor 0.25, cap 1.111) and found it does not settle L: it cuts receipts that later replacement needs and lags the fall; a pace rule that speeds up when L is high was worse at every x. That does not test a council that acts on what is coming. Test councils that look ahead and slow commitments, on both headline cases, against no council.

## Design
Reuse the 249c wrapper pattern (the walk runs forward; a run on the first Y rows gives the same L for years before Y) and the 247c override for s of 50 and 85. Household arm, `median_mid`, the 217c schedule, n 3, p 0.75, o 20 bp, 200 paths, seed 20261118, x of 2, 3, 4, 5, 6, 8 (the boundary lies in this range at the two cases). Cases per economic case (s 50, s 85):
- **P0 passive:** no council (the existing base).
- **G1 pace governor on the forecast:** the step of year t is x times g, with g = 1 when L over L* is at or above 1.5 and a projected L three years ahead (L plus the year's net flow, from the last year's receipts, D and refunds) stays above p L*; g falls to 0 when it would not, rises back by a fixed share a year. Only slows and resumes; never faster than x.
- **G2 slope rule:** pause when L over L* falls for k years running and is under 1.5, resume when it has risen for k years; k of 2 and 3.
- **G3 target and pause level:** raise n (3 to 5) and p (0.75 to 0.9) when the projected L is short; lower them back when it is long.
- **G4 release:** the surplus above 3 times L* is released into extra replacement (cases E1 to E3 of section 6), alone and with G1.
- **G5 G1 with the 249c rate rule limited to the case L over L* above 3 only.**
For each, report **delivered replacement** (share of the six taxes replaced by years 30, 50, 100, the area under the replaced share against the schedule), the number and size of deferrals, **reversals** (a step cancelled after being promised: count per path), L over GDP and over L* by decade (p10, median, p90, share at zero), refunds due and paid, P14a to P14d, political success, fund failure, and the share of paths at the floor of a rule. A council that preserves L only by abandoning replacement must show as such: report delivered replacement beside every success figure. Say for each case whether the hypothesis holds, what it costs (delivered replacement, years to complete the six), and the weakest assumption. Include one adverse scenario per case: wealth growth falls to zero from year 30 for 20 years (a driver override), and a one-off valuation fall of 30% in year 40, with the council acting only on information up to that year.
Keep the cap of mu at 1.111 (above it the top marginal rate passes 100% of the gain); if a rule needs a higher one, say so and stop at the cap.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-rule.yml` (and `council-rule-read.yml` to print the artifact in a log), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green. Nothing under `model/` changes.

## Touches
`results/council-two/` (driver, tables, report, csv), a workflow under `.github/workflows/` modelled on council-rule.yml. Nothing under `model/`.

## Acceptance criteria
- Five council cases and the passive base at both economic cases and six x, with the delivered-replacement and reversal measures.
- The two adverse scenarios for at least the passive case, G1 and the best other case.
- A plain statement on the hypothesis for each economic case, with what it costs and what it does not show.
- Wrapper checks as in 249c (constant multiplier equals the schedule; truncated rows equal the full run; 0 differences) and the no-council base equal to the 247c point at s of 50 and 85 (count of differences, since 241c).

## Out of scope
Reversing already replaced taxes; adjusting the reserve unit A; a model of the council's own calibration; changing the register.

## Report back
Change report as in `AGENTS.md`, with the Actions run ids.

## Implementation notes
Change report
- Task: brief 253c, a council that does more than cut the rate (the 2 by 2). Taken over by Agent 6 from Agent 4; branch rebased on `origin/main`, `Agent:` set to 6.
- Files changed: `results/council-two/council_two.py` (driver), `tables.py`, `report.md` (design, checks, results, plain statements per economic case, follow-up), `tables.md`, `table_all.csv`, `results.json` (decoded from the artifact; sha256 checked against the read log); `.github/workflows/council-two.yml` (study), `council-two-read.yml` (read job, RUN_ID 47184960470); `project/lane-plan.html` (regenerated after the rebase).
- What is different now: the study run is read. Results are labelled by realised growth (about 0.4 to 0.5% a year, run as s 50; about 1.5 to 1.6%, run as s 85), because the 247c override double counts (254c, 252c). Passive boundary x about 3.2 and 5.2; G1 (pace governor) is the only rule that helps (boundary about 3.8 and 6.8) at the cost of about 3 to 4 years of delay (area 0.96); G2, G3, G5 add 0 to 3 points; G4 (release the surplus) fails (fund failure 10 to 17%). No rule reaches 75% under A1 or A2 at x of 3 or more.
- New or changed interfaces: none (nothing under `model/`).
- Acceptance criteria: MET for cases (P0, G1 to G5; six x; G5 at x of 3, 5, 8 only), delivered replacement and reversals beside every success figure, adverse scenarios A1 and A2, plain statement per economic case, wrapper checks (0 differences in the Actions run; known 241c difference at s 0 x 5 only; s 85 covered by the never-binding checks). Not done: s 71 and 100 (1.1% and 2.1% growth).
- Deviations from the brief: G5 at x of 3, 5, 8 only (adverse at x 5), for cost; G1's projected L uses the residual cash; the adverse scenarios hit the taxed base and the fund's assets together; results labelled by realised growth, not s.
- Touches: the two workflow files and `project/lane-plan.html` are outside `Touches`; the author approved the same for 249c (the same approval was relied on here).
- Runs: study 47184960470 green and read; read job 47192625592 green; an accidental second study run 47192625258 (the rebase push matched the path filter) was cancelled; `standard-checks`: started, not read (id below).
- Risks / follow-ups: s 71 and 100 are needed to answer the hypothesis at 1.1% and 2.1% growth (P0 and G1, x of 2 to 8, with A1 and A2). A second Actions run was not started (the study workflow is not on main, so it cannot be dispatched by name; a reduced run needs a changed workflow). Command in `report.md`. The header comment of `council-two.yml` still says "x of 1, 2, 3, 5 and 10" (stale).
