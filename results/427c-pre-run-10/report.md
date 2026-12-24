# 427c pre-run-10 report

Tree: `origin/main` at c2eafec7 (433c merged, lien on by default), plus only the files of this branch (`results/427c-pre-run-10/`, one workflow, the progress file); no model file changed. Stage S1 (items 1 and 2, read only) done; S2 (items 3 and 4), S3 (items 5 and 6) below.

## S1 item 1: the base reproduces itself: PASS
- **Neutral counts and the 423c cells, lien off** (run 50037842650, the 433c S4 driver re-run on main): a breach 15.1%, a neutral 212 and 2, b breach 0.5%, b neutral 184 and 0; wanted the same; `early_ok` true, no failed job.
- **433c S4's lien-on base**: all 78 rows by 106 columns of `cells.csv` equal the committed `results/433c-pension-lien-default/base-cells.csv` to 1e-9 relative, except the `seconds` column (wall time); `tables.md` is identical apart from the wall time line.
- **One stored run 9 cell, lien off** (run 50038089638, `repro_run9.py`): `unreactive_pair` in a at x 5, in b at x 5, and in a at x 40, seed 20261118, 1,000 paths, 300 years, against the 28 fields of each stored row of run 49184342133 (brief 392c): 0 differences in all three cells.

## S1 item 2: pins and tests fresh: PASS
`standard-checks` on PR 249 (run 50038150287, head 9c5f45e5) took the heavy path, not a gate skip: suites, the model suite without convergence and split (byte-equality tests on, `EQUALITY: true`), the quick 20-path run, the lever smoke (58 of 58 entries), the agent documents and the tripwire (`TRIPWIRE: true`); all green. No pin was recaptured.


