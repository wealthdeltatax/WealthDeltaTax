# 288c pre-release audit (guru, started 2026-12-10)

Group 1 of the plan (read-only, no author input), against main after 350c merged. Verdict so far: **no-go for dispatch; S1 has to be built first.** S0's driver predates every ruling since 2026-12-08. Sources: `results/292c-headline/run.py`, `layout.md`, `model/model_v3/levers.json` (66 keys), `model-specs/lever-register.md`, `hand-picked-point-draft.md`, the 356c and 350c drivers and reports, OpenAI notes OA-20261210-05 and -06 (recorded, not rulings).

## Findings

1. **The corporate levy differs in each of the three pieces the headline rests on.** The point draft says a tranche levy, net 1% of GDP, N 3/2/1 beside the constant 2.82%; the S0 driver's base is tranche N1; the 350c fund study ran tranche N3 (net 3% of GDP); the 356c pace map ran the constant 2.82%. The map's x values (political failure by x) therefore do not carry to a tranche N1 point, and the fund proposal was not tested at N1. Author or guru ruling needed: the levy at the point and the x grid under it (293c solved x per K, so the map may need a re-run at the chosen levy, or the headline runs at the constant 2.82% as the map did).
2. **`pace_carry`:** the draft says off with one extra row on; 350c ran it on. 356c's setting line does not say. Confirm what the map used before reading it against the point.
3. **S0 base is stale against the rulings.** `BASE` has no `line_anchor` (external), no `line_growth` (cohort), no `promise_regime` (backstop, unlimited), no fund sizing (S on A2 at s 6, the 350c proposal), no `l_bound`, no `incidence_scope` (nine). The skipped-cell list (`NOT_WIRED`) still names `line_growth`, `promise_regime`, the tau_m / k_ln / tau_0 schedule levers, `o`, the route shares, the GDP draw history, and n, p, s.
4. **Lever coverage, mechanical.** Of 66 keys in `levers.json`, the driver names `axes`, `pace_carry`, `promise_cover`, `fund_cap`, `promise_regime`, the ten effect keys, `incidence`, `line_growth`. Not named by the driver and needed at or beside the point: `line_anchor`, `line_anchor_pct`, `incidence_scope`, `promise_ceiling`, `l_bound`, `cap_release`, `reserve_unit_gdp`, `levy_phase`, `levy_phase_years`, `corporate_levy`, `fund_cost` and `gov_*` (set through `GOV_POINT`, not by key), `horizon_years`, `threshold_path`, `retirement_order`, `retirement_pace`. `schedule_family` and `threshold_basis` have no reader (344c). The register names the effects E1 to S1d, not by key, so the key check cannot read it (a naming gap, not a missing row).
5. **x is not an axis.** The 350c ruling (x swept: 5, 10, 20, 30 at least) needs the fan, ribbons and cube to carry x and the point to carry a labelled reference x or the same few. The S0 `xm` sweep is a multiple of the council's old x.
6. **Output contract is not complete.** `layout.md` still lists stubs: per-path completion shares (row 1), the net effective rate by wealth band and at the ruled point and the credited levy (row 2), the current-GDP base and the average person's taxes (row 4). M17 transition burden and the borrowing series (share of paths, peak year, total, peak outstanding claim, P10 / median / P90 / worst, against the 3.5% GDP debt interest and D) are not in `headline.json`. 288c's brief already lists the borrowing outputs; nothing carries them yet.
7. **Written-down limits to carry into the report** (OA-06, accepted for now): one-seed point against three-seed sweeps; M5 and M8 in-life only; income by wealth an approximation (I-D9); the bloc and `maj50` as proxies; transition burden shown beside the end state.

## Not yet audited
Flow reconciliation (levy, refunds, returns, costs, grants, borrowing, reserve, closing stocks) and the corporate levy sign-off need a run: they become acceptance tests of S1's dry run (below). The byte-identity, tripwire and test state on the exact commit to be run is read at release.

## What S1 must contain (for agent 5, after the author rules on 1 and 2)
- Point and sweep config from the rulings: levy and `pace_carry` as ruled; `line_anchor external`, `line_growth cohort`, `promise_regime backstop` unlimited, `incidence_scope nine` where the nine are in view, the fund sizing as ruled; every remaining unwired lever either wired or written as a skipped cell with a reason and an entry in the ledger.
- x as an axis and a labelled reference x.
- The borrowing series and M17 in point, fan, ribbons and cube; the stubs of `layout.md` either filled or kept labelled.
- `point_record.json`: value, class (sourced, judgement, choice, zero) and source for every coordinate, reconciling with the draft and the register.
- Dry-run acceptance: a per-year flow identity (receipts, refunds, returns, costs, grants, borrowing, reserve release, closing stocks tie), the second point through the writer, read-back of every file, and the dry run equal to a direct run.
- Run plan: the budget re-estimated with x swept, job split, one `[run]`.

## Rulings (author, 2026-12-10)
1. Levy: tranche, N 1, 2, 3 swept, constant 2.82% a comparator; x swept; reference settings labelled, none chosen. Brief 359c maps x by N and checks the fund proposal at N1 and N2; 288c Needs it.
2. Fund: the guru takes A2 s 6, cap off (evidence), labelled a choice; the cap stays a swept row.
3. Year-300 wealth/GDP: a labelled mechanical extrapolation past about year 100; mean reversion later as a swept lever, if wanted (author follows the guru, 2026-12-10).
4. Death: the with-death reading goes into S1 (M5d, second line on O5 and O8).

## Rulings that were wanted (one question to the author)
1. The corporate levy at the point (and so whether the x map must be re-run).
2. The fund setting (A2 s 6, cap off, L unbounded) and cap on or off.
3. The year-300 wealth/GDP path in (b): labelled extrapolation or mean reversion.
4. In-life-only M5 and M8 for the first run.
5. The reference x for the point (or the point at the same x values).

## Further rulings (author, 2026-12-11)
- Scope: the x by N grid gives the headline outcomes in full; lever ribbons run around the labelled reference, x and N their own ribbons. Wire `o` and s; other unwired levers wired from stored solves if cheap, else labelled skipped cells with a ledger row.
- Added to S1: a tested return route for the outputs (artifact host blocked), the `fund_cap` `replace` verdict (brief 360c, agent 4), x and N on the headline pages, ledger rows in the run metadata.
