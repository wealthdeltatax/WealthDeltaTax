# 343c: code review of the fund, waterfall, levy and promise-regime code

Brief 343c. Read-only: nothing under `model/` changed, no test or study was run. Read against `model-specs/swf-redesign.md`, `fund-cap.md`, `promise-regimes.md` (the levy file against its own header, not against `corporate-levy.md`, which I did not open) and the reports of 336c, 339c, 340c, 349c. Commit read: main at 869990f3. Line numbers are of that commit. "Failing input" is a reading of the code, not a run: each is marked checked-by-reading. Severities: bug (wrong output for a legal input), claim (a report or docstring says what the code does not), tidy (dead, duplicated, or default differs from the spec). Counts: 4 bugs, 5 claims, 8 tidy.

## 1. The claim the brief asked about
**C1 (claim) `results/207c-fund-cap/report-336c.md:15`: "the target keeps growing with the model's refund bills".** The code does not support it. `fund_design.reserve_unit` (line 46) sets A2, the default, to the trailing mean of the positive part of NET receipts (`waterfall.py:128`, `revenue.py:461`: `rec - ref`); S* = s A (`waterfall.py:134`) and L* = max(l A, n (D + Delta)) (`waterfall.py:187`). Refunds enter the target only through A3 and `s_b` (rows `I-D8d` = 3, `I-D8g`), neither default (349c measured them). What grows is the receipts (levy and gains, 340c section 5) and D, the replaced revenue. Proposed fix: reword to "the targets keep growing with the receipts and the replaced revenue (340c)". The conclusion of the 336c bullet (the cap does not stop the growth) stands: it is the surplus above the target that the cap releases.

## 2. Bugs
| # | file:line | what | failing input (by reading) | wrong output | fix |
|---|---|---|---|---|---|
| B1 | `waterfall.py:233-234, 238` (also `229`; `fund_design.py:92, 102`) | `live = A[t] > 0` decides whether S and L are checked against their targets, but with `s_b` (`waterfall.py:134`) S* does not depend on A | A2 or A1 with a window of non-positive net receipts, `s_b` 2 and a refund in the last ten years: S* > 0, S = 0 | `s_below`, `s_fill`, `both` and `fill` ignore the year; S is short and no event says so | `live = (Snt > 0) \| (Lt > 0)` (or A > 0 only when `s_b` is None) |
| B2 | `waterfall.py:33-47, 231` | `NoHook` has no `cap_cut`, but `fund_cap` with `use: replace` calls `hook.cap_cut` (`waterfall.py:231`) | `waterfall_fund(rec, ref, r, cfg=dict(fund_cap=dict(multiple=2.0, use='replace')))` with no hook | AttributeError (the runner prevents it, a direct call does not) | give `NoHook` a `cap_cut(t, X)` returning `(0, X)`, or raise a ValueError in `waterfall_fund` when `use` is `replace` and no hook is given |
| B3 | `levy.py:40-42` | `setting` reads `levers['axes']['tau_0']` before it checks that `corporate_levy` is one of the allowed names | `levers = {'corporate_levy': 'tranch'}` (typo, no `axes`) | KeyError instead of the intended ValueError | check `v in ('credited', 'tranche')` first |
| B4 | `waterfall.py:130-133` | `l_bound` set directly in `cfg` as an int is neither `'a3'` nor a float, so it is silently ignored (the lever path `bound_setting` returns a float, so only direct callers are hit) | `cfg=dict(l_bound=2)` with GDP given | no bound, no error | `float()` it in `waterfall_fund`, or test `isinstance(lb, (int, float))` |

## 3. Claims the code or a report does not support
| # | where | claim | what the code does | fix |
|---|---|---|---|---|
| C2 | `waterfall.py:111` (docstring) | "`gdp` ... is kept for callers and no longer used" | It is used: `reserve_gdp` (`:128`), `l_bound` (`:133`), the backstop ceiling (`:164`) | rewrite the sentence |
| C3 | `results/339c-promise-regimes/run.py:92-102`; `waterfall.py:248` | `share_paid`, `worst_year_share_paid` read as the share of claims paid | `claim_paid` is `refc`, the claim the cap admits (`waterfall.py:157`), not what the fund paid: a fund failure on the admitted part (`U1`, `:162`) is in `unpaid`, not netted | the invariant paid + deferred + lost = claims holds for admitted claims; rename to `claim_admitted`, or report `refc - U1` as paid; check the 339c report's `share_paid` against the unpaid-refund counts of the same cells |
| C4 | `waterfall.py:238`; `results/349c-fund-calibration/report.md` (349c, mine), `results/340c-fund-targets/report.md` | "S empty at the refunds" | the flag `s_empty` is `s1 <= TOL & due > TOL`: S is zero after the refunds are paid, whether S was short, exactly spent, or its target was already zero (A3 and `s_b` late in a run, `S*` near 0) | rename the flag `s_zero_after_refunds`; in 349c read the unpaid column, not the empty column (the 349c report says so; its "empty in every path" for A3 and `s_b` should be read as "S was zero after the refunds in every path") |
| C5 | `waterfall.py:263`, `waterfall_view` | R "what leaves the fund for the budget (release and replacement)" | R = release + `repl_paid` + `cap_cut`. The planned draw `pl`, `pp` (cash and L, `:211-213`) and, with the cap off, `extra_used` (`:223-227`) leave the fund and are in none of the three. They may be booked elsewhere (`replacement` records `PLANNED`, `EXTRA`; the revenue identity tests pass), but I could not confirm this from the three files | add one test: with the cap off and an extra cut, fund outflow (refunds, costs, R, planned, extra, rebate) equals receipts + return - change in S + L; or add a line to the docstring saying where planned and extra are booked |
| C6 | `waterfall.py:27` (`EXTRA = dict(n=0.0, o=0.0, cap=True)`) vs `swf-redesign.md` | the spec's central n is 3 (`I-D8l`) and `o` 20 basis points | a direct `waterfall_fund(cfg=None)` runs the "plain 3 A comparator" with no running cost; the runner passes the register's values | say so in the docstring of `waterfall_fund` (the header does not) |

