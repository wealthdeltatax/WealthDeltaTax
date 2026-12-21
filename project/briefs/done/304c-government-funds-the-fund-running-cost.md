# 304: Government funds the fund's running cost; the fund claims it if government does not

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** the early-refund question at the end (guru default given)
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 213c, 219c (done)
- **Read:** `model/model_v3/core/waterfall.py` (step 3, `cost_unpaid`, `o`); `model-specs/swf-redesign.md` (the event table: "Refund or operating cost unpaid after S and L: fund failure"); `core/revenue.py` (where the waterfall is called; the net receipts line); `results/levy-baseline/` on branch `code/301-levy-baseline` if pushed (the split of failures by cause)

## Goal
Model the author's rule: the fund and government depend on each other. Government funds the fund's running cost, most of all in the early years. The fund pays it from its own profits only when government provides too little. If government does not cooperate, the fund takes the shortfall from government's receipts. An unpaid running cost is then a government transfer, recorded and reported, not a fund failure.

## Rule (author, 2026-12-07)
1. Each year the running cost is `o` basis points of fund assets (219c, unchanged).
2. **Government grant** `gov_cost_share` g in [0, 1] of the cost, with a phase `gov_cost_years` Y over which g applies in full and then falls to `gov_cost_floor` (default 0: the fund carries its own cost from its profits). Defaults for the sweep: g in {0, 0.5, 1}, Y in {0, 10, 20}.
3. The fund pays the rest of the cost from cash, then L (as today; S stays refunds only).
4. **Claim.** If cash and L cannot meet the rest, the fund claims the unmet cost from government's receipts that year (the net WDT take and the replaced taxes' lines). The claim is a transfer from government to the fund, not a fund failure. It is a line in the record: `gov_support` (grant plus claim, split) per year.
5. **Cooperation switch** `gov_cooperates` true (default for the new lever) or false: false means the grant is 0 and the fund claims everything it cannot meet. Both ends are to be shown.
6. Default of the lever: off (`waterfall` behaves as today, 0 differences). The lever is `fund_cost: own` (today), `government` (this rule).
7. The success vector gains a reliance line: government support as a share of the running cost, and as a share of the year's government net take, by decade, and the years of any claim. Fund failure then means refunds unpaid only, and the report gives both definitions side by side for the old and new rule.

## Stages
- S1: write the rule into `model-specs/swf-redesign.md` (the event table and step 3), then `waterfall.py`, the lever in `levers.json` and `lever_smoke.json`, the tests (`own` equals today, 0 differences; with g = 1 the cost never reaches L; claim equals the cost L could not meet; no unpaid cost under `government`). Push.
- S2: a study on the 268c council, both situations, grid g x Y x cooperation, 200 paths: fund failure both definitions, `gov_support` by decade, the claim's share. Dispatch with `[run]`. Push.
- S3: read it, report, change report, pull request.

## Touches
`model/model_v3/core/waterfall.py`, `core/revenue.py`, `runner/`, `model/model_v3/levers.json`, `lever_smoke.json`, `model-specs/swf-redesign.md`, `model-specs/metrics.md` (the reliance line), `tests/model/model_v3/test_waterfall.py`, `results/fund-cost-government/` (new), its workflow.

## Acceptance criteria
- `fund_cost: own` unchanged (0 differences, tripwire).
- Under `government`, `cost_unpaid` is 0 in every path and year; the claim and grant sum with the fund-paid part to the cost (checked by identity).
- The report shows the old and new fund failure in both situations, and the reliance line by decade.

## Out of scope
Refunds backed by government (below); how the grant is legislated; the council setting `o`; the corporate levy (301c); the phased threshold design (299c).

## Open question (guru default)
301c reports that most early failures at a full-breadth launch are refunds unpaid (22 to 23% of paths in (a), year 2), not running cost. This brief covers running cost only. A government backstop for early refunds is the author's earlier question (seed reserve, levy floor, Treasury backstop, early refund cap) and goes to 299c's seed-reserve row; do not add it here.

