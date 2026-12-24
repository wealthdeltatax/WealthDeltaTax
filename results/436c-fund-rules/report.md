# 436c: the fund's size and the rules that limit it

**What this is.** A map of conditional viability, not a recommendation. Every rule is run on the same paths; none is chosen and no default moves. All 1,248 runs finished (run 50243709275, commit 23ada82; 1,000 paths, 300 years, three seeds, no shock scenario, levy N1, proactive council at lag 1, lien at its default, the base cell's backstop in every arm). Fund = S + L, median over paths, in % of GDP (100 = one times GDP), then the mean of three seeds. Asset base = 40 x GDP (413c, held constant). Identity = max(D - (M1a + M1b), 0) / (r - g - 0.002), in % GDP, as the model computes it for that arm at that year. Full tables, every cell and seed range: `tables.md`, `runs.csv`.

**Check that the build held.** The uncapped cell a x 34, return 4.74, seed 20261118 gives L 206.6 and S + L 235.8 % GDP at year 100 on Actions: 433c S4's lien-on base to the digit. Uncapped a x 10 gives S + L 1,698 % GDP (17 x), b x 10 2,965 (30 x): 431c's range.

## 1. Headline

- **At x 34 and 70, uncapped, the fund is already at the identity** (0.8 to 0.9 of it at year 100, a and b), 2.2 to 4.1 x GDP, 5 to 10% of the asset base. The brief's "4 to 16 x" is the x 10 and gate cells; the big gaps are **x 10** (8.7 x the identity in a, 14 x in b) and **year 300** (b: 390 to 5,050 x GDP; a x 10: 2,000 x GDP, 50 x the whole asset base: not physical).
- **Caps shrink the fund by spending it.** Cap 3 and 5 hold the fund at 1.7 to 3.5 x GDP everywhere (near the identity, which they also lower) and finish the nine much sooner (a x 34 nine median 224 uncapped, 135 at 5 x, 70 at 3 x; b 109, 80, 44). The price is **breach**: at 5 x a x 34 and 70 stay under 1%, but b x 34 and 70 breach on 24% of paths (replace) and 1.5 to 2% with `replace_safe`; at x 10 cap 5 breaches on 72% (a) and 65% (b). Cap 3 breaches 89 to 90% at x 10, 5 and 3% in a at x 34 and 70, 42 to 46% in b.
- **Cap 10 is nearly inert at x 34 and 70 in a (0.1% breach) and a real cost at x 10 (41%, 27%) and in b (7.5%)**: it binds in the tails, not the median.
- **The gate does the opposite of limiting**: with the step commitment it keeps both promises (breach 0.0% in all 18 cells at tolerance 1.00, 0.90, 0.75 and every retention) by waiting, and the fund is larger than uncapped: a x 34 at 1.00 / 0.25 it is 527 % GDP at year 100 against 225, and 14,800 at year 300 against 562. It brings the fund within 2 x the identity in 11 to 12 of 18 cells (m 0 and 0.25), in 2 to 3 (m 0.5). Completion commitment: fund 15 to 37 x GDP at year 100, six median 63 to 187 years, and at x 10 never-nine 37 to 74% (a), 2 to 32% (b).
- **426c's rule** (reference cell only, a x 34, 4.74): breach 100%, fund 30 % GDP, but it also finishes six at 11 years; the Treasury claim peaks at 6.3 % GDP (99th percentile) with draws on 13% of paths. No run in any arm has an unpaid refund (0.0% of paths in all 1,248 runs). A Treasury claim (backstop draw) appears on at most 0.4% of paths uncapped and in every gate arm (peak 0), on up to 6% of paths under caps at x 10 (99th-percentile peak 4.1 % GDP at cap 3, 3.1 at cap 5, 1.0 at cap 10), and on 13% under 426c's rule.
- **No setting in the grid brings the fund within 2 x the identity, without breach (<=1%), in all 18 cells.** Best counts (cells of 18): gate step m 0 and 0.25: 11 to 12; cap 5 `replace_safe`: 6; uncapped: 10 (the x 34 and 70 cells). The 6 to 7 cells they miss are all x 10 (identity 2 x GDP against a fund of 17 to 30 x), where only a cap brings the fund near and every cap breaches there.

## 2. Viability by setting (a x 34 as the central cell; full grid in `tables.md`)

Fund in % GDP at year 100 / year 300; breach = share of paths with the political gap by year 300; six = median year; never-nine = share of paths not finished by year 300.

| setting | fund y100 / y300 | identity y100 | breach % | six | nine | never-nine % | gate shut % yrs | reversal yrs |
|---|---|---|---|---|---|---|---|---|
| uncapped | 225 / 562 | 289 | 0.0 | 37 | 224 | 39.4 | 0 | 21.8 |
| cap 3 | 170 / 278 | 180 | 5.2 | 35 | 70 | 11.9 | 0 | 40.5 |
| cap 5 | 195 / 307 | 218 | 0.9 | 37 | 135 | 26.1 | 0 | 29.7 |
| cap 10 | 216 / 346 | 273 | 0.1 | 37 | 215 | 38.1 | 0 | 24.7 |
| cap 5 `replace_safe` | 195 / 307 | 218 | 0.6 | 37 | 135 | 26.1 | 0 | 29.7 |
| gate 1.00, m 0, step | 382 / 3,162 | 316 | 0.0 | 39 | 189 | 29.6 | 17.7 | 10.2 |
| gate 1.00, m 0.25, step | 527 / 14,820 | 314 | 0.0 | 40 | 172 | 18.0 | 16.0 | 8.2 |
| gate 0.75, m 0.5, step | 836 / 63,195 | 275 | 0.0 | 51 | 169 | 9.6 | 24.6 | 3.9 |
| gate 1.00, m 0, completion | 1,913 / 217,454 | 278 | 0.0 | 92 | 135 | 1.5 | 28.9 | 0.5 |
| gate 0.75, m 0.5, completion | 2,152 / 335,238 | 0 | 0.0 | 129 | 170 | 1.4 | 39.2 | 0.0 |
| cap 10 + gate 1.00 / 0.25 / step | 494 / 858 | 304 | 0.1 | 40 | 128 | 10.1 | 28.0 | 17.4 |
| 426c rule (reference) | 30 / 141 | 93 | 100.0 | 11 | 134 | 22.3 | 0 | 114.7 |

The seven other tolerance x retention pairs are between these rows (`tables.md`); tolerance moves the fund less than retention does, commitment most (completion: fund x 4 to 10, six x 2.3 to 3.4).

What the cap buys (years saved on the nine against uncapped, a x 34 / b x 34 at 4.74): cap 3 154 / 65, cap 5 89 / 29, cap 10 9 / 3; the cap release is 58 / 63, 19 / 22 and 3 / 4 % GDP cumulative. What it costs: reversals 41 / 30 years at cap 3 against 22 / 11 uncapped.

## 3. The x 10 corner

At x 10 the uncapped fund is 17 to 30 x GDP at year 100 (8.7 and 14 x the identity) and it never turns physical only because the model lets it: by year 200 it is 179 x (a) and 393 x (b) GDP. Cap 10 holds it to 6 to 8 x GDP at year 100 with 41% / 27% breach; cap 5 to 1.4 to 2.7 x with 72% / 65%; cap 3 to 1.1 to 2.4 x with 89% / 90%. The gate leaves x 10 at 17 and 30 x GDP (it shuts 2% of years) because the fund is not what the replacement is waiting on there. Completion commitment at x 10 stalls (never-nine 37 to 74% in a). **No arm limits the x 10 fund without a breach rate of at least 27% (cap 10 in b), and none with less breach than uncapped (0.7% in a) shrinks it.**

## 4. The return axis (empirical input; 3.5, 4.74, 5.5 fund-only)

The result depends on r - g more than on any rule. a x 34 uncapped: fund y100 142 / 225 / 357 and y300 273 / 562 / 7,257 at 3.5 / 4.74 / 5.5; nine median 301 / 224 / 144; never-nine 55 / 39 / 25%; breach 1.6 / 0.0 / 0.0. Cap 5 at 3.5: breach 3.7% in a, 30% in b; never-nine 44%. Gate 1.00 / 0.25 / step at 3.5: fund 346 x 1,503 at year 300 (against 14,820 at 4.74), six median 50 (against 40), never-nine 47%. The gate's own return was set to R in each cell. At 3.5% the gate and the cap both leave more paths unfinished; no rule undoes a low return.

## 5. Combined funding (T + pF >= D, windows ending years 100, 200, 300)

T = M1a + M1b less cost paid (the model's net settlement; fund additions sit in M1c, not in T). p = r - g (window mean, floor 0); p = r in `runs.csv` (`_r_` columns). Medians over paths, a x 34, 4.74:

| setting | y100: T / D / F / pF / residual | y300: T / D / F / pF / break-even F | paths covered y100, y300 (p = r - g) % |
|---|---|---|---|
| uncapped | 2.6 / 10.5 / 225 / 6.9 / 7.2 | 5.4 / 21.8 / 408 / 10.6 / 207 | 56, 78 |
| cap 5 | 3.0 / 8.8 / 195 / 5.6 / 5.2 | 15.8 / 14.1 / 225 / 6.3 / 0 | 55, 84 |
| gate 1.00 / 0.25 / step | 2.1 / 11.2 / 492 / 13.6 / 8.5 | -6.8 / 31.0 / 13,053 / 174 / 2,984 | 68, 76 |

T is small beside D at year 100 everywhere (2 to 3 % GDP against 9 to 11) and the fund's sustainable distribution covers it in about half to two thirds of paths; at year 300 uncapped and gate cover 76 to 78%, cap 5 covers 84% because the cap has already cut D to 14 % GDP. **T is negative at year 300 in the gate cells because the running cost scales with a fund of 130 x GDP: the cost term, not the receipts, makes it negative.** With p = r the coverage is 86 to 94%: the claim depends on which rule for p is stated (institutional rule). Legacy 13.8 to 15.4% take is not used as T.

## 6. Uncertainty

Seed spread and Wilson intervals on the pooled 3,000 paths are in every cell of `tables.md`; breach and never-nine at the 0.1 to 1% level are not resolved by three seeds (an interval of 0.0 to 0.1 at zero events; 0.0 to 0.4 pooled at 1 in 3,000). Quantiles: p10 and p90 of the fund at years 50, 100, 200, 300 are in `runs.csv`. The medians hide the tails: cap 10 in b shows 7.5% breach with a median fund of 387 % GDP. This report does not separate the sampling spread from the assumed-parameter spread beyond the return axis (three values); r and the shape of its draws are not varied further.

## 7. Axis labels

Pace x 10, 34, 70: model assumption (the replacement speed; 431c). Situation a, b: counterfactual. Fund return: empirical input (I-D1a, range 3.41 to 6.07). Caps, gate, tolerance, retention, commitment: institutional rules. Asset base 40 x GDP: empirical input (413c), constant. Seed: sampling. Shocks: none, an untested axis. What the grid does not cover is unknown: tolerance between 0.75 and 1.00 and above, cap values between 3 and 10, retention above 0.5, return above 5.5 or below 3.5, and any rule not named.

## 8. Claim table

| claim | metric | conditions | result | counterexamples, failure region | source |
|---|---|---|---|---|---|
| Uncapped fund is at the identity at x 34, 70 | fund y100 / identity | a, b; x 34, 70; r 4.74 | 0.78 to 0.88 | x 10: 8.7 (a), 14 (b); r 3.5 and 5.5 in `tables.md` | tables.md, uncapped |
| Uncapped fund is not physical by year 300 where x 10 or b | fund y300 % GDP | a x 10; b | 200,863; 44,825 (x 34) to 504,674 (x 10) | a x 34 and 70: 518 to 562 | tables.md |
| A cap lowers the fund and the nine's time but breaches | nine median; breach | cap 3, 5; a, b | a x 34: 224 to 70 and 135; breach 5.2, 0.9; b x 34 breach 45.7, 24.4 | cap 5 at x 10: 72 and 65% breach | tables.md |
| `replace_safe` cuts the cap's breach where the cap is binding in b | breach | cap 5; b x 34, 70 | 24.4 to 2.2; 23.7 to 1.5 | x 10: 49% | tables.md |
| The gate keeps both promises (no breach) at every tolerance and retention in the grid | breach | step; all 18 cells x 9 pairs | 0.0 to 0.1% | completion at x 10 stalls (never-nine 2 to 74%) | tables.md |
| The gate enlarges the fund | fund y100 and y300 | step, 1.00 / 0.25 | a x 34 527 / 14,820 vs 225 / 562 | none | tables.md |
| No arm both limits the x 10 fund and keeps breach under 5% | fund and breach | x 10 | cap 10 6 to 8 x GDP at 27 to 41% breach | none found in the grid | tables.md |
| 426c's rule as built breaches | breach | a x 34 4.74 only | 100% | not run elsewhere (431c: 99.9 to 100%) | runs.csv |
| No unpaid refund in any run; Treasury claims only under caps and 426c | unpaid-refund paths; claim peak | 1,248 runs | 0.0% unpaid; claim 0 in gate arms, up to 4.1 % GDP (cap 3, x 10), 6.3 (426c) | caps at x 10 | runs.csv |
| Low return leaves more paths unfinished | never-nine | uncapped a x 34 | 55 / 39 / 25% at 3.5 / 4.74 / 5.5 | b: 1.5 / 0.2 / 0.0 | tables.md |

## 9. The predictions

1 half wrong (x 10 and b held; a x 34 and 70 at year 300 are 5 to 6 x GDP, not hundreds). 2 half wrong (cap 10 inert in a, binds in b; caps 3 and 5 hold the fund at or below the identity: right). 3 held for the nine (never-nine 39 to 26%, 13 points at cap 5) and wrong for breach in b (24%, not under 5%). 4 held on the fund, and breach differs a lot in b. 5 held. 6 held. 7 half right (cap 3 near the identity at x 10 with breach: right; "within a factor 2 without breaching" holds in a at cap 5 only). 8 held. 9 half wrong (the cap does bind in tails: never-nine 10 against 18%). 10 half wrong (capped paths are covered at year 300: 84%).

## 10. Limits and next

No shock scenario was run; the asset base is a constant; T's cost term dominates at huge funds; the gate and the 426c rule are not compared at the same cells beyond one (the rule is a reference cell). Which rule, if any, is a council decision.
