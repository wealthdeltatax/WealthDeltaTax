# 436c S1: the inventory and the grid (read only)

No model change, no default moved. Rules are shown side by side; none is chosen.

## Early check (done, 1,000 paths, seed 20261118, proactive lag 1, lien at its default)
The uncapped cell reproduces 433c S4's lien-on base exactly (`results/433c-pension-lien-default/base-cells.csv`):

| cell | L at y100 % GDP | breach % | six | nine | never-nine % |
|---|---|---|---|---|---|
| a, x 10 | 1,786.29 (433c 1,786.29) | 0.7 (0.7) | 96 (96) | 234 (234) | 14.7 (14.7) |
| a, x 34 | 206.62 (206.62) | 0.0 (0.0) | 37 (37) | 218.5 (218.5) | 38.6 (38.6) |

431c's driver (500 paths, three seeds) reports the whole fund S + L: at 1,000 paths one seed gives 1,819.5 (x 10) and 235.8 (x 34) % GDP; its three-seed mean (`current`, a) is 1,647 and 215. The difference from 433c's L is S, not a model difference. 431c's "4 to 16 times GDP" is the mean over cells; cell by cell 2.0 to 32 (a x 34 about 2.2 to b x 10 about 28). Decision for S2: report S + L (the fund) and L.

## Levers and defaults (all off unless stated; `levers.json`)
| rule | levers | default | notes |
|---|---|---|---|
| cap, GDP form (391c) | `fund_cap_gdp` g > 0 | off | L above g x GDP is released at year end |
| cap, L* form (336c) | `fund_cap` c >= 1 | off | not legal with the council (`council_control` needs it off): not run |
| release | `cap_release` replace, replace_safe (361c), rebate | replace | `replace`: release buys extra cuts (an extra source of replacement); `replace_safe`: limited so L keeps its L* afterwards; `rebate`: back to payers, not relief. Reversal years skip the release |
| gate (431c) | `sustain_gate`, `gate_tolerance`, `gate_retention` m, `gate_years`, `gate_commitment` step/completion, `gate_return_pct` | off; when on: 1.00, 0.25, 5, step, 4.74 | step opens only if commitment <= tol x envelope; envelope uses a FIXED r |
| architecture | A: `ringfence`; B: + `promise_regime=backstop`, `repay_share`, `repay_rate_pct`; C: gate only | all off | 431c: nearly equal; S2 runs C as the one gated arm |
| 426c rule | `fund_size_rule`, `fund_size_confidence`, `fund_size_horizon`, `commit_share`, `commit_basis` | off; `commit_basis` required with the rule, no default | 431c's reference: 20, 1, 0.5, `as_built` |

## Which combinations are legal
- `fund_cap`, `fund_cap_gdp` and `fund_size_rule` are one cap: only one (`waterfall.cap_setting` raises). So 426c's rule cannot be combined with a GDP cap.
- Cap + gate: nothing in the code refuses it. The cap release is a cap_cut taken only where a step is started and not paused, and a gate-shut year counts as paused, so a shut year holds its release (to verify by a smoke cell in S2, not assumed).
- Council: only the GDP form of the cap is legal with the proactive council.
- The gate needs `gdp`; the repay levers need `promise_regime=backstop`.

## The fund-return axis
The fund's mean return shifts by R minus 4.74 (I-D1a), spread kept, households untouched (413c's mechanism, a wrapper on `waterfall_fund`). The gate's envelope reads `gate_return_pct`, so it is set equal to R in each cell (a fixed stated return, not the drawn one). Otherwise the gate would test against 4.74 while the fund earns 3.5 or 5.5. Axis label: empirical input / model assumption (range 3.41 to 6.07 in the register).

## The endowment identity as the model computes it
`endow = max(D - (M1a + M1b), 0) / max(median r - median g - 0.002, RG_MIN)` at a year, per cell, with D the replaced-revenue commitment and M1a + M1b the net WDT take (% GDP). 431c: 1.5 to 5.6 times GDP at year 100 (a x 10 about 2.3; b x 34 about 5.6; means over cells 2 to 6); the brief's 1.9 to 3.4 is the unreactive x 10 and x 34/70 range. At year 300 it is 0 in every `current` cell (receipts exceed D). Fund against asset base: base = 40 x GDP (413c, constant; z and growth not varied here).

## Combined-funding condition (report contract item 6): what the run can supply
T must come from the reconciled flow ledger. The fund record already holds per path and year: refund claims (`due`, `unpaid`, `carried_paid`), costs (`cost_paid`, `cost_due`), reserve additions (`dL_refund`, `dL_S`, `dL_plan`, `dC_plan`), backstop repayments (`gov_repaid`), replacement draws (`repl_paid`, `dL_repl`) and the receipts lines M1a, M1b, M1d. S2 will build T as (M1a + M1b) less reserve additions and costs, nothing twice, and state it. **Question 3 below.**

## The grid and its cost
Cells per setting: situations a, b x x 10, 34, 70 x fund return 3.5, 4.74, 5.5 x seeds 20261118, 20261125, 20261201 = 54, 1,000 paths, 300 years, no shock scenario.

| arm | settings |
|---|---|
| uncapped | 1 |
| cap `replace` 3, 5, 10; `replace_safe` 5 | 4 |
| gate: tolerance 1.00, 0.90, 0.75 x retention 0, 0.25, 0.5 x commitment step, completion | 18 |
| 426c rule (reference cell only) | 1 cell: a, x 34, 4.74, one seed (1 run) |
| cap + gate (one cell) | 1 setting at a, x 34, 4.74, three seeds (3 runs) |

23 settings x 54 = 1,242 runs + 4 = 1,246 runs. Measured here: a 1,000-path cell takes about 27 s and 1.7 GB peak (2-core box). 1,246 x 27 s = 9.3 core-hours. In 4 parts on 4-core, 16 GB runners (4 workers, about 7 GB each part): about 80 runs a worker, 35 to 45 min a part, plus the dry job. Within the 350-minute timeout with wide margin; a retention x tolerance subset could be dropped if the guru wants it cheaper.

## Questions for the guru (S2 waits on these)
1. **Cap with gate cell**: which cap and gate setting? Proposal: cap 5 x GDP, gate tol 1.00, m 0.25, step, a x 34, return 4.74.
2. **Shocks**: the brief lists none, so no-shock cells only (the 14-scenario crash set is not run). Confirm.
3. **T for the combined-funding condition**: proposal T = M1a + M1b (net WDT after refunds) less reserve additions and operating cost, with p = r - g (constant share of GDP) reported, and p = r as a second line. Confirm or specify.
4. **Gate arm**: run C (gate only) as the single gated arm, A and B left to 431c. Confirm.
5. **Fund**: report S + L as the fund and L alongside (433c's figure is L). Confirm.

Stopping here for approval before S2.
