# 266: Does the order of retirement matter for growth and for the boundary? (break-even test now, with 261c later)

- **Status:** done; retired 2026-12-05 (PR 59; at equal pound pace the order does not matter; one at a time, ascending by receipts is best, 0.5 to 3.8 boundary points ahead; break-even growth 0.27 to over 1.0 pp, 14 to 50 times 261c range)
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 246c, 255c; read 261c (the efficiency table) if it exists
- **Read:** `model/model_v3/levers.json` (`retirement_order: ascending_by_receipts`); `model-specs/swf-redesign.md` section 6 (the nine taxes, phi_k, the steps); `results/phase-two/report.md`; `results/efficiency/` if 261c has landed

## Hypothesis
The model retires the six in ascending order of receipts. Retiring the most distortionary taxes first buys more efficiency per pound of demand D, and a growth gain of even a few tenths of a point could move the boundary more than any rate setting. 261c will size the efficiency; this brief does the model side and the break-even, so it can start now.

## Design
Corrected inputs (255c, 1.1% and 2.1%), household arm, 200 paths. Retirement orders for the six phase-one taxes: ascending by receipts (today), descending, and three fixed orders chosen from the tax bases' own features (property taxes first, business taxes first, transaction taxes first); the order within phase two as well (VAT, NICs, income tax and the reverse). For each: the D path (% of GDP by year), the boundary, the success curve, delivered replacement. **Break-even growth:** for each order other than today's, the extra growth (percentage points a year, added as the 237c all-class gain for the years after each tax is retired, in proportion to the share retired) that it needs to give the same boundary as the ascending order, and what growth effect 261c's literature range implies for it (if 261c exists; otherwise leave the column empty and say so). Say which order has the best D profile, and which needs the smallest growth effect to beat the others. Headline summaries are reported as **p10, median, mean and p90** over paths (the author, 2026-12-04), with the share of paths where a measure is never reached beside them.
**Falsify:** if the order changes the boundary by less than its interval and the break-even growth is above any plausible effect, say the order does not matter at this level and stop.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/retirement-order/` (driver, report, csv, workflows). Nothing under `model/` unless the order cannot be set by driver; then a default-off option with a test.

## Acceptance criteria
- Five orders for phase one (and the phase-two orders) with D path, boundary and delivered replacement.
- The break-even growth table; the 261c column filled if 261c has landed.
- A plain verdict: does the order matter.

## Out of scope
The efficiency literature (261c); the nine-tax time (260c).

## Report back
Change report as in `AGENTS.md`.

## Implementation notes

### Progress block (2026-12-05)
- **State:** driver and tables built and tested; study run 47488855154 green and read (run 47491787892); `report.md` written; change report below.
- **Finding that shaped the design (read from code, not from the lever):** `levers.json` `retirement_order: ascending_by_receipts` is read by no code. The replacement rule steps every eligible tax by m_k x of its own receipts at once ("equal percentage", the six first, then phase two at m 0.1). "Smallest first, one tax at a time" is the M1e comparator, not built in the rule. So `ro.py` runs: `par` (the model's rule); `S-<order>` one tax at a time at a fixed share step x (asc, desc, prop, bus, trans; the reading of the lever); `M-<order>` the same pounds as `par` handed to the taxes in the order; `M2-` and `S2-` the two phase-two orders.
- **Done:** `results/retirement-order/ro.py`, `tables.py`, `.github/workflows/retirement-order.yml`. Checks: `M-<order>` equals `par` (largest difference in D 2.7e-15 % of GDP, 0 paths with a different success) and `par` with an empty rule equals the unchanged council (0 differing fields). Growth patch (an all-class gain of gamma times the receipts-weighted share of the six retired, two passes): at gamma 0.5 the 237c growth measure rises 0.35 pp for code 1. A trial (code 1, a reduced grid, 112 runs) took 275 s on 2 cores; the full study goes to Actions.
- **Trial reading (code 1, 200 paths, not the result):** at equal pound pace the order cannot matter (matched = par). One at a time at a fixed share step it does: ascending boundary x 14.6 against descending 11.1 (gap -3.5, interval -4.1 to -2.9), and `par` reaches the 75% line with the six done in 31.5 years against 41 for ascending.
- **Next (done):** read the run (`retirement-order-read.yml` with the run id), write `report.md` (five orders and phase-two orders: D path, boundary with intervals, delivered replacement; the break-even growth table; the 261c column from its range, -0.004 to +0.02 pp a year for all six; a verdict), then the change report and the merge.
- **Resume:** `git checkout brief/266-retirement-order`; the artifact name is `retirement-order-results`.
- **Runs:** retirement-order study (266c), run id 47488855154, started 2026-12-05, green, read. `standard-checks` on the pull request: started by itself, not read.

### Change report
```
Change report
- Task: 266c, does the order of retirement matter for growth and for the boundary
- Files changed: results/retirement-order/ro.py (driver: orders, pound-matched family, growth patch, six-only switch), tables.py (tables, break-even), report.md, tables.md, table_all.csv, boundary.csv, breakeven.csv, success_curves.csv, six-only/ (like-for-like check, phase two off), .github/workflows/retirement-order.yml and retirement-order-read.yml, this brief, project/lane-plan.html (regenerated), friction-log.md, brief-suggestions.md
- What is different now: the model has no retirement-order rule (the lever is dead); its rule is parallel equal percentage. At equal pound pace order cannot matter (identical D, success, boundary; 0 paths differ). One tax at a time at a fixed share step, order matters through the D profile: ascending best, descending and business-first worst, boundary gaps 0.5 to 3.8 x points, all intervals exclude zero. Break-even growth to match ascending is 0.27 to above 1.0 pp a year, 14 to over 50 times the 261c upper bound (+0.02), so growth cannot overturn the ranking.
- New or changed interfaces: none (nothing under model/ touched); ro.py flags --codes, --xs-par, --xs-seq, --gammas, --only-six, --no-big, --quick
- Acceptance criteria: five phase-one orders and the phase-two orders with D path, boundary and delivered replacement: met. Break-even table with the 261c column: met (261c gives no per-tax figures, so the column is the whole-six range). Plain verdict: met (no at equal pace; yes via D profile one at a time). Falsify clause: holds for equal pace, not for one at a time.
- Deviations from the brief: "ascending by receipts (today)" is not what the model runs; tested as par plus one-at-a-time families. The property, business and transaction orders are my groupings (lists in ro.py).
- Risks / follow-ups: S-vs-par comparison with phase two on is pace-confounded (six-only check is the like-for-like one); one-at-a-time with phase two at par pace not run; 200 paths and a 5-point x grid make break-even coarse; no per-tax growth effects; incidence and base fall after a cut not modelled.
- Instruction friction: entries added (lane-plan outside Touches, 4th time; stall.py double-load of ct)
- Verification: study run 47488855154 green, read; six-only rerun locally 108 s; neutral checks pass; python -I project/tools/check_agent_docs.py and build_lane_plan.py --check run before commit; PR 59 standard-checks started, not read.
- Overview sections likely needing an update: replacement rule / retirement order lever (dead label), phase-two and boundary sections
- Commit / branch: see PR 59, brief/266-retirement-order. Not merged: diff includes project/lane-plan.html outside Touches; needs the author's "merge it".
```
