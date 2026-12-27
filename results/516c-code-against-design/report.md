# 516c: does the code match WDT.md?

`project/WDT.md` sections 2 to 9 against `main` at 1d53557 (511c merged), with 508c's new-area arm on (levers as in 508c's S1 plan, branch `code/508-new-design`). Reading and hand cases; no study run, no model change. Short names: K = `model/model_v3/core/kernel.py`, R = `core/revenue.py`, A = `runner/arm.py`, W = `core/waterfall.py`, U = `core/units.py`, Win = `core/window.py`, S = `runner/switches.py`. H1 to H6 are the hand cases at the end.

## What matters for 508c

Ordered by how much it can change what 508c reports. No size is measured here.

| # | Finding | Kind | 508c should |
|---|---|---|---|
| 1 | **The 20% auction cell changes nothing, under `reset` and under `annual`.** With no declaration lever every Route D holder declares the true value, so a higher hazard corrects nothing (H4: 5% and 20% give the same tax and refunds to the penny). The plan's proposed `annual` pair would be two identical cells. 506c's auction result used declared values. `declaration` cannot be stepped, and `fund_units` needs the stepped walk. | modelling practicality | Drop the cell, or run a separate pair with `declaration` on, `route_d_timing annual`, `fund_units off`. **Guru or author to choose.** |
| 2 | **No refund to the giver at death** (3.2). The heir is taxed from zero; the holder's cap envelopes are wiped and nothing is returned for the fall (`K.step_death`). Gifts in life are refunded (`top_gift`). If WDT means estates too, net receipts in every arm are too high. | unresolved: WDT 3.2 and the 2026-11-18 "envelope resets at death" ruling read differently | **Wait for the author's reading** (question 1). If no estate refund is meant, run as is. |
| 3 | **Windowed scenarios do not follow 4.6 or 3.7.** Under `reset` timing a Route D reset bill sits in the year's payment, so the window delays it (WDT: due at once). Unit refunds move no value, so they are never delayed while cash taxes are. `Win`'s docstring still says Route D is not windowed. | fault (reset bills); practicality (unit refunds) | Label the W1 to W5 rows of the new arms. A fix is a model change. |
| 4 | **"Half of units held" is coded as half of each bill** (`bill_share`, `K.assess`). H1: a bill of 0.35 with 0.21 of units held pays 0.175 in units; the brief's words give 0.105. | brief and code differ; code follows WDT 7.3 either way | Keep `bill_share 0.5` and call it "half of each bill" (extremes: none, all of the bill). |
| 5 | **Units are missing from the walk's wealth** (7.6). Tax, refunds and the floor count them; `payers`, `entries`, `exits`, `fall_through`, `wbase` and `wtau` do not (`W0` in both walks of R). | fault, open since 511c | Do not compare those columns between the control and the new arms. Receipts and fund figures are unaffected. |
| 6 | **Under `endpoint` the floor and falls below it differ.** An ordinary bill is not capped at the threshold (H2: 151,000 received against 150,000: bill 6,078, net worth 144,922). A fall to below the threshold gets no refund (H3: 0 against 113,000 under area). The 5.4 floor is the tax on the gain over the start, not F(now) - F(start). | follows from the end-point rule; the first is a fault against 3.6 | Say so beside the new-endpoint arm. Area is unaffected. |
| 7 | **With `soft5` resets and `death_waiver any` there is almost no death auction.** Only the death phase that dies in year 3, before the first reset, is auctioned (H6). This is 4.8 as written, met by the input. | input choice | Say so; the `death` and `fall` extremes are the cells that test it. |
| 8 | **The S reserve is 6 A only through the study driver.** The register has `I-D8f` = 3; `results/292c-headline/run.py` sets 6. | matches, fragile | Keep 488c's import chain and print `reserve_s`. |
| 9 | **The "refunds today" one-lever cell moves more than one thing**: the 5.4 floor and the lower-of cap exist only on the unit path (`K.assess`, `S.settlement`), and the loan goes too. | label | Say what moves in that cell. |
| 10 | **A Route B lien is not reduced by refunds on other routes** (5.1; H5: lien 1.05 unchanged while 0.53 is paid out in cash). | fault | Touches only the all-`lien` extreme; label it. |

Nothing here needs a fix before the core cells run, if question 1 is answered "no estate refund" and findings 1, 3, 4, 5 and 10 are labelled. That is this report's view; 508c's brief says a fault found must be fixed or ruled.

## Point by point

Verdicts: **matches**, **differs**, **not built** (a rule the model could carry but does not), **not modelled** (outside what the model represents).

