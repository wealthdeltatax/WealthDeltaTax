# 479c S1: the council's wiring

Code read at `main` 9ae686c. Nothing was run and nothing under `model/` changed. Paths are under `model/model_v3/`.
Short names: `council` = `core/council.py`, `repl` = `core/replacement.py`, `wf` = `core/waterfall.py`, `thr` = `core/threshold.py`, `arch` = `core/architecture.py`.
Status: **on** = in the run 10/11 council arm C; **off** = in code, off by default; **part** = partly there; **none** = missing.

## Diagram

Solid line: in arm C (or recorded in every run). Dashed line: in code, off by default. The one missing link is labelled `MISSING`.

```mermaid
flowchart LR
  subgraph World["exogenous or set per cell"]
    W["returns, GDP growth, windows, asset and route mix, verification, x, lag"]
  end
  subgraph State["model state"]
    Y["receipts and refunds"]
    F["S and L"]
    P["retired shares phi, so D"]
    K["cash after refunds and cost"]
  end
  subgraph Rules["rules"]
    R["runway council (364c)"]
    TR["threshold and rate ladders (386c, 399c)"]
    G["sustain gate (431c, 456c)"]
    TU["levy top-up (412c)"]
    C["fund caps and size rules"]
    N["tier and breach monitor"]
  end
  W --> Y --> F
  Y --> K
  K -- cash --> R
  F -- L --> R
  P -- D --> R
  R -- "pace f times x: cut, hold, reinstate" --> P
  R -. runway .-> TR
  TR -. "W_min, rate multiplier" .-> Y
  P -.-> G
  F -.-> G
  G -. "block a step, reinstate" .-> P
  F -. shortfall .-> TU
  TU -. "levy rates" .-> Y
  F -.-> C
  C -. "release L into extra cuts or rebate" .-> P
  F -- "S empty, refund unpaid" --> N
  N -. "MISSING: no reaction" .-> R
```

## Signals: what a rule reads

| signal | read by the pace council | read by another rule | status and code |
|---|---|---|---|
| cash after refunds and cost | yes, mean of k = 3 years | no | on: `wf:245-246`, `council:105-111` |
| long reserve L | yes, in the runway | gate, caps, pause, ladders (via runway) | on: `council:112` |
| short reserve S | **no** (passed in, not read) | fill rule; 313c floor; cap gate | on for the fill only: `repl:188-192`, `repl:277`, `repl:370-373` |
| D, revenue already retired | yes | gate, top-up, caps | on: `repl:192` |
| receipts | only through cash | gate (5-year net), gap cap (k years), size rule | part: `wf:250`, `core/fund_gap.py:59`, `core/fund_size.py:72` |
| fund against its target | **no** (runway is a ratio to the gap, not to a target) | phase two of 409c (L >= cover x D); caps and size rules | off: `council:131-133` |
| completion pace (shares retired, years) | **no** | sequential phase opening; ladders wait for `started`; late cap (`nine`) | part: `repl:146-147`, `thr:111`, `core/fund_gap.py:74-77` |
| realised refund shortfall (tiers) | **no** | the levy top-up reads last year's unraised + unpaid + borrowed | off: `core/levy.py:147-150` |
| realised replacement shortfall | **no** | gate (D over envelope for years); top-up | off: `repl:228`, `repl:199` |
| returns | **no** | gap cap (trailing); size rule, ring-fence (whole run) | off: `core/fund_gap.py:34-42` |

## Actions: rule to state

