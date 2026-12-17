# 427c pre-run-10 report

Tree: `origin/main` at c2eafec7 (433c merged, lien on by default), plus only the files of this branch (`results/pre-run-10/`, one workflow, the progress file); no model file changed. Stage S1 (items 1 and 2, read only) done; S2 (items 3 and 4) below; S3 not yet done.

## S1 item 1: the base reproduces itself: PASS
- **Neutral counts and the 423c cells, lien off** (run 50037842650, the 433c S4 driver re-run on main): a breach 15.1%, a neutral 212 and 2, b breach 0.5%, b neutral 184 and 0; wanted the same; `early_ok` true, no failed job.
- **433c S4's lien-on base**: all 78 rows by 106 columns of `cells.csv` equal the committed `results/pension-lien-default/base-cells.csv` to 1e-9 relative, except the `seconds` column (wall time); `tables.md` is identical apart from the wall time line.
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
`results/pre-run-10/switches.md`: every switch run 10 reads, its default, what run 9's BASE set, the brief that added it and what a cell means. It does not yet include 428c's declaration switch or 434c (neither merged); the run 10 setting of each stays with 415c.