### 2. Principles
| Point | Verdict | Evidence; kind of difference |
|---|---|---|
| 2.1 mechanical, no intent | matches | `K.assess` reads values only. |
| 2.2 previous record and current submission; no past rates | matches (calculation); not modelled (encryption, custody) | `K.rebase` keeps the last values `Wp`, `penp`, `Up`; the rate is read on this year's values. The 5.3 and 5.4 envelopes keep amounts, not rates. Practicality. |
| 2.3 no winning way to declare | not modelled in the population | Everyone declares true (`declaration off`); tested by hand in 506c and 512c, not by this arm. |
| 2.4 judged against today's system | matches | Comparators on the same account (`A.system`). |
| 2.5 units give a stake | not modelled | No behaviour. |
| 2.6 detection cost and strategy | not modelled | No detection cost, no disclosure body. |
| 2.7 asset rich, cash poor | matches | What cash cannot pay is a lien, not a default (`A._pay`, `A.carry`). |

### 3. Base, threshold, rate, windows
| Point | Verdict | Evidence; kind |
|---|---|---|
| 3.1 change in net worth; debts reduce; payments left out | matches | Debt inside the classes; liens netted (`K.assess`, `A.pre`); basis reset after settlement (`K.rebase`). Note: in the threshold and payer records units are left out (finding 5). |
| 3.2 gifts and inheritance | differs | Heir taxed from zero (`K.step_death`): matches. No refund to the deceased (finding 2). One heir per line, no splitting or spouses: practicality. |
| 3.3 entry 4%, ceiling open | matches | `levers.json` axes: `tau_0` 0.04, `tau_m` 0.5, 0.7, 0.9. |
| 3.4 area or end-point | matches (both built) | `K.area_tax`, `schedule.area_function`. |
| 3.5 threshold half the median house price | matches | 150,000 (`I-D4b`), indexed by GDP per head, not house prices (practicality); the studies' calendar starts at 67 times it (`484c engine.design_levers`). |
| 3.6 nothing takes net worth below it | matches under area; differs under end-point | Area: the bill is at most F(now), below now less threshold. Deferred and forced settlements are floored (`K._floored`, `A.settle`). End-point: finding 6, fault. |
| 3.7 one window per household | differs | `Win` moves cash only; windows are dealt to lines by share; finding 3. Practicality. Off in the arm except in windowed scenarios. |
| 3.8 leaving the country | not modelled | Only the migration effect lever on receipts. |
| 3.9 trusts and charities | not modelled | No entity. |

### 4. Valuation, routes, payment
| Point | Verdict | Evidence; kind |
|---|---|---|
| 4.1 four routes | matches | `K.ROUTES`; opening mix 50, 25, 8, 17 (`I-D13a` to `d`). |
| 4.2 change route at any window | not built | A line's mix is fixed for the run. Practicality. |
| 4.3 Route A in cash | matches | `K._route_tax`. |
| 4.4 Route B choices | differs | `sale` or `lien` (and `income`) by lever for everyone; no private or state borrowing, no move to D. Practicality. |
| 4.5 Route C in shares; auction, part sale | matches (shares); not built (auction) | `K._route_tax`; `verify_C` is a check rate that changes nothing when values are true. |
| 4.6 Route D basis; realisations | differs | Reset and death are built (`K.declare`, `K._reset_mask`); no sale or auction-and-keep event; a reset is a calendar rule for all lines. Practicality. Windowed: finding 3. |
| 4.7 corrective auction only raises | differs | Under `reset` no auction acts at all (`K.declare`). Under `annual` it moves the value either way, so a downward correction refunds (H4: 0.179). Fault, latent: no 508c cell declares high. |
| 4.8 death auction; grace reset avoids it | matches | `K._waived`, `K.step_death`; finding 7. |
| 4.9 pensions in base; unpaid tax a lien | matches | `A.carry`, `core/pension_lien.py`. |
| 4.10 state liquidity facility | not modelled | |
| 4.11 valuation profession | not modelled | |

### 5. Refunds
| Point | Verdict | Evidence; kind |
|---|---|---|
| 5.1 refunded within cap, floor, route; liens first | differs | Cap and floor: `K._room`. Pension lien paid first (`A._pay`, `A._unit_lien`); Route B and forced D liens only by their own route's share (`K._route_tax`): finding 10. Fault. End-point falls below the threshold: finding 6. |
| 5.2 who chooses cash or units; no price, cash | matches | `K._refund_cash` (`chooses`, `share`), `K._route_tax`. The choice is one input share. D "after a sale" has no event. |
| 5.3 cap; unsold shares at the lower value | matches | `refund_cap_shares lower`, `K._share_cut`; shares never sold in the arm; the asset value is the path's return (practicality). The cap restarts at death. |
| 5.4 floor F(now + paid) - F(start) | matches under area, units path | `K.assess` (`keep`); `start` is the lowest of net worth plus tax paid and not refunded (499c), which WDT calls the earlier low. Only with `refund_form units`. |

