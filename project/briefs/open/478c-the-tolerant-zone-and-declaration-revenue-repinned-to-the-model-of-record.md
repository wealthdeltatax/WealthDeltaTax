# 478c: The tolerant zone and the declaration revenue distortion, repinned to the model of record

- **Status:** ready; agent 3 (author, 2026-12-24); S3; starts when 488c is merged; mode as the session prompt names it
- **Agent:** 3
- **Needs:** 488c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 428c and 440c (retired: the zone and the route split as first computed); 460r (retired: the conformed register); 488c (the confirmation run: S3 reads the zone for the recommended policies; run 12, 461c, was retired unrun on 2026-12-22)
- **Read:** `results/declaration-thorough/` (428c: `report.md`, `design.md`, `measure.md`, `sensitivity_*`, `population.md`) and `results/tolerant-zone/`; `model/model_v3/core/support.py` (`declaration_runs`, `declaration_curve`, `tolerant_zone`); `project/briefs/done/428c-*.md` (the Amendment: rulings 1 to 9) and `440c-*.md`; the run 11 report; `project/decisions.md` 2026-12-16 and 2026-12-21; `results/488c-confirmation/{report,tables}.md` and `run.py`

## What the author asked
Neither run 11 nor run 12 shows the tolerant zone: the run 11 cells carry no declaration column (the report's headline label "the tolerant zone" in its first table means only that the cells that feed the zone are unchanged). The zone and the government's revenue across it were computed in 428c and 440c, on run 10's situations and the assumptions of that date. The author wants the zone as a range, shown across the viable area, **including the revenue distortion from declarations**, and **repinned to the assumptions the model of record actually makes now** (30 death-calendar phases, the conformed register, the proactive council, the lien, the fund return and schedule of the base).

## Added 2026-12-21 (author, from the 417c findings)
The yearly verification of Route C (5%) and the corrective auction of Route D (5%) are two judgement rows with no UK data (I-D14a, I-D14b), and they alone decide whether understating loses (417c F6: alpha 0.1 ends at 32.30 with none, 14.23 honest). Add a labelled arm, verification rate 0, 2.5, 5, 10 and 20% for both routes together (no default chosen by the model), to the zone and the revenue distortion, so the zone is a range over the verification rate. Do it in the same follow-up stage as the burden pair, the x 30 pace and the three seeds.

## Stages
- **S1, the assumptions diff (read-only, report, stop).** List every assumption 428c and 440c pinned (schedule and its rates, lien on or off, council and lag, route mix and the self-declared share, fund return, death calendar and phases, consumption, `lam_C`, `v0_share_C`, horizon, discount rates, the haircut grid, the seeds and the paths) against the model of record's now (the register after 460r; run 12's config). One table: assumption, 428c/440c value, model-of-record value, moved or not, and the expected direction of its effect on the zone. Say which ones plausibly move the zone or the revenue enough to rerun.
- **S2, the rerun on the repinned assumptions (after the author's reading of S1).** The zone from the taxpayer's side as 428c defines it (the range of alpha where final wealth stays within epsilon of honest, epsilon 1, 2 and 5%, curves not a single number) and the government's revenue across and beyond it (the present value ratio to honest, at the three labelled rates, and undiscounted % of GDP). Persistent and one-shot bookends. Under the author's pairing rule, show the burden both per unit of wealth and of income (income = change in net worth).
- **S3, the viable area.** The zone and the revenue distortion over the same axes as the run 12 viability map (pace x, fund return, the haircut factor 0 to 20%): where the nine still completes and the breach stays inside the tolerance at each haircut, so the viable area is drawn with the declaration distortion inside it. Reuse 428c's haircut feed into the revenue model (ruling 8) and the run 12 cells; do not invent a second revenue path. A range wherever the evidence gives no single value (the self-declared share 10%, register take-up, 100%).

**S2b (released 2026-12-22):** the burden pair, a pace where the council acts (x 30), three seeds of 1,000 paths, and the verification-rate arm below. Report and open a pull request; S3 is not started.

## S2b read (guru, 2026-12-22; `results/478c-tolerant-zone-repinned/s2b-zone.md`, PR 299)
Accepted. For S3: the run 12 map and cells above do not exist (461c retired); use 488c's cells for the recommended policies. Carry the verification rate as a range: it moves the honest-open upper bound, not the grandfathered rich zone. x 30 changes completion years but not the zone or the revenue ratio.

## Done when
S1 table approved; S2 curves on the repinned assumptions with the old (428c) curves beside, labelled; S3 viable-area figures through the 463c generator (specs and the scenario file, no new chart code); report; tests and `standard-checks` green.

## Out of scope
Any enforcement, penalty or detection; new behaviour (run 13, 475c); the old papers.

## From 488c (guru, 2026-12-24)
488c did not run the tolerant zone or the declaration haircut arm. S3 does both, for the policies the author chooses from `results/488c-confirmation/report.md`, with the verification rate (0 to 20%) as a range. S3 starts when 488c is merged and the choice is made.



## S3 as it stands (guru, 2026-12-24; read before S3 above)
- **The recommended policy (author, 2026-12-24): Fast with T2 and the council's runway band at 40 to 80.** Light-75 and Fast at the old band are dropped.
- "The run 12 map and cells" means 488c's (`results/488c-confirmation/`: 37 scenarios, `short_reserve_return` 1.46 flat, stepped). New runs for the haircut use its driver, so the engine is wrapped for the lever and each record is checked for `stepped`.
- S2b's zone was computed before 495c. Say whether the safe rate on S moves anything S3 reads; do not rerun S2b without a reason.
