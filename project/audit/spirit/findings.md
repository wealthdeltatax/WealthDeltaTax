# 417c S4: findings, for the author's judgement

One row per difference between the confirmed claims (`claims.md`) and the code, and per default behaviour no claim covers (`comparison.md` S3). The last column is the author's and is blank. This list recommends no change to either side and fixes nothing. Evidence is in `comparison.md` (claim rows C1 to C14, S3 rows U1 to U10); code at the `main` commit named there; numbers from a default rough run (20 paths) and from direct kernel calls, not from a final run.

Claims with status **matched**: 1 (yearly assessment on the change), 9 (all tax into the fund), 10 (refunds paid first).

| # | Claim or behaviour | What the code does | Status | Evidence | Author's judgement |
|---|---|---|---|---|---|
| F1 | C3 mirrored refund | Refund rate is read at the lower end point, so it is smaller than the rate a gain of the same size paid: 10 to 20 pays 7.750, 20 to 10 refunds 6.805 | in code but different | `kernel.py:343,351`; `test_K2`; function values in `comparison.md` | |
| F2 | C3 mirrored refund | A fall that ends below the threshold is refunded nothing: tax 0.3445 paid, refund 0.0000 | in code but different | kernel run, 1.0 then +100% then -95% | |
| F3 | C3 refund ignores cause | No code reads the cause of a fall | matched | `kernel.py:325-351` | |
| F4 | C4 refund capped by total tax paid | Cap is also the state's stake at today's value: after a -95% crash, 0.3875 refunded of a 1.672 claim, 7.750 paid | in code but different | `kernel.py:226-236`; kernel run | |
| F5 | C4 refund cap | The cap resets at death | in code but different | `kernel.py:574` | |
| F6 | C8 declaring low loses | Loses only because of 5% yearly verification and the Route D auction; with none, alpha 0.1 ends at 32.30 vs 14.23 honest | in code but different | kernel runs in `comparison.md`; `results/428c-declaration-thorough` | |
| F7 | C7 move between categories each cycle | No household choice of route; shares fixed for the run; alpha fixed for life | not in code | `kernel.py:134-181`; `core/declare.py` | |
| F8 | C6 five asset types, 2 x 2 plus automatic | Four routes by settlement and verification; no fungibility dimension; no fifth type | partly | grep "fungib" empty in `model/model_v3`, `model-specs` | |
| F9 | C5 windows smooth measurement and payment | Off by default; household arm only; the overlay base moves payment timing only; extra deferral charge and levy | partly | `core/window.py`; `levers.json` | |
| F10 | C2 progressive, council sets schedule | Progressive and cliff at the threshold; schedule is a lever grid, not a council output | partly | `schedule.py:38-51` | |
| F11 | C11 fund never fails; taxpayers have a say | Default `rule` regime has no backstop; spec reports failure in 54 of 72 cells; no taxpayer say in code | partly | `levers.json:121`; `promise-regimes.md` | |
| F12 | C12 retire taxes after refunds | Reserves fill first (6.7 years, mean); six cut in parallel; pace x% a year; NI not split | partly | `replacement.py:9,33`; OP1, OP5 | |
| F13 | C13 council of three groups | A control rule, off by default; no such body | not in code | `core/council.py` | |
| F14 | C14 beneficiary bloc, dismantling | Bloc measured (M16, M16b); dismantling not an event | partly | `core/support.py:264-291` | |
| F15 | S3 U1 corporate levy | 2.82% of GDP a year into the fund, no off value; WDT net of refunds 2.82 or 2.25 | not covered by a claim | `core/levy.py`; O1a, O1b | |
| F16 | S3 U2 threshold | Nothing below W_min, rate jumps to 4% at it; payers 62.1 / 50.0 / 26.7 | not covered by a claim | `schedule.py`; OB1 | |
| F17 | S3 U5 death | Heir taxed on receipt; D auctioned at death; burden 1.01 in life vs 19.36 with death | not covered by a claim | `kernel.py:545-574`; O2, O2d | |
| F18 | S3 U3, U4 verification, route mix | Judgement rows with no UK data decide F6 and the misdeclarable share | not covered by a claim | I-D13, I-D14 | |
| F19 | S3 U6 reserves, U7 pension lien, U8 indexation, U9 incidence | See `comparison.md`; U7 shows no effect in the rough run; U8 and U9 not measured | not covered by a claim | `comparison.md` S3 | |