### 6. The fund
| Point | Verdict | Evidence; kind |
|---|---|---|
| 6.1 S for refunds, L invested, tops S, pays retired taxes | matches | `W.waterfall_fund` steps 1 to 6. L also pays a refund S cannot (flagged tier 1), which 6.1 does not say. |
| 6.2 S = 6 A | matches in the studies | `I-D8d` A2, `I-D8e` 5 years; s = 6 by driver (finding 8). |
| 6.3 loan 5% of GDP held back | matches | `U.Units`, `W` (`uc.owed`). Only with `fund_units`: none in the control. Annuity 20 years at 1.75% is 508c's choice. |
| 6.4 sells under its own mandate; hot market | not modelled | The fund earns the market return; received shares are never sold for the cap. |
| 6.5 growth not the goal | matches | Surplus above the target is released. |

### 7. Fund units
| Point | Verdict | Evidence; kind |
|---|---|---|
| 7.1 claim on L; price after return, before tax and refunds | matches | `U.strike`. |
| 7.2 fixed supply; issue by vote; state holds all at first | matches; vote not built | Supply 1; more than 1 outside is recorded as failure, not capped. |
| 7.3 pays WDT at once at the official price | matches | `K.assess`. The share of a bill paid so is an input (finding 4). Deferred lien settlements are not paid in units. |
| 7.4 vesting; cash from L only; waits | matches | `K.redeem`, `U.redeem`. |
| 7.5 market price | not modelled | 508c applies discounts afterwards. |
| 7.6 units count in net worth | differs | In the assessment and floor yes; not in the walk's records (finding 5). Fault. |
| 7.7 investment and refund; take-up matters | matches | Take-up is an input. |

### 8. The council
| Point | Verdict | Evidence; kind |
|---|---|---|
| 8.1 levers; fixed order | differs | Pace, threshold, rate, levy and release move (`core/council_policy.py`); reserve settings are fixed. Order is `parallel` by default. Which levers the constitution gives is open. |
| 8.2 cut as fast as the fund allows; 40 to 80 years | matches | Policy `fast`, target T2, band (40, 80) (`488c run.py`). |
| 8.3 pause, lower threshold, raise rate, raise levy, reinstate | matches | `core/council_policy.py`; the study cells turn on rate, threshold calendar and levy top-up (`486c run.policy_cell`). |
| 8.4 constitution of the council | not modelled | |

### 9. Replacing today's taxes
| Point | Verdict | Evidence; kind |
|---|---|---|
| 9.1 first six | matches | `levers.json` `pack_mappings.x2.lines` (stamp duties are two lines). |
| 9.2 then income tax, NI, VAT | matches | `core/replacement.py` phase two. |
| 9.3 shortfalls measured; no 300-year breach | matches | `W` `unmet`, `unpaid`; never-retired is a reported share. |
| 9.4 corporate levy | matches the description, still under development | `corporate_levy tranche` with credit and top-up in the study cells; default `constant`. |
| 9.5 pilot and launch | not modelled | The launch loss `I-D5a` only. |

## Section 12 of WDT.md (for the guru)
- "Route C auction ... a check rate stands in": the check changes nothing, because population lines declare true values. Say the same of Route D: no corrective auction under the new timing, none with effect under the old.
- "Windows": add that reset bills are delayed with the rest and unit refunds are not delayed.
- "Unit take-up": bills paid in units are a share of each bill.
- Missing rows: no refund to the giver at death; no route change (4.2); no borrowing or move to D for Route B (4.4); no sale or auction-and-keep for Route D (4.6); Route B and forced D liens not reduced by other refunds; units left out of payer records; the fund never sells shares (6.4).
- "Area rule, new refunds and cap ... off by default": also say the 5.4 floor exists only with unit refunds, and S = 6 A is a study setting (register 3).

## Author's rulings (2026-12-26, after the first report)
These replace finding 1's "Guru or author to choose", finding 2's "wait for the author's reading", and the sentence under the table that says nothing needs a fix before the core cells.

