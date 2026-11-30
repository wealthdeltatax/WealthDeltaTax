# 207c: fund cap and excess release (report)

Brief 207c, specification `model-specs/swf-redesign.md` sections 2 to 5. Branch `brief/207c-fund-cap`. Merged after the author's rulings of 2026-11-30 (section 7).

## 1. What was built
- `model/model_v3/core/fund_design.py` (108 lines): A1, A2, A3; short target `s A` or `s_b` times the largest refund of the last 10 years; long target `l A`; cap `(s + l) A` with the optional ratchet; the release `X = max(0, S + L - cap)`; `Lbar` over `q` years; the events `breach` (S below zero after a refund: recorded, never repaired) and `below` (S under its target after the fill); `fund_view` gives the result under `fund()`'s keys.
- `revenue(..., design=None)`: `design=None` calls `fund()` exactly as before. A design dict (see `fund_design.DEFAULT`) calls the capped fund; relief then equals the release (M1c is income less the growth the stock keeps, as before). The household ledger is refused (ValueError), not worked around.
- Register rows I-D8d to I-D8j (A option 1/2/3, `w`, `s`, `s_b`, `l`, `q`, `delta`); register 302 to 309 rows. Nothing reads them yet.
- Not done, outside the brief's Touches: the runner does not pass `design` (`runner.py`), so no run reaches the switch; the early check patches `revenue()` in `early_check.py`.

## 2. Which A does `fund()` use today
A2 of A1: the mean over `a_window` (5) years of `max(net, 0)`. Not A3 (refunds). `metrics.md` P1 says refunds: text and code disagree. The test `test_a1_is_the_positive_part_a2_the_trailing_mean_and_matches_fund_today` pins that A2 equals `fund()['A']`. Reported, not decided.

## 3. Early check at `median_mid` (swf-redesign 13.1)
Driver `early_check.py` (one fixed schedule: k_ln 1.0, tau_0 0.04, tau_m 0.9, ratio 0.5; 200 paths; seed 20261118; `core_run` with `full=True`; files `early_check_legacy.json`, `early_check_household.json`). The household arm is run with its public ledger dropped (the design refuses the ledger), so its numbers are an approximation.

**Legacy arm.**

| design | fill year, median (P10 to P90) | short fill | cap, % of GDP at y10, 25, 50, 100 | paths with a breach | mean release, % of GDP |
|---|---|---|---|---|---|
| A2 s=l=3 w=5 | 6 (6 to 7) | 3 | [40.8, 31.4, 22.6, 16.5] | 1 | 4.84 |
| A1 | 6 (3 to 9) | 4 | [104.7, 77.2, 49.4, 17.0] | 129 | 4.67 |
| A3 w=5 | 5 (3 to 11) | 5 | [5.2, 3.2, 1.3, 0.2] | 180 | 4.08 |
| A2 s_b=1.5 | 4 (3 to 5) | 1 | [29.3, 21.5, 14.4, 8.7] | 164 | 4.51 |
| A2 ratchet 0.05 | 7 (6 to 9) | 3 | [50.0, 37.5, 25.1, 16.7] | 1 | 4.86 |

**Household arm, ledger dropped (approximate).**