| action | who sets it | what it moves | when and on what signal | status and code |
|---|---|---|---|---|
| pace, pause, reversal | **council**: f in {-1, -.5, 0, .5, 1} | planned step f x; f < 0 reinstates pro rata up to abs(f) x | yearly, same year; runway lagged `lag` years, bands 10 and 30 years | on: `council:70-74,115-128`; `repl:214-216,194-205` |
| cap on the pace, x | set per cell | the largest step | fixed | on: `repl:213` |
| threshold W_min | threshold ladder (second instrument) | payer base and receipts | level of year t reads runway up to t-1 | off: `thr:99-123`; `runner/runner.py:325-364` |
| rate multiplier | rate ladder (third instrument), default only rises | receipts | as the threshold | off: `thr:149-161`; `runner/runner.py:325-364` |
| schedule tau_m, k, tau_0, end threshold | set per cell | receipts | fixed | on: `levers.json` `axes` |
| corporate levy lines | set per cell | M1b into the fund | fixed; optional ramp or coupling to retirement | on (tranche in run 10/11): `core/levy.py:30-52` |
| tau_h, tau_f top-up | council-style rule | M1b | a step up after a shortfall, back after quiet years | off: `core/levy.py:71-91` |
| reserve targets s, n, p, unit A | set per cell | S*, L*, the pause at p L* | fixed | on: `wf:181-183,254`; `repl:279` |
| fund target and release | one rule per cell (four forms) | L above the ceiling buys extra cuts or is rebated | end of year; skipped in a reversal year | off: `repl:362-386`; `wf:62-76` |
| approach to the target | set per cell (409c phase two) | caps f once L >= cover x D or from a year | yearly | off: `council:131-133` |
| step gate | gate rule | blocks a step; reinstates after `years` over the envelope | yearly | off: `arch:92-98` (`open_gate`), `repl:224-228,281-282,198-199` |
| retired tax order, indexation, rho | set per cell | which tax is cut; how far | fixed | on: `repl:88-95,159-182`; `thr:40-45` |

## The year, in order

Return on S and L (`wf:209`), refunds from S then L (`wf:217-220`), receipts (`wf:225`), running cost (`wf:228-233`), S restored (`wf:236-243`), **council reads cash and L** (`wf:245-246`), gate (`wf:248-253`), reinstatement and planned step (`wf:251`, `repl:207-222`), replacement paid and L refilled (`wf:258-280`), cuts (`wf:285`), cap release (`wf:311`), events flagged (`wf:320-325`).

## The brief's starting claims, checked

| claim | verdict |
|---|---|
| pace and lag are wired | **holds**. Default lag is 0 (`council:17`); run 10/11 arm C used 1 |
| reserve targets as the pace lever (320c) are wired | **wired as settings, not as a lever that works**: 320c found no setting of n, p, s or A moves the pace (no step ever pauses), and no rule changes them during a run |
| threshold as a second control (386c) is wired | **holds**, off by default. 386c: alone it makes the failure worse; it adds nothing beside pace. 399c adds a rate control, also off, with the same reading |
| fund cap is off; the gap-following version fails (450c) | **holds** (450c: breach 100% at every margin; `replace_safe` 71% by year 300) |
| corporate levy: constant, no off value, no council control | **partly wrong**. No off value: holds (`core/levy.py:43-44`). But `levy_top_up` (412c) is a reactive rule on tau_h and tau_f (`core/levy.py:71-91`), and `with_retirement` (411c) couples the levy to the retired share. Both off |
| a negative step reinstates pro rata | **holds** (`repl:194-205`) |
| whether tier 1 is recorded apart from tier 2 is not known | **it is recorded** (`wf:320-321`); no run 10/11 cell exports tier 1. See `gaps.md` |

## Five things the wiring shows

1. **Fund returns do not speed retirement past x.** With the council on, the extra cut is forced off (`repl:83-84`), surplus stays in L (`core/revenue.py:539`), and the runway saturates at 30 years (`council:73`). Returns pay D through L; above that the fund only grows. A release form (`fund_cap_gdp`, size rule, gap cap) is the one path back to faster cuts, and all are off.
2. **The council has no target.** Nothing tells it what size the fund should reach, except phase two of 409c.
3. **The council never looks at S or at a shortfall.** It reacts to the runway only, so a tier-1 year changes nothing.
4. **Some switches see the future**, against the author's rule 2: the size rule's stress and r - g (`core/fund_size.py:34-49`), the ring-fence that uses it (`arch:63`), the runway gate's whole-run median growth (`arch:66-67`; the 456c break-even envelope is causal), and `promise_k` above 1 (`repl:106-111`). The pace council, the ladders, the gap cap and the top-up read only the past and present.
5. **Lag 1 to 3 gives a free start.** Before year `lag`, the runway read is the cap of 200 years, so the level is the top (`council:115`). Cuts wait for the fill, so this matters only if the reserves fill within `lag` years. With lag 0 the council reads the same year's cash and L.
