# 478c S1: assumptions diff, 428c and 440c against the model of record

Read only. No run, no number recomputed. Sources: the 428c brief amendment rulings 1-9 and `results/428c-declaration-thorough/`; `results/440c-route-split/report.md` (440c); `results/267c-tolerant-zone/report.md` (267c, 274c); the 461c brief, runs 10 and 11, `levers.json`, `runner/switches.py`. Direction of effect is my reading of the mechanism, not a measurement. "Rerun" means S2 should carry it as a cell; the author decides.

Model of record: arm C, proactive council at lag 1, tranche levy N1, pension-gain lien on, `lien_netting` net, fund return 4.74 (3.5 and 5.5 labelled), 300 years, seeds 20261118, 20261125, 20261201, 1,000 paths, 30 death phases in run 12 (code default `N_PHASE = 10`, changes only at the 438c freeze). 460r moved one input, `I-T1d` 19.4 to 19.66. H3f is held (476r).

## Table

| # | Assumption | 428c / 440c | Model of record | Moved? | Expected direction | Rerun? |
|---|---|---|---|---|---|---|
| 1 | Council | 428c zone: unreactive; 274c: unreactive. 440c honest cells: proactive lag 1 | Proactive lag 1 | Yes, for the zone | Proactive council reacts to revenue shortfall, so misdeclaration may be partly offset by a faster pace. Zone width could change either way; revenue ratio to honest moves toward 1 if the council compensates | Yes, the main one |
| 2 | Pension-gain lien | 428c S3 off; S4 shows on and off (`sensitivity_lien_on.md`); 440c zone on | On, `net` netting | Yes for S3 headline | Lien takes value at death, so the zone's lower side (under-declaring) is less costly to the state and more costly to the household; S4 already bounds it | Yes, lien on is the base; keep off as a labelled arm |
| 3 | Death-calendar phases | 10 | 30 in run 12 (author, 2026-12-21); code default 10 | Yes (config only) | Finer phases smooth first-death timing; effect on a 300-year PV ratio expected small; 10 and 15 kept at reference cells | Carry 30 as base; 10 as one sensitivity cell |
| 4 | Fund return | 4.74 | 4.74, with 3.5 and 5.5 labelled | No | Higher return widens what the fund discounts at; revenue PV ratios shift with the rate, which 428c already reports at three rates | No new cell; label 3.5 and 5.5 as in run 11 |
| 5 | Discount rates for revenue PV | safe 2.40, fund 4.74, social 3.0 to year 30, 2.5 to year 75, 2.25 after | Same; the brief text still says 3.5 | No (brief text out of date) | none | No; refresh safe rate on the day of S2 if the BoE spot has moved |
| 6 | Schedule, threshold | 217c, £150,000 fixed, `gdp_pc` index | Same | No | none | No |
| 7 | Levy form | N1 tranche | N1 | No | none | No |
| 8 | Growth lever | `cohort`, `external` set by the driver | Lever defaults now `persons`, `arm`; headline and run drivers still set `cohort`, `external` | Default only | none if the S2 driver sets them as 428c did; large if it does not | Check in S2: set explicitly, record in the S2 header |
| 9 | Route mix | Headline UK with business 28/40/5/27; register 50/25/8/17 as reference; all-self 0/0/33/67 | Register 50/25/8/17 is the mix of record; I-D13a-d are framing judgements (J) | Which mix is "central" | Only C and D can be misdeclared, so the share in C+D (25 register, 32 UK with business, 100 all-self) scales the distortion nearly linearly | Yes: carry register and UK with business; keep sweep 10%, register, 100% |
| 10 | Verification hazard | 5% on C and D (I-D14a, I-D14b); C not verified at death in the runner; `death_verify` in S4 | Same; I-D14a author's 2026-11-19 choice | No | none | No; `death_verify` stays an S4-style variant |
| 11 | Consumption | Household accounts (saving ratio and yields consumed) in the household arm; 3.5% (I-D14c) abandoned as central; `out_support.py` O7 and OD1 still 3.5% | Same | No | The single-line 267c and 274c zone still rests on 3.5% and hazard 5% | No for the household arm; flag that 267c and 274c zones are not comparable |
| 12 | Single-line zone (V20, g0) | 267c, 274c: Route C, £20m, median V20 g0 asis zone 0.929 to 1.069; "both" 3.5% and 5% | Not rerun by 461c | Not touched | Supersede by the household-arm zone in S2/S3; keep as a labelled legacy row | No |
| 13 | Opening basis | Both "at alpha" (grandfathered) and honest | Not a model-of-record setting | No | none | Keep both |
| 14 | Haircut on all receipts | 0 to 20% (ruling 8), grid 0, 5, 10, 15, 20 | Not a model input | No | none | Keep grid |
| 15 | Epsilon | 1, 2, 5% | Not a model input | No | none | Keep |
| 16 | Bookends | Persistent, one-shot | Not a model input | No | none | Keep both |
| 17 | Alpha grid | 0.1, 0.25, 0.5, 0.6, 0.75, 0.8, 0.9, 0.95, 1.0, 1.05, 1.1, 1.25, 1.5, 2.0, 3.0, 5.0 | n/a | No | Dense near 1 is enough for epsilon 1%; none | Keep |
| 18 | Paces | 428c point cell x 10 (S3 x 10, 20, 40, 70; S4 x 10, 40) | Run 11: 5, 10, 15, 20, 25, 30, 40, 50, 70, 100 | Grid yes | Wider grid; zone at the pace of the proactive council depends on the pace the council picks, not a fixed multiple | Yes: use the run 11 pace grid, or the council's own pace, since the council is now proactive |
| 19 | Horizon | 300 years, 30 beside | 300 | No | none | No |
| 20 | Seeds, paths | Three seeds, 333 paths each (999 pooled) | Three seeds (20261118, 20261125, 20261201), 1,000 paths each | Yes (paths) | More paths, narrower bands; no bias | Use 1,000 a seed |
| 21 | Input moves (460r, 454r) | I-T1d 19.4 | I-T1d 19.66; 454r ranges are reference rows only | Yes, one input | `I-T1d` is a non-declaration input; effect on the zone expected small, on revenue levels small. Per the 461c S1 logic it is not obviously enough to justify a run on its own | Folded into the repin |
| 22 | Burden measure | PV revenue ratio, % of GDP | Standing 461c requirement: burden pair (wealth tax and income-tax equivalent, income as the change in net worth), funding mix R6 | New requirement | Adds columns, no change to the dynamics | Yes, as columns in S2 |
| 23 | Declaration code | `core/declare.py`, `core/revenue.py`, `declaration` lever off by default | Unchanged since 428c; only a docs line at 5ab477fe | No | none | No |