1. **3.2: the estate is refunded at death, within the cap.** Finding 2 and point 3.2 are therefore a **fault**: `K.step_death` returns nothing to the deceased. New-design runs need a model change first. The brief has to settle:
   - whether the heir is taxed on the refund as part of what is received (proposal: yes);
   - how the 5.4 floor, which 5.1 applies to every refund, reads at a death, where the giver's net worth ends at zero;
   - cash or units, by the route rules (5.2).
2. **The auction cell belongs with the declaration work, which may be tied into 508c, since new data is needed after the model changes.** What stops declared values running in the new design today:
   - `fund_units` needs the stepped walk, and `core/stepping.refusal` sends declaration to passes ("not tested");
   - under `reset` timing every reset declares the true value (`K.declare`), so only the opening Route D basis can be declared;
   - under `reset` timing no corrective auction acts (finding 1), and under `annual` it also lowers values (4.7).

   The guru decides the scope: which of these 508c needs, and whether it waits for them.

## Hand cases
Run with `PYTHONPATH=model` from the repo root (threshold 0.15m, entry 4%, ceiling 90%, `logistic_ln` k 1).

```python
import sys
import numpy as np
from model_v3.core import kernel as K, schedule as sc
W0 = 0.15  # threshold, GBP m
base = sc.rate_function(1.0, 0.04, 0.9, W0, 'logistic_ln')
area = sc.with_area(base, sc.area_function(1.0, 0.04, 0.9, W0, 'logistic_ln'), 0.9)
z = lambda n=1: np.zeros(n)

print('H1 bill in units: units worth 1.0, bill_share 0.5')
b = K.Book(1, {'A': 10.0}, refund_units=True, holders=dict(bill_share=0.5, vesting_years=0, redeem_share=0, crash_share=0, crash_return_pct=-10))
b.U[:] = b.Up[:] = 0.2
ops = K.step_year(b, area, 1.0, 0.05, 0.0)
L = dict(ops)['tax'].L
print('  bill', L, 'paid in units', b.u_paid, 'units left', b.U * b.price)

print('H2 floor, heir receives 0.151 (threshold 0.150)')
for name, fn in (('endpoint', base), ('area', area)):
    b = K.Book(1, {'A': 0.151}, floor=True); b.floor_w = W0; b.floor_now = W0
    fl = K.assess(b, fn, 1.0, None, {'A': z()})
    print(' ', name, 'bill', fl.L, 'room above threshold', 0.151 - W0, 'net worth after', K.net_worth(b))

print('H3 fall from 1.0 to 0.1 after paying')
for name, fn in (('endpoint', base), ('area', area)):
    b = K.Book(1, {'A': 1.0}); b.E_cash[:] = 0.5; b.R['A']['s'][:] = 1.0; b.R['A']['tot'][:] = 2.0
    ops = K.step_year(b, fn, 1.0, -0.9, 0.0)
    print(' ', name, 'assessed', dict(ops)['tax'].L)

print('H4 auction hazard with honest declaration (alpha_D = 1), annual Route D')
for lam in (0.05, 0.2):
    b = K.run_lines(area, np.array([0.3, -0.2, 0.1, 0.4]), {'A': 5.0, 'D': 5.0}, lam_D=lam)
    print('  lam_D', lam, 'paid', b.paid, 'refunded', b.refunded)
print('   alpha_D 1.3 (over-declared), lam_D 0.2: a correction downward')
b = K.Book(1, {'D': 5.0}, alpha0={'D': 1.3}); b.E_cash[:] = 1.0; b.R['D']['s'][:] = 1.0; b.R['D']['tot'][:] = 2.0
ops = K.step_year(b, area, 1.0, 0.0, 0.0, 1.0, 1.3, 0.0, 0.2)
print('   assessed', dict(ops)['tax'].L, 'refunded', b.refunded)

print('H5 lien mode: B lien outstanding, then A falls')
b = K.Book(1, {'A': 5.0, 'B': 5.0}, b_mode='lien')
K.step_year(b, area, 1.0, 0.3, 0.0)
lb = b.LB.copy()
b.R['A']['V'] *= 0.5
K.step_year(b, area, 1.0, 0.0, 0.0)
print('  lien before', lb, 'after', b.LB, 'cash refunded', b.refunded)

print('H6 soft5 + waiver any: share of 10 death phases auctioned at the first death')
b = K.Book(1, {'D': 1.0}, d_timing='reset', d_resets='soft5', death_waiver='any')
for i in range(10):
    die = int(np.ceil((i + 1) * 30 / 10))
    last = max([t for t in range(1, die + 1) if t % 5 == 0], default=None)
    print('  death year', die, 'last reset', last, 'waived', last is not None and die - last <= 5)
```
