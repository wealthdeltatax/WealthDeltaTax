# What we predict the 288c run will show (written before any number of the full run was read)

Written 2026-12-11 by the guru with the author, from the results read so far: 359c (pace map by N), 361c (fund cap), 366c (the ledger sizes at the headline default, one seed of 1,000 paths), 350c, 341c, 338c and the reproduction run 48774666899. The commit that adds this file is the timestamp: the full run was dispatched but not read. Purpose: something to falsify. A prediction that fails is a finding about what we misunderstand, not an embarrassment, and the failure is recorded in the run record beside it.

Setting of the run: tranche levy N1, N2, N3; x 5, 10, 20, 30; both situations; `line_anchor` external, `line_growth` cohort, backstop unlimited, `pace_carry` on, nine-tax scope, fund A2 s 6 cap off (a labelled choice), effects zero, horizon 300. Point: x 10, N1, 10,000 paths. Grid cells: 1,000 paths by three seeds. Completion times are calendar years from launch.

## The hypothesis in one paragraph
**H.** With no policy response, how fast the council retires the taxes (x) decides almost everything; the levy size N matters second and the fund design third. Failure is a failure of the fund's stock under a permanent flow of cuts, not of a few bad return years: it rises steeply with x, falls with N, is far worse in (a) than (b), and the fund that survives is not bounded: L runs to many multiples of GDP wherever replacement is slow. The shortfalls that count in money terms are rarer and later than the share of paths that "ever" breach, and the headline reading (a share of failed paths) will overstate how bad most failures are.

## Quantified predictions

| # | Prediction | Basis | Confidence | What would falsify it |
|---|---|---|---|---|
| P1 | Point (x 10, N1, 10,000 paths): political failure 16.5% (a), 0.7% (b); 95% interval about 15.8 to 17.2 (a), 0.5 to 0.9 (b) | 366c and the reproduction run, one seed of 1,000 | high | a point outside 14.5 to 18.5 (a) or 0.3 to 1.3 (b) |
| P2 | Point: six median 96 (a), 78 (b) calendar years; nine median 222 (a), 194 (b); nine never finish 15.3% (a), 0.0% (b); six never finish 0.9% (a), 0 (b) | reproduction run | high | any median off by more than 4 years; (b) nine never finishing above 1% |
| P3 | Point: paths with a government draw 1.4% (a), 0.3% (b); payer share at year 30 54.0% (a), 62.4% (b) | 366c | high for the draw, medium for the share | draw above 3% (a); payer share outside 51 to 57 (a) |
| P4 | Grid, political failure (a), N1: x 5 below 1%, x 10 about 16%, x 20 about 62%, x 30 about 85%; N3: 0.2, 5, 41, 70 | 359c (base fund) lowered by the A2 s 6 effect seen in 361c (0.5 to 6 points; the x 30 shift is a guess) | medium | any x 5 cell above 3%; any x 10 or x 20 cell more than 8 points from these; the order across N changing at any x |
| P5 | Grid, political failure (b), N1: 0, 0.7, 46, 75; N3: 0, 0.3, 28, 57 | 359c lowered by about 3 points | medium | (b) above (a) in any cell |
| P6 | Failure is monotone: rising in x and falling in N at every x, in both situations | 359c | high | any reversal larger than the sampling error (about 1.5 points at 3,000 paths) |
| P7 | At x 5 and x 10 the unpaid or fund-failure flag at the 1e-9 tier is several times its 0.1%-of-GDP tier (the first counts rounding-scale gaps): at x 5, N1 (a) the 1e-9 share near 25% and the 0.1% tier below 5% | 359c fund failure 25.8% against borrowing 0.0% of GDP | medium | the two tiers within a factor of two |
| P8 | The nine never finish in more than 90% of paths at x 5 in (a) (a horizon effect, 168 years for the six alone), about 15% at x 10 N1, about 47% at x 20, above 60% at x 30 | 359c, 361c | medium | the x 5 share below 70% |
| P9 | L over GDP is unbounded where replacement is slow: above 100% of GDP at year 25 in (a) at every x of 10 or below, above 1,000% at year 100 at x 10 N1 (a), and near zero at year 100 at x 30; reported as a stress | 361c (151 / 1,765 / 204,640 at x 10, N1, A2 s 6) | high | L below 500% at year 100 for x 10, N1 (a) |
| P10 | The `replace` and `replace_safe` ribbon rows end with L 0 and failure near 100% in both situations | 361c | high | any such row below 80% |
| P11 | Severity: among failing paths the maximum gap is small in most (the median of the worst annual gap below 0.5% of GDP at the reference) but heavy-tailed (the worst 5% above 2% of GDP); the expected shortfall is several times the median | the backstop draws peak about 1.5 to 1.8% of GDP at x 30 (356c); no direct measure at the reference | low | the median gap above 1% of GDP, or the tail no heavier than 1.5 times the median |
| P12 | First-breach years of failing paths are late, a median above year 40 at x 10 and above year 20 at x 30 (the fund fills for decades before a drawdown matters) | 356c timing, structure of the fund | low | a median first breach before year 20 at x 10 |
| P13 | Cumulative failure by year 100 is well below the 300-year share at x 10 and x 20 (for example at x 10, N1 (a) below two thirds of the 300-year 16.5%) | the horizon effect named by OA-20261211-01 | medium | the year-100 share above 90% of the 300-year share |
| P14 | The with-death reading of M2 is several times the in-life reading (at least 5 times at the point) | the 117-window static read (22.2% a year with death against 2.8% in life) | low | below 3 times |
| P15 | Lever ranking of one-at-a-time moves in political failure at the reference, largest first: x, N, situation (a against b), payer loss N10 (6 points), tail ceiling N22 (3 points), opening reserve, fund s; the effects at +/- 10 move it by less than the payer loss | ledger sizes (366c), 359c | low | an effect or the reserve moving failure more than N10 |
| P16 | Carry off (the one ribbon row): the six median moves by 5 years or less at x 10, and failure by less than 3 points | 312c, 320c | low | six median off by more than 8 years |
| P17 | Invariants hold: the 1,000 and 5,000 chunkings are byte for byte equal; every flow identity is exact to rounding; borrowing is never counted as revenue; `incidence_scope six` default runs unchanged | the design | very high | any of these failing is a defect of the run, not a finding |