## Which assumptions plausibly move the zone or revenue enough to rerun

1. Council (row 1). The only change that alters the mechanism: the zone was measured against an unreactive council, the model of record has a proactive one.
2. Lien on (row 2). The brief's own S3 ran lien off; main has it on since 433c.
3. Mix (row 9) and pace grid (row 18). Not new model inputs, but the mix of record and the pace grid changed; they set the scale of the distortion.
4. Death phases (row 3), paths (row 20), `I-T1d` (row 21). Expected small; carried because they come with the repin at no extra cost.

Not worth a cell: rows 4 to 8, 10, 13 to 17, 19, 23.

## Limits and things for the author

- The direction column is reasoning, not measurement. Rows 1 and 2 could surprise.
- The 428c brief text says 3.5% as the social rate; the report says 2.40 / 4.74 / 3.0-2.5-2.25. I used the report.
- I did not find a ledger family for I-D13 or I-D14 (a search returned only unrelated I-D1x rows), so the mix and verification values rest on the register and the 428c reports.
- Run 12 will set 30 phases in its own config, so S3 inherits them; S2 should set `N_PHASE` in its own config, not in code.
- 478c asks the author after S1. S2 is not started.

## Questions for the author

1. Is the council row decisive: rerun the zone on the proactive council at lag 1, with unreactive kept as one labelled arm?
2. Lien: on as base with off as a labelled arm, as I read it?
3. Central mix: register 50/25/8/17, or UK with business 28/40/5/27, or carry both?
4. Pace: the run 11 grid, or the council's own chosen pace?
