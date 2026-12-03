# 252: Why 237c and 247c give different boundaries at the same wealth growth (about 5 against 3.2)

- **Status:** ready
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
- **Done:** block 0 (branch brief/252-gap, skeleton)
- **Next:** read results/wealth-growth and results/reinvest run.py and reports, arm.py hook; build driver
- **Decisions:**
- **Gotchas:**
- **Resume:** branch brief/252-gap; no driver yet
- **Not run:**
- **State:** in progress
<!-- progress:end -->