| design | fill year, median (P10 to P90) | short fill | cap, % of GDP at y10, 25, 50, 100 | paths with a breach | mean release, % of GDP |
|---|---|---|---|---|---|
| A2 s=l=3 w=5 | 6 (5 to 8) | 3 | [40.6, 37.5, 25.3, 31.8] | 0 | 5.52 |
| A1 | 4 (4 to 5) | 4 | [23.8, 22.3, 21.3, 53.8] | 0 | 5.27 |
| A3 w=5 | refused: A3 needs a refund series with refunds in it (the household arm books them inside the tax l | | | | |
| A2 s_b=1.5 | 3 (3 to 4) | 1 | [20.3, 18.7, 12.7, 15.9] | 0 | 5.21 |
| A2 ratchet 0.05 | 6 (6 to 8) | 3 | [40.6, 37.5, 28.0, 31.8] | 0 | 5.55 |

**Against the targets.** v2 fill years 3 and 7: the short reserve fills in year 3 (match); the cap is reached in year 6 at the central design (P10 to P90 6 to 7 legacy, 5 to 8 household), one year earlier than 7. Capped stock of about 23 to 31% of GDP: **missed at year 10.** The cap is 6 A, A is 7.1% of GDP at year 10 and 3.9% at year 50 (legacy), so the cap is 41% of GDP at year 10, 31% at 25, 23% at 50 and 16.5% at 100 (legacy; household approx 41, 38, 25, 32). The 23 to 31% band holds from about year 25 to year 50 only. Not retuned.

**Short multiple against breaches** (A2, `w` = 5, legacy arm):

| s | paths with a breach | first breach year, median | cap % of GDP at y10, y50 |
|---|---|---|---|
| s=0.5 | 141 of 200 | 13.0 | [23.8, 13.2] |
| s=1 | 69 of 200 | 17.0 | [27.2, 15.1] |
| s=3 | 1 of 200 | 79.0 | [40.8, 22.6] |
| s=6 | 0 of 200 | None | [61.2, 33.9] |

At the central s = 3 one path of 200 breaches (year 79 in the sweep; the 40-path run showed it at year 54 on another draw): three consecutive years of net receipts near minus 500bn, which empties S (3 A) while L is still full; the rule forbids paying a refund from L. Household arm (ledger dropped): no breach at any s.

## 4. Acceptance criteria
| criterion | result |
|---|---|
| Switch off, outputs byte-identical | Met, with one stated difference. `--size rough` (household, 20 paths, `median_mid`, seed 20261118, `--run-date 2026-01-01`), main against the branch: identical except `inputs_sha256`, which changes because the register has seven new rows. Not run at `quick` size. |
| Cap invariant in every year of every path | Met: 0 violations, 200 paths, every option, both arms; tests on three A options and the ratchet. |
| Zero short-reserve breaches at the central setting | **Not met on the legacy arm**: 1 of 200 paths (0.5%). Met on the household arm with the ledger dropped (0 of 200). |
| Release never negative | Met: minimum release 0.0 in every run. |
| Stress test at `s_b` = 1.5 | Met on the constructed series in `test_stress_year_refund_does_not_breach_at_s_b_1_5_but_does_below_the_refund` (no breach at 1.5, a recorded breach at 0.5). **On simulated legacy paths `s_b` = 1.5 breaches in 164 of 200 paths** (cause not investigated): a stress-year refund target does not protect S against multi-year losses. |
| Three A options and the ratchet each tested; register rows pass the checklist | Met: `test_fund_design.py` (A1, A2, A3 and its refusal, ratchet, s_b, `Lbar`); checklist run (`inputs.md`, count lines, `judgement-decisions.md`, `inputs-display.yml`, `build_inputs.py`, `page_cards.py`, `make_fixture.py`, pins 302 to 309). A3 on the legacy arm: cap 5% of GDP at year 10 falling to 0.15% at year 100 and 180 of 200 paths breach (the mean refund is small against net receipts). On the household arm A3 is refused: the arm books refunds inside the tax line, so `run['refund']` is zero. |
| Run time against the ledger | Switch off: the code path is `fund()` unchanged; `rough` runs of main and the branch each finished in about a minute (not timed with `bench.py`). Switch on: not measurable at run level (not wired). The fund walk alone, T = 100, P = 1000, best of 3: `fund()` 38.7 ms, `capped_fund()` 8.6 ms (ratio 0.22). Ledger row added. |

## 5. Checks run
`tests/model/data` 97 passed; `tests/model/gate` 16 passed (`test_real_repository_is_closed_today` deselected, as the guide says); `tests/website/cards` 8 passed; `tests/project` 40 passed; `tests/model/model_v3` **not run whole** (hours): `test_fund_design`, `test_budget`, `test_rules`, `test_groups`, `test_out_revenue`, `test_revenue`, `test_ledger`, `test_m2_total` 74 passed, `test_legacy_digest` 2 passed (numerics path `NPY_DISABLE_CPU_FEATURES=X86_V4`). The off path is a keyword default, confirmed by the byte comparison.

## 6. For the guru and the author
1. Wiring: a brief to pass `design` from the runner (and to carry the ledger case) is needed before any run reads the switch.
2. The central design breaches S in rare multi-year loss paths (rule: no draw from L for refunds). Options for the author: larger `s` (s = 6 gives 0 breaches of 200 at the cost of a 61% of GDP cap at year 10), or a ruled exception that lets L cover a refund S cannot pay.
3. The 23 to 31% of GDP reference holds only mid-run; at year 10 the cap is about 41%. Which year the 2026-11-25 figure meant is for the author.
4. Layer: `fund_design.py` is at L1 (numpy only) so `revenue.py` (L2) may import it; the guru confirms.

## 7. Author's rulings, 2026-11-30
1. The central-setting breach (1 of 200 legacy paths at s = 3) is accepted as a recorded rare failure: the criterion reads "breaches reported", not zero. The rule stands (no refund from L); s stays 3.
2. The 23 to 31% of GDP reference means mid-run (years 25 to 50): the early check counts as met on that reading (cap 31% at year 25, 23% at year 50).
3. The switch is merged reachable only through `revenue(design=)`; the guru writes a wiring brief (runner, household ledger, A3 refund series).
4. Merged on the subset (74 tests plus the legacy digest) and the rough-size byte comparison; no quick-size comparison, no whole `model_v3` run.