## 4. Tidy
| # | file:line | finding | fix |
|---|---|---|---|
| T1 | `waterfall.py:109, 202-203` | `swap56` is used by one test (`test_waterfall.py:151`) and no study; "for the report only" | keep or drop with the test; say which |
| T2 | `waterfall.py:75-86, fund_design.py:25-32` | unknown keys in `cfg` pass through `fd.check` (`{**DEFAULT, **d}`), so a typo (`cap_on`, `l_bond`) is silently ignored | reject keys outside `DEFAULT` and `EXTRA` |
| T3 | `waterfall.py:51-54` | an invalid `cap_release` raises even when `fund_cap` is `off` | test `u` only when the cap is on |
| T4 | `waterfall.py:89-97, 143-157` | `capped` needs `rg['levy']`, added by `revenue.revenue`; a direct call without it is a KeyError | validate in `waterfall_fund` |
| T5 | `fund_design.py:97-99` | S below zero (a breach) earns the fund's return `r` as a negative balance (borrowing at the fund return, a loss year shrinks the debt); the docstring says "recorded, never repaired" | document it, or carry the breach at 0 return; `capped_fund` is the 207c fund (`revenue.py:463`), not the headline |
| T6 | `fund_design.py:30-32, 46-54` | `w` and `q` are accepted as floats and cut by `int()` (2.5 is 2) | require whole numbers in `check` |
| T7 | `levy.py:78-80` | `net` returns a scalar (`I-D7a`) for `None` and a dict of arrays otherwise; every caller has to branch | document the two shapes in the docstring (done in part) or return `None` |
| T8 | `levy.py:69-73` | `lines` treats any `kind` other than `'tranche'` as `credited`; `setting` only produces the two, so only a direct caller is hit | `if kind not in (None, 'tranche'): raise` |

## 5. Coverage (every function of the three files)
| file | function (line) | read against | result |
|---|---|---|---|
| `fund_design.py` | `check` (25) | spec options | T6 |
| | `rolling` (35) | trailing mean/max, window shorter at the start | no finding |
| | `reserve_unit` (46) | A1, A2, A3 of the spec section 2 | C1 (what A holds); A3 raises when no refund exists (documented) |
| | `stress_target` (56) | `s_b` x the largest refund of ten years | no finding |
| | `mix_return` (63) | `fund()` mixing | no finding |
| | `capped_fund` (73) | 207c year, section 5 | B1 (line 92), T5 |
| | `fund_view` (117) | key map for `revenue()` | no finding |
| `waterfall.py` | `NoHook` (33): `__init__`, `demand`, `after`, `floor` | hook protocol | B2 |
| | `cap_setting` (49) | 336c `fund-cap.md` | T3 |
| | `unit_setting` (57) | 320c | no finding |
| | `bound_setting` (65) | 349c | B4 (the direct path) |
| | `check` (75) | | T2 |
| | `regime` (89) | 339c | T4; precedence of the chained conditional is right |
| | `attach` (100) | | no finding |
| | `waterfall_fund` (109), steps 1 to 7, `replace` and `refill` | spec year, steps 1 to 7 | B1, B4, C2, C3, C5, C6, T1; steps 1 to 6 and the cap, backstop and cover-floor ordering match the spec (a check: the backstop claim `GD` is repaid from the surplus before `fund_cap` can release, so `fund_cap` cannot release what the claim needs) |
| | `waterfall_view` (259) | | C5 |
| `levy.py` | `setting` (28) | corporate-levy spec | B3 |
| | `tranche` (47) | 293c formulas (net, credit, gross) | no finding |
| | `lines` (59) | gross, credit, net; compound market cap; phase | T8; phase t = 1 gives 1/P as the doc says |
| | `net` (78) | | T7 |

## 6. Not found
The 339c capped regime's invariant (paid + deferred + lost = claims, `levy` and `share` forms), the backstop repayment order, the 313c cover floor ahead of the cap release, the S-only accounting of step 1 and the cost grant of step 3 (`cooperates` false: grant 0 and the claim everything unmet) match their specs line by line. I did not run the tests, a study, or any check beyond `check_agent_docs.py`.
