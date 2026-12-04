# 262: Settle pension and other gains in cash each year (the F4 fix): test, and try to falsify

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 252c (retired; `results/gap/`), 255c, 254c
- **Read:** `results/gap/report.md` (F4, the net settlement factor, is the carrier of the gap between 3.21 and 5.04; the arm never sells pension, so tax on pension gains is carried as a lien); `model/model_v3/runner/arm.py` (the household hook, settlement and lien); `model-specs/swf-redesign.md` (settlement, cap, death clock); metrics M15b (cap liquidity timing)

## Hypothesis
If gains on pension (and the other assets the arm carries as a lien) are settled in cash as they accrue, for example out of the fund's own returns, the boundary at 1.1% growth on net financial and pension moves from about 3.3 toward the all-class 5.0. 252c identifies F4 as the carrier but did not measure the lien separately. The idea is that receipts arrive when the gain arrives, not at settlement or death.

## Falsify first (no model change)
Measure the lien balance directly: per year and per class, the tax assessed, the tax paid in cash, and the lien carried, for the headline cases (1.1% and 2.1% growth, net financial and pension reading, 255c corrected s), at x 3 and 5, 200 paths. Then run the **counterfactual that makes the lien zero by driver override or a default-off switch** (settle in the year assessed; the fund's receipts equal assessments). If the boundary does not move by more than its interval (3.17 to 3.38 at 1.1%), say the hypothesis is false: F4 is not the carrier, or the lien is a minor part of it, and stop there.
## If it holds
Quantify: the boundary and the success curve at 1.1% and 2.1% with settlement in cash, 1,000 paths, three seeds; what it costs the taxpayer (the cash a pension holder must find each year, M15b cap liquidity timing, the share of payers whose cash tax exceeds their liquid assets, the forced-sale proxy), and the middle designs: settle a share f of the assessed gain in cash (f of 0, 0.25, 0.5, 0.75, 1), settle only above a liquidity threshold, settle pension from the pension's own accrual at the next contribution. Say which version has the most revenue timing for the least liquidity stress. Headline summaries are reported as **p10, median, mean and p90** over paths (the author, 2026-12-04), with the share of paths where a measure is never reached beside them.
A model change is allowed only as a **default-off switch** in the household hook with a test that the off state equals today's results (0 differences); list the exact lines; the rough-run (Actions) must pass; otherwise stay at driver level.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/settlement/` (driver, report, csv, workflows); if needed a default-off switch in `model/model_v3/runner/arm.py` with its test.

## Acceptance criteria
- The lien measured (assessed, paid, carried) by class and year; the counterfactual boundary against its interval; a plain verdict: hypothesis holds, partly holds, or is false.
- If it holds: the settlement-share curve and the liquidity stress beside it.
- Switch off equals the current run (count of differences, expected 0).

## Out of scope
Pension-fund legal design; papers; the register.

## Report back
Change report as in `AGENTS.md`.

## Progress (wdt-code, 2026-12-04)
- Branch `brief/262-settle-gains-in-cash`. Driver `results/settlement/run.py` (a driver-level override of `HouseholdHook.post`, no change under `model/`; mode off or f = 0 calls the unmodified `post`), `tables.py`, workflows `settlement.yml` and `settlement-read.yml`. Smoke at 20 paths: f = 0 gives 0 differences against off; f = 1 runs without an I1 or `_check` error.
- Stages: A the lien measured and the f = 1 counterfactual (200 paths); B the boundary at f of 0 and 1 (cases 0, 1, 2; 1,000 paths, three seeds); C the middle designs (share 0.25, 0.5, 0.75, accrual, cap 1, 2, 5%) only if the f = 1 boundary clears the f = 0 interval (the gate is computed in the driver).
- **Study run 47403846737 (`settlement study (262c)`): started, not read.**
- Next (author restarts when green): set `RUN_ID` in `settlement-read.yml`, push, decode, check sha256, write `results/settlement/report.md`, change report, doc checks, PR via `gh api`, `standard-checks` id.
