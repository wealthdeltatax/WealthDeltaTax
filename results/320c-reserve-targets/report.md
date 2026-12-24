# 320c: the reserve targets as the council's pace lever (report)

Study run 48303628815 (read), brief 320c, commit 3aff2f0f, 20 minutes, 720 jobs, 0 skipped. 268c council, situations a and b, 200 paths by three seeds (20261118, 20261125, 20261201), 300 years; 120 cells: n {0.5, 1, 2, 3, 5} x p {0.5, 0.75, 0.9, 1} x s {1, 3, 6} x A {receipts, tied to GDP}. Base n 3, p 0.75, s 3, A from the receipts. Tranche levy net 3% of GDP, corporate levy constant, `fund_cost: government` (lever defaults), `promise_cover` 2. Full tables: `tables.md`; one row per job: `runs.jsonl.gz`; setup and readings of the brief: `model-specs/reserve-targets.md`. A model result, not a claim about the real world; no default changed. Counts are of 600 paths (three seeds); medians are medians of the seeds' medians.

## The answer
**No setting of n, p, s or A moves the pace.** Over all 120 cells the six's median time is 38 to 42 years in a and 21 to 22 in b; the nine's 83 to 88 and 43 to 45. Years saved against the base never exceed 1 in either direction (`tables.md`, the ranking table: 0.0 for each factor). The ranking by years saved per unit or by the promise's cost therefore has nothing to rank on pace; what the factors change is the promise and the political failures (below).

## Why
- **No step ever pauses.** The share of started years paused is 0.0 in every one of the 720 jobs, so p (which only sets the pause at p L*) has no effect on anything: the four p columns are identical in every table.
- **L* is far below the fund.** The mean S + L is 425 to 1,252% of GDP over the cells; L* is at most 74% of GDP in a and 120% in b (n 5). The council's extra-cut case holds the surplus in the fund (E0), so the stock sits several times above L* (336c saw the same growth), and the pause test never reaches the targets.
- **Smaller targets are not faster.** n 0.5 and n 1 give the same medians as n 3; L* falls from 47 to 29% of GDP (a) and from 84 to 68 (b) and nothing else moves. So a smaller L* does not speed the replacement here. This holds because of the held surplus; with a cap on the fund (336c) or a different extra-cut case the targets could bind, which this study does not test.

## What the factors do change (promise and failures)
Base: a 17 paths with an unpaid refund and 146 with a political failure; b 4 and 127. No cell has an unpaid running cost.
| Factor | a: refund-fail paths | a: political failure | b: refund-fail paths | b: political failure |
|---|---|---|---|---|
| s = 1 | 72 | 172 | 11 | 142 |
| s = 3 (base) | 17 | 146 | 4 | 127 |
| s = 6 | 11 | 103 | 4 | 113 |
| n = 0.5 / 5 | 18 / 17 | 148 / 137 | 4 / 4 | 148 / 96 |
| A tied to GDP | 13 | 139 | 4 | 83 |
- **s** is the factor that matters for the promise: a short reserve of one A leaves four times as many paths with an unpaid refund in a (72 against 17) and nearly three times in b; six A cuts them to 11 and 4. Over the full grid the means are 60, 15 and 11 paths (a). The cost is a larger fund, with no time lost.
- **A tied to GDP** at the same average size lowers the failures: refund-fail 17 to 13 in a, political 127 to 83 in b (the full-grid mean 24 against 33 refund-fail paths in a). It keeps S* growing with GDP while the receipts-based A lags it.
- **n** has no effect on the promise; a larger n lowers the political failures (b: 148 at 0.5, 96 at 5; a: 148 to 137) and raises the never-nine share slightly (a: 47.5 to 50; b: 2.5 to 6.5). A larger target keeps more of L as a reserve, so fewer replaced taxes are left unfunded, at a small cost in the nine.
- **p** changes nothing.

## Reading
The reserve targets are not a pace lever in this model: the council cannot speed the six by shrinking L* or lowering the pause level, because neither ever binds. The choices that do move something are the short reserve's size (a promise lever, no pace cost) and tying A to GDP (fewer refund and political failures at the same average size). Whether that is a "clear pull for the council" or a trade: it trades nothing on pace and some size of the fund. The pace levers stay where 306c found them, and the fund's growth is the open question 336c's cap addresses.

## Limits
- The condition above: the surplus is held (E0). Where it is released (E1, or 336c's cap) the targets may bind; not run.
- The GDP-tied A is set per (situation, seed) to the receipts' A averaged over years 1 to 50 (g = 7.5 to 8.0% of GDP in a, 14.3 to 15.0 in b); another g was not tried.
- The "ten fastest cells" table of `tables.md` is a list of ties, not a ranking.
- c = 2 for the promise floor (313c found no holding c), s as a multiple of A, one levy (net 3%): the readings of the brief are in the spec.
- The new lever's tests, the budget and the tripwire were run by hand once before AGENTS.md rule 1 was read; the same checks are in `standard-checks` on PR 115.
