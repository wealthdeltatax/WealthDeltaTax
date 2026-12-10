# Ledger of assumptions and normalisations

Seeded by the guru 2026-12-10; brief 358c completes it (search of the code, the register, the decisions and the reports). Every rescaling, normalisation, calibration, cap or substitute that makes one number fit another gets a row; a brief that adds one adds the row (`project/agents/agent-code.md`). Columns: where, what it does, size, labelled in the output (yes, no, where), evidence status, introduced by.

| Id | What | Where | Size | Labelled | Status | From |
|---|---|---|---|---|---|---|
| N1 | The nine's incidence scaled so the nine's pounds per household equal the household tax bill (one factor, about 0.93) | `core/burden.py`, `runner/runner.py` (`incidence_scope: nine`) | national receipts per household about 24,900 against the pack's household total tax about 23,100 | to be stated in the output (354c) | convenience: the pack and the national accounts differ | 354c, author 2026-12-10 |
| N2 | I-D4a centre 6.14 from the pack (the register had 5.94 on calendar-2021 GDP 2,284) | `model-specs/inputs.md` I-D4a; `runner` `ctx.centre` | a sampled run centres on 6.14; a default run uses the central itself | (J) row and decision line | judgement: pack GDP basis | 355c |
| N3 | The household arm reads the pack's GDP and wealth, not the register's I-D4a | `data/country-packs/GBR/wealth_distribution.csv` | 6.14 against 5.94 | no | pack over register | 345c triage |
| N4 | `line_anchor: external`: the lines' aggregate growth scaled to the index plus 1.1 (a) or 2.1 (b) points; saving and accrual first, then every class gain | `runner/line_anchor.py`, `core/arm.py` | flows scaled to 81% (a) and 0% from year 1 (b); class gains to about 76 to 79% by year 100 | report 341c | scenario, not a forecast | 341c |
| N5 | `line_growth: cohort`: a line cannot outgrow the aggregate (rank scaling) | `runner/line_growth.py` | payer share at year 100 100% to 80% (a), 90% (b) | report 338c | scenario | 338c |
| N6 | Situations (a) and (b) calibrated to the payers' wealth growth over GDP on the taxed run (years 1 to 10 against 91 to 100) | `results/council-scenario/run.py`; 255c, 237c | 1.05 and 2.05 points on the taxed measure against 1.1 and 2.1 | partly | calibrated | 255c |
| N7 | Proportional incidence as a fallback for income tax, NICs and VAT | `core/burden.py` (`incidence: proportional`) | `etb` moves at most 2 points | no | fallback | 315c |
| N8 | Pace x solved to 75% political success on the arm as it was (23.7 a, 49.4 b); to be replaced by the pace map and the author's pick | `results/council-scenario/solve_*.json` | one number per situation | no | retired as a pass line (author 2026-12-10) | 268c, 356c |
| N9 | Opening reserve 0.5% of year-1 GDP, descent start £10m, government running cost for 20 years: the hand-picked point's choices | `model-specs/hand-picked-point-draft.md` | n/a | the point record | author's choices | 288c |