## Progress
- **Done (S1, 2026-12-07):** rule in `swf-redesign.md` (event table, step 3, failure share); `core/waterfall.py` (`gov` key of the waterfall cfg: grant = share x cost for the first Y years, floor after; claim = what cash and L cannot meet; records `cost_due`, `gov_grant`, `gov_claim`, event `gov_claim`; none of it with `own`, `cost - 0.0` bit for bit); `runner/fund_switches.py` (`cost(levers)`, `kw` and `label`), `runner/runner.py` (`Ctx.gov`, no new lines); `levers.json` (`fund_cost` own, `gov_cost_share` 1, `gov_cost_years` 10, `gov_cost_floor` 0, `gov_cooperates` true, note), tripwire hash re-pinned; `lever_smoke.json` (+2 entries, with a named grid point under the waterfall); tests in `test_waterfall.py` (+13) and `test_fund_switches.py` (+8); `metrics.md` P10 clause; budget rows (`fund_switches.py` 90 and 78 tests, totals 7,865 and 5,766).
- **Decisions:** the phase is a step (grant share g for years 1 to Y, floor after); the grant and the claim are recorded and not netted from M1 (the reliance line in the report is the measure); a claim is made on the fund's own-share cost only, so the claim never exceeds what cash and L could not meet. Lever defaults when `government` is chosen: g 1, Y 10, floor 0, cooperates true.
- **Done (S2):** `results/fund-cost-government/{run.py,tables.py}`, `.github/workflows/fund-cost-government.yml`. Two levies (constant 2.82% and tranche K 0, at their 301c early-check paces) x six rules (own, grant 0, g 0.5 and 1 x Y 10 and 20), both situations, 200 paths, seed 20261118. g 0 and Y 0 are the same rule (grant 0), as is gov_cooperates false. The `[run]` push starts it.
- **Next:** S3: read the run, report (old and new fund failure, the reliance line by decade), change report, pull request.

- **Run:** study run 47817158520 (brief 304c, commit 8adb9194, 200 paths), started, not read.

Change report
- Task: 304c, government funds the fund's running cost; the fund claims it if government does not
- Files changed: `model/model_v3/core/waterfall.py` (`gov` grant and claim, `cost_due`, `gov_grant`, `gov_claim`, event `gov_claim`); `model/model_v3/runner/fund_switches.py` (`cost`, `kw`, `label`); `runner/runner.py` (`Ctx.gov`, no new lines); `model/model_v3/levers.json` (`fund_cost`, `gov_cost_share`, `gov_cost_years`, `gov_cost_floor`, `gov_cooperates`, note); `project/restructure/move-tripwire-baseline.json` (levers hash); `model/model_v3/lever_smoke.json` (+2); `model-specs/swf-redesign.md`, `model-specs/metrics.md` (P10), `model-specs/architecture.md` (budget rows); `tests/model/model_v3/test_waterfall.py` (+13), `test_fund_switches.py` (+8); `results/fund-cost-government/{run.py,tables.py,tables.md,report.md}` and `.github/workflows/fund-cost-government.yml` (new).
- What is different now: `fund_cost: government` makes government grant a share of the running cost for Y years and claim the unmet rest; an unpaid running cost is then a recorded transfer, not a fund failure. `own` (default) is as before.
- New or changed interfaces: levers `fund_cost` and `gov_*`; waterfall records `cost_due`, `gov_grant`, `gov_claim`, `gov_claim_year/_n/_flag`; `waterfall` cfg key `gov`.
- Acceptance criteria: `own` unchanged: by construction; tripwire, legacy digest and smoke run in `standard-checks` on PR 91, started, not read (47817266580 at the time of reading). Under `government` `cost_unpaid` 0 in every path and year: met in all 20 government cases (run 47817158520); grant + claim + fund-paid = cost: met (largest gap 9.1e-13 £bn). Old and new fund failure in both situations and the reliance line by decade: met (report): tranche levy 39.5% to 11.5% (a), 13.5% to 1.0% (b); constant levy 0 either way.
- Deviations from the brief: the grid g x Y x cooperation is five government rules (g 0 or Y 0 or no cooperation are the same rule); two levies at one pace each; the neutral check for `own` is by construction and the standard-checks, not a comparison with a stored run of the same cases; the floor above 0 and the early refund backstop are not swept.
- Risks / follow-ups: the claim is late (median first claim year 73 to 83, up to 23.5% of paths in years 91 to 100), so a step grant that ends at Y 10 or 20 does not reach it; a floor above 0 is the next sweep. The grant and the claim are not netted from M1. 200 paths: one path is 0.5 points.
- Instruction friction: none.
- Verification: `check_agent_docs.py` pass; study run 47817158520 success, read; `standard-checks` on PR 91 started, not read; timing-check 47818662679 started, not read. Verdict: NEEDS THE AUTHOR only if standard-checks fails; otherwise the guru can merge when it is green (the brief names no author review).
- Overview sections likely needing an update: the waterfall section and the fund failure definition (P10).
- Commit / branch: `code/304-fund-running-cost`, PR 91.