## S2 item 3: dead code and unchecked inputs: DONE
- **`schedule_family` and `threshold_basis` removed** from `levers.json` (checked: no reader in `model/`, `tests/` or the tools; `runner.py` hard-codes `logistic_ln`), with their rows in `parameter-provenance-ranking.csv`, `-curated.csv`, `parameter-provenance.csv` and `.md`, the line in `parked-levers.md` and the register sentence. The register has no table row for either (only a sentence), so there was no row to delete. The schedule's functional form stays named in the register's judgement constants.
- **`replacement.check()` range-checks `n_one`**: a whole number, at least 1, and (when the caller gives it) at most the number of taxes in the base; 0, negative, too large and 2.5 raise `ValueError`. The default 6 is not checked against the base: my first version did, and five tests with a two-tax base and the default failed on Actions (run 50043583192), so the upper bound applies only to a value given (`test_replacement.py`, 4 lines; the file is at its budget of 250). The file is at 369 of 370.
- **`project/brief-suggestions.md`: the entries that bear on a run 10 number** (a list for the author; nothing edited except the status of the `n_one` entry). 29 entries are open or unmarked.
  - *Bear on a number, still open:*
    1. 344c, `pace_carry` and `retirement_pace` under `parallel` are accepted and ignored: a run 10 cell that sets `pace_carry` on under `parallel` runs without it.
    2. 344c, the register's retirement-order default and several ranges are stale: which order a default run reads is `parallel`, the council's driver sets `ascending`.
    3. 411c, an assumed productivity gain raises the breach and lowers the fund at year 100, untraced (a real channel or a defect).
    4. 341c, x is not re-solved under `line_anchor: external` with `cohort`; and the wealth to GDP ratio in b reaches 148 to 297 times GDP at year 300 (a: 21 to 36): the 300-year numbers in b.
    5. 227c, the Rich List total and count do not scale with the economy: only if a cell changes the population or GDP level.
    6. 410c, the stored 268c counts no longer reproduce (political 236 and 193 against 212 and 184); the pin is stale and any study that gates on `same_as_268c` stops. S1 shows main reproduces the counts 212 and 2, 184 and 0 on its own; a re-pin is the author's word.
    7. 259c, LDW's "99% never cross" against I-D4b's 52.4% of adults above the threshold: the payer shares.
    8. 370c, `bloc` and `maj50` carry no duration: how run 10's majority claim is read.
    9. 385c, run 8's grid cases are 10,000 paths, not 3,000: the sampling error quoted for any run 8 against run 10 comparison.
    10. 344c, `levers.csv` is the register's tables: 20 lever keys never reach the presentation of a run 10 cell (`fund_cap`, `promise_*`, `l_bound`, `levy_phase` and others).
  - *Looks answered by a merged brief (not re-checked here):* 343c B1 and B2 (351c fixed `live` and `NoHook.cap_cut`; seen in the code); 350c and 360c `fund_cap` replace (361c); 389c and 357r pack lines at the 2023 forecast (404c; no `forecast` line remains in `receipts.csv`; the manifest's source and vintage is not checked); the base moved between 321c and 407c, problem 1 (423c); `n_one` (this brief). 343c B3 and B4, C1 and C3 were not checked.
  - *Do not bear on a number:* 179c speed, I-D1h to p decision lines, O7 unit, one pin file, per-seed rows and run id of the pace map, runner.py budget, the one hook loop (420c did it), the valuation paper, the path-move notes of 163c and 165c, the 263c funding-ratio rule candidates.

## S2 item 4: the switch table: DONE
`results/427c-pre-run-10/switches.md`: every switch run 10 reads, its default, what run 9's BASE set, the brief that added it and what a cell means. It does not yet include 428c's declaration switch or 434c (neither merged); the run 10 setting of each stays with 415c.

## Item 6: the CGT basis identity and a trace of the kernel (OA-20261216-03)
I did not do this item in S1 and S2 (I missed it in the brief; the user's later messages did not name it). Done in S3.

**(a) The identity, tested** (`results/427c-pre-run-10/basis_identity.py`, `tests/project/test_basis_identity.py`, 12 tests, deterministic). For the rule the model's comparators use (cash reinvested in the same holding): sold phi Wg of value and phi B of basis, tax T = par x phi x max(Wg - B, 0), reinvested phi Wg - T, closing basis (1 - phi) B + phi Wg - T, closing value Wg - T. It reconciles for phi in {0, 0.25, 0.5, 1} (opening basis less basis sold plus net proceeds reinvested; and the gain left after tax is exactly the unsold share of the gain, (1 - phi) (Wg - B)).
The welfare scripts' `uplift` (`results/281c-welfare-extension/ext.py`, line 42) writes (1 - phi) B + phi (Wg - T): the same at phi 0 and 1 and higher by (1 - phi) T between, so it taxes less later. In one step (B 60, Wg 100, par 0.2): closing basis 68.0 against 69.5 at phi 0.25 and 76.0 against 78.0 at phi 0.5. Over 50 years and 2,000 paths (one illustrative draw, mean 4%, sd 12%, par 0.2) the welfare form collects 8.2% less tax at phi 0.25 (0.8665 against 0.9434) and 5.0% less at phi 0.5, and leaves terminal wealth 3.7% and 3.3% higher; at phi 0 and 1 the two agree. **The fault is real and reported, not fixed** (the old papers are not updated); `basis_identity.txt` holds the printed table. The test fails if the welfare form were corrected, so it names the fault as a standing fact.

**(b) The trace of `model/model_v3`**: every place that updates a basis after a sale or a partial realisation. The kernel has no partial realisation: the WDT taxes the change in declared wealth since the last assessment and rebases the whole holding every year, so phi is 1 by construction (both forms of the identity agree at phi 1). Pass means "matches the reinvested-net-proceeds convention, or another convention the code states and keeps".

| place | identity it implements | result |
|---|---|---|
| `kernel.rebase` after `assess` (routes A, B sale, C in kind) | Wp = f x dd: the declared value of the units kept after the tax is paid in units; closing basis = Wg - T | pass, tested (A, B sale, C) |
| B in `lien` mode | units kept, the tax added to the deferred balance LB; the base is the declared value net of LB (`LBp`), so closing basis = Wg - T | pass, tested |
| B in `income` mode | the tax paid from external income, no unit sold: closing basis = Wg (the tax comes from outside the holding) | pass under that stated convention, tested |
| `verify_C` (C to Cv) | basis moves pro rata with the units (lam x Wp), no sale, no tax; with `verify_down = reset` the write-down credit for the price excess is denied (`adj`) | pass: pro rata, and a stated rule that is not the reinvestment rule |
| `step_year` Route D reset, `settle_D`, `step_death` (death auction, heir) | after a sale the base is rebased to f x dd; the heir is taxed from a zero base and rebased after the tax (no carry-over of the dead holder's basis) | pass by reading the code; not separately tested |
| `arm.py` 133 and 261 (the household arm's opening and lien-settlement price rescale) | V, dd, Wp and ppu all times the factor f: a pro-rata sale whose proceeds pay the liability, so the unsold basis is (1 - phi) B and its value (1 - phi) Wg | pass under that convention (proceeds paid out, none reinvested); not tested |
| `assess` with `pg_lien` and the pension (`pen`, `penp`; 425c, 433c) | the pension gain is in W_new and W_prev; `penp` = `pen` after settlement; the lien is a deferred balance, not a basis | pass (a liability, not a sale) |
| `support.lockin` (M14) | switching realises the whole embedded gain (phi 1): x = 1 - rate x emb is both what is reinvested and its new basis | pass, tested against the identity at phi 1 |
| `support.system_run` comparator `income_tax_gains` (M13) | the tax is rate x the year's gain, the next wealth is grown less tax: a holding rebased every year (phi 1) | pass (phi 1) |
| `burden.m12` (OH1c) | the unrealised stock U: U + gain less a realised share of wealth capped by U; there is no tax in the free path and no reinvestment, and the realisation is a share of wealth taken from gains first, not a pro-rata share of the gain | not the reinvested-net-proceeds rule, but its own stated one ("a share of gain-bearing wealth, capped by the stock"); no failure; flagged for the author: if the intended rule is pro rata, M12's deferral uplift reads high |

No place fails. Nothing in the main model has the welfare scripts' fault. The one flag is `burden.m12`'s realisation convention, a modelling choice and not a basis defect.

## Item 5: the run 10 plan sized
Basis: `results/427c-pre-run-10/cost.json` (run 50052714465, commit 742f3a2c, 25 cells, 1,000 paths, 300 years, one seed, the lien on, four cells at a time on a 4-core runner), `plan.py` and `plan.md`. 415c has changed three times while this brief ran (the growth axis to 6% with a fund-free cell, the GDP-form fund cap as an arm, R to 75%); the plan counts the text as of `main` 3fe627fe.

- **Cost.** A cell-seed takes 50 to 54 s (four at a time, so 13 s of wall each) in every cell kind except one: the proactive council, the two-phase council (409c), the fund cap, the threshold descent and the unreactive point cell are all 50 to 54 s. **The lien costs nothing measurable** (53.6 s on, 53.7 s off, same cell). The one exception: **the controlled threshold (386c) takes 359 to 1,180 s** a cell-seed (median 827) and 3.5 to 4.5 GB; 415c names the threshold index (424c), not the controlled threshold, so it is not in the count.
- **Memory.** 1.7 GB a worker (peak resident, an upper bound: the forked worker carries the parent); four workers about 7 GB, against 16 GB on the runner (the size is the standard runner's; not checked here). A controlled threshold, if added, needs two workers a part.
- **The grid as I count it** (`plan.md`, 15 rows; each row is cells x seeds x paths and can be changed): **2,730 cell-seeds, 10.0 hours of wall over four parts**, about 2.5 hours a part, against the 350-minute limit (**2.3 times under**) and 43% of the four parts' 23.3 hours of capacity. Run 9 was 2,239 weight and about 3.5 hours a part; run 10 is larger but each cell is cheaper.
- **The big rows**: the run 9 style grid cases (800 cell-seeds at 10,000 paths, 29%), the growth by return 2-D grid (504, 18%), the 431c gate arm (324, 12%).
- **Cases to drop or merge** (none is needed for the limits; these are the options if the guru adds more): (1) thin the growth by return grid to a coarse pass (two seeds, 500 paths, 168 cell-seed equivalents) and refine near the boundary, as the two-phase sweep does: saves 336; (2) the R = 0 arm is the reference arm: counted twice, saves 30 (kept so the arm stands alone); (3) the fund cap on five paces instead of ten: saves 90; (4) the gate's `step` and `completion` commitments and the three architectures are one arm already (431c found them nearly equal); (5) the grid cases' 10,000 paths at the paces beyond x 70 could fall to 3,000: saves about 170.
- **What is not measured**: the 431c gate and ring-fence cells are priced as a council cell (they add a step to the year loop, not a new loop; 431c recorded no wall time); the household arm, which 415c asks R to be checked on, is slower than the legacy cells I timed and is not measured here. Both are the first thing run 10's own `[dry]` (415c S2) must time at one part's size; I could not run that part-sized dry run here because run 10's driver does not exist yet (415c S1 writes it).
- **Storage of the per-path council record (408c)**: the council level array is 300 years by 1,000 paths; as int8 and compressed it is 1 to 35 kB a cell-seed (0 to 22 level changes a path, measured on the two-phase cells), and 300 kB uncompressed. With the final schedule's parameters (about 16 kB a cell-seed at four float32 a path) a cell-seed needs under 60 kB; **2,730 cell-seeds are under 0.2 GB, 0.05 GB typical**: store it per cell-seed in one compressed file a part, not per path. The schedule parameters and the non-council cells (no level array) were not measured; the estimate is from the array sizes.

## The state of main
`origin/main` at 3fe627fe (the three later 415c edits only). 428c and 434c were not merged at the last check; if either merges before run 10, rerun `switches.md`.

## ready for run 10: yes, with three conditions
Items 1 and 2 pass with no difference (the base reproduces to 1e-9, pins fresh); items 3 and 4 are done; the kernel's basis handling passes (item 6; the welfare scripts' fault is real and kept out of the model; `ext.uplift` and `burden.m12` stay flagged, not fixed here); the plan fits the limits 2.3 times under with 1.7 GB a worker. The three conditions:
1. **The grid is approved** (the author, 2026-12-17): exactly as `plan.md` counts it, 2,730 cell-seeds, about 10 hours of wall over four parts, none of the optional cuts applied.
2. **The household arm and the 431c gate cells are not timed.** Run 10's own `[dry]` (415c S2) must time them at one part's size before the full run.
3. **Rerun `results/427c-pre-run-10/switches.md` if 428c or 434c merges first.** It is not rerun now.