## What would surprise us most (the largest updates)
1. A non-monotone x or N effect in any situation.
2. (b) failing as often as (a).
3. The point's failure outside 14.5 to 18.5% in (a).
4. L below 500% of GDP at year 100 at x 10, N1 (a): the fund would then be bounded by something we have not understood.
5. A median failing gap above 1% of GDP: the "failure is mostly shallow" reading would be wrong and the share would not overstate.
6. A pass-or-fail share that moves with the 1e-9 tolerance by less than a factor of two.

## How it is used
When the run is read, each row gets "held" or "failed" with the number, in the run record. A failed row stays in this file with its date and a one-line cause; nothing is edited after the run. The rows marked low confidence are expected to fail often: they are where we know least, and that is why they are listed.

## Failed and partly failed rows (2026-12-11, after the run was read; nothing above was edited)
- P7 failed on level: at x 5, N1, (a) the 1e-9 share of the shortfall flag is 1.46% (predicted near 25%; that 25.8% was 359c's fund-failure flag under the base fund, a different measure); the structure (the 1e-9 tier above the 0.1% tier) held at a factor 2.3.
- P11 failed: the median worst gap among failing paths is roughly 14 to 21% of GDP (predicted below 0.5%). Cause: unknown; the measure may saturate at the whole retired revenue (31.46% of GDP at x 30); see the run record.
- P15 not assessed: the ribbons have no failure-share column.
- P1 (b): 1.22% is outside the stated interval 0.5 to 0.9 and inside the falsifier band 0.3 to 1.3.
- P17: the byte-identity comparison was not obtained (runner loss at chunk 2000 and 5000).
- P11 read by the guru (2026-12-12): the prediction mistook the measure (the gap is the whole cut revenue not funded, no reinstatement in the model); see the run record.
