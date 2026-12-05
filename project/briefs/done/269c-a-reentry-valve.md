# 269: A re-entry valve: temporary partial restoration of a retired tax in a long stall

- **Status:** done; retired 2026-12-05 (PR 58; re-entry valve halves fund failure but leaves it above zero in every stall cell and fires in 28 to 32% of none paths; not worth its credibility cost)
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 255c, 253c (reversals are counted), 256c if landed
- **Read:** `results/council-corrected/report.md` (reversals per path, the unmet commitment measures); `model-specs/swf-redesign.md` section 6 (phi_k, the reversal rule)

## Hypothesis
In a long stall the model lets a commitment be paused or reversed but never lets a retired tax come back, so the failure shows up as unmet commitments. A re-entry valve, a temporary partial restoration of the most recently retired tax (a share r of it, for a fixed term), could keep fund failure at zero at the cost of credibility. Test whether it is worth having, and what it costs.

## Design
Corrected inputs (255c), household arm, 200 paths, A1 to A4 and none. Valve rules: **V1** restore a share r (0.25, 0.5) of the last retired tax when L over L* falls below 0.5 for 2 years, for 5 years, then hold; **V2** the same but restore the tax with the smallest efficiency cost first (the order of 266c or of 261c if landed); **V3** phase two only (restore the VAT first). Measure: fund failure, unmet commitment (P14a to P14d), the restored share of D (so the replacement is shown as delivered net of the valve), how often the valve fires (per path and in the none scenario, the false alarm), and the replacement time with and without it. Count each use as a reversal, as the model does; also report the political-failure test with and without counting valve uses as failures, so the author can see how much of the success figure depends on the convention. Headline summaries are reported as **p10, median, mean and p90** over paths (the author, 2026-12-04), with the share of paths where a measure is never reached beside them.
**Falsify:** if the valve does not remove fund failure in the stall scenarios or fires in more than 10% of paths in the none scenario, say so.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/reentry-valve/` (driver, report, csv, workflows). Nothing under `model/` unless the valve cannot be a wrapper; then a default-off switch with a test.

## Acceptance criteria
- Three valve rules at two shares, five scenarios, both growths; the false-alarm rate; both success conventions.
- A plain verdict: is the valve worth its credibility cost.

## Out of scope
Constitutional or legal design of the valve; papers; the register.

## Report back
Change report as in `AGENTS.md`.

## Progress (wdt-code, 2026-12-04)
- Branch `brief/269-reentry-valve`. Driver `results/reentry-valve/valve.py` (a subclass of the 256c Stall hook, driver level, nothing under `model/`), `tables.py`, workflows `reentry-valve.yml` and `reentry-valve-read.yml`. Smoke at 20 paths: a valve that never fires equals the no-valve run (0 differences, P0 and G1, both growths).
- Readings of the brief's ambiguities (in the driver docstring): a use restores min(r, phi_k) of the original base of one tax at year end, holds it out of the schedule for 5 years, then the ordinary schedule may cut it again; "last retired" ties go to corporation tax (the six retire in the same year); V2 order from `results/efficiency/per_tax.csv` (CGT and IHT unsourced, placed after the sourced numbers by assumption); V3 restores at most what phase two has replaced.
- Stages: 1 at 200 paths (x 3, 4 at 1.1%; 5, 6 at 2.1%), 2 at 1,000 paths (x 4 and 6); cases P0, V1, V2, V3 at r 0.25 and 0.5, G1 and G1 with V1 r 0.5; scenarios none, A1 to A4.
- Study run 47414218001 (`reentry-valve study (269c)`): read (read runs 47414335970 and 47423604744).
- Next (author restarts when green): set `RUN_ID` in `reentry-valve-read.yml`, push, decode, check sha256, write `results/reentry-valve/report.md`, change report, doc checks, PR via `gh api`, `standard-checks` id.

## Change report (wdt-code, 2026-12-04)
- **Done:** a driver-level valve (V1, V2, V3 at r 0.25 and 0.5, G1 with V1), five scenarios, both growths, 200 and 1,000 paths. Report `results/reentry-valve/report.md`.
- **Verdict:** both falsifiers are met. The valve halves fund failure but leaves it above zero in every stall cell (1.1% A1 1.6 to 0.6%; 2.1% A1 2.6 to 1.2%, V1 r 0.5), and fires in 28 to 32% of none paths against the 10% limit. Success gains of 0.6 to 3.3 points under the model convention (A) become losses of 0.2 to 2.6 points when a use counts as a failure (B). With V1 or V2 the six never complete in 29% (1.1%) and 15% (2.1%) of paths. Not worth its credibility cost as specified; the G1 council without a valve does better.
- **Touched:** `results/reentry-valve/`, two workflows; nothing under `model/`.
- **Checks:** a valve that never fires equals no valve (0 differences). The artifact sha256 was not compared with the log.
- **Not done:** other triggers or terms; a boundary re-solve with the valve.
- **Author decisions:** whether another trigger is worth a brief; whether V3 (phase two only, which leaves the six untouched) deserves a stricter trigger.
- PR #58. `standard-checks` run 47488788372 (Model checks): started, not read.
