# 252: Why 237c and 247c give different boundaries at the same wealth growth (about 5 against 3.2)

- **Status:** done; retired 2026-12-03 (the 237c and 247c gap is a class effect: all classes 5.04 against net financial and pension 3.21 at 1.07 percent growth, carried by the net settlement factor F4; quote about 5.0 for the 50 percent case; merged PR 41)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-03
- **Depends on:** 237c, 247c (both retired), 235c (the F1 to F4 factors)
- **Read:** `results/wealth-growth/report.md` and `run.py` (237c: extra growth added to all classes, boundary about 5 at +1.1% a year); `results/reinvest/report.md` and `run.py` (247c: the same realised growth from reinvested yield on net financial and pension only, boundary 3.2 at s of 50); `results/rate-trace/report.md` (factors); `model/model_v3/runner/arm.py` (the household hook)

## Goal
Both studies lift payer wealth over GDP by about 1.1% a year, yet 237c puts the 75% boundary near x of 5% and 247c near 3.2%. That gap decides where the central boundary sits (the 50% headline case is somewhere between 3 and 5) and nobody has explained it. Find out what differs and say which number the headline should quote.

## Design
Analysis driver in `results/gap/` with the 237c and 247c overrides. Base point as 247c (household arm, `median_mid`, the 217c schedule, seed 20261118, 200 paths, x of 1, 2, 3, 5, 10, n 3, p 0.75, E0). Hypotheses to separate, one run set each, all matched on realised growth of payer wealth over GDP (calibrate the override so the realised median growth is 1.07% in every case, say how close):
1. **Which class carries the growth:** extra gain on property only, net financial and pension only, physical only, all classes pro rata to wealth, all classes as a flat percentage point (237c's form).
2. **Who carries it:** growth on payers only against everyone (the tax base is payers' wealth), and growth concentrated at the top against spread.
3. **When it arrives:** constant by year against the same total back-loaded.
4. **The settlement and death clock:** whether the extra gain is realised and taxed at settlement the same way in both (the M1a spike every third year).
For each case report the boundary x, political success at each x, and the F1 to F4 factors, payers, average rate and M1a by decade, so the difference can be placed in a factor. State which hypothesis (or combination) accounts for the gap, with the share of the gap each one explains, and say which of the two studies is the better stand-in for the OBR forward case and why.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-rule.yml` (and `council-rule-read.yml` to print the artifact in a log), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green. Nothing under `model/` changes.

## Touches
`results/gap/` (driver, report, csv, a workflow if needed). Nothing under `model/`.

## Acceptance criteria
- Every case matched on realised growth, with the match error stated.
- The gap placed: the share of it explained by each hypothesis, in x.
- A recommendation on which number the 50% headline case quotes.
- s of 0 and the 237c flat case reproduced (counts of differences).

## Out of scope
Changing the model or the register; council rules; double counting (254c).

## Report back
Change report as in `AGENTS.md`.

## Implementation notes
<!-- progress:start -->
- **Done:** driver `results/gap/gap.py` (19 cases + 3 reproduction cases, run in the session, about 9 min on 2 cores), tables, report
- **Next:** merge when `standard-checks` is green on the head commit
- **Decisions:** all-class and "pro rata to wealth" are one case (the same pounds); the proportional-to-gain variant run separately; the per-line mechanism ('ln') checked against the class dict; finpen_top not matchable
- **Gotchas:** the model's account check (1e-9 absolute) fails at very large balances
- **Resume:** branch brief/252-gap
- **Not run:** rough, model suites (nothing under model/); no workflow (the driver ran in the session)
- **State:** done, waiting for standard-checks
<!-- progress:end -->

### Change report
- Task: 252c, why 237c and 247c give different 75% boundaries at the same wealth growth
- Files changed: `results/gap/` (gap.py, tables.py, report.md, csv and json outputs); this brief
- What is different now: a study; nothing under `model/`
- New or changed interfaces: none
- Acceptance criteria: every case matched on realised growth at 1.07% (error 0.00 to 0.08 bp; finpen_top not matchable, recorded); the gap placed: 1.83 x (5.04 all classes against 3.21 net financial + pension) is a class effect (property +2.97 x, physical +0.42, net financial −0.71, pension −0.96, interaction +0.11); who and when explain 0 of it (both studies treat everyone, constant) but move either level (payers only 6.58, back-loaded 3.20); the mechanism is F4 net settlement (decade 10: 0.74 against 0.34; pension 0.23); recommendation: the 50% headline quotes the all-class figure, about 5.0 (237c's 5.24 at 1.10%), with 3.2 as the floor; s 0 reproduced: 0 of 430 against 247c s 0, 1 of 430 against the 237c flat case (the known 241c effect), 237c central 1 of 430, 247c s 50 0 of 430
- Deviations from the brief: x run at 1 to 10 (the brief's 1, 2, 3, 5, 10 are included); "pro rata to wealth" and "flat pp" are the same case
- Risks / follow-ups: one seed, 200 paths; the OBR class split is unknown (the recommendation rests on the revaluation reading); lien balance not measured separately (F4 read instead)
- Instruction friction: none new
- Verification: driver and tables run by hand (no local tests, AGENTS.md Tests rule 2); `check_agent_docs.py` and `build_lane_plan.py --check` run; `standard-checks` (documents and results only) started by the pull request, not read
- Overview sections likely needing an update: none
- Commit / branch: brief/252-gap; merge pending `standard-checks`
