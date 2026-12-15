# 413c: where the conclusions break against the fund's return and the asset base

Run 49393679032 (commit b2d8277, 8 jobs, all green), one seed (20261118), 1,000 paths, 300 years, the reference point (x 10, tranche levy N1). Every figure below is from it. Lever: `return_size_effect: share` (`model-specs/returns-method.md` 12). Full cells: `tables.md`; the two maps: `map.md`; artifact sha256 per job below. A scenario map, not a forecast: no base, growth or elasticity is chosen.

## Answer
1. **A lower mean return undoes the results quickly.** At 4% instead of 4.74%, situation a's unreactive breach goes from 15% to 42% of paths and the share where the nine never finish from 14% to 36%.
2. **The proactive council holds the breach down and pays for it in time.** At low returns it breaches far less than the unreactive council, but the share of paths where the nine never finish is about the same under both.
3. **Against the asset base, size alone does not decide it. The elasticity z does.** With easy substitution (z 5) the fixed-return results survive a fund of about 20% (a) and 35% (b) of the base at year 100. At z 1, about 10% and 17%. At z 0.2 they move even below 3% and 5%.
4. **The base's growth matters more than its starting size.** A base growing only with UK GDP (1.57%) lets the share keep rising, and 2.5% or more holds it down.

## Against the fund's mean return
Unreactive / proactive, % of paths. Only the fund's return moves; households' returns do not.

| R | a: breach | a: nine never | b: breach | b: nine never |
|---|---|---|---|---|
| 2.5% | 92.5 / 13.1 | 85.8 / 86.8 | 76.2 / 43.3 | 35.8 / 42.9 |
| 3% | 83.3 / 12.1 | 73.6 / 76.7 | 54.0 / 25.4 | 18.6 / 25.0 |
| 3.5% | 64.4 / 7.4 | 57.6 / 59.2 | 26.2 / 9.2 | 6.6 / 9.4 |
| 4% | 42.1 / 3.8 | 36.4 / 38.9 | 7.4 / 1.4 | 1.2 / 1.7 |
| 4.74% | 15.1 / 0.8 | 14.3 / 14.7 | 0.5 / 0.0 | 0.0 / 0.0 |
| 5.5% | 2.6 / 0.1 | 3.0 / 3.1 | 0.1 / 0.0 | 0.0 / 0.0 |

- The six's median year barely moves with the return (95 to 98 in a, 78 to 79 in b, at the situation's own wealth growth).
- **Break points:** situation a has no comfortable margin below 4.74%: at 4% the unreactive breach is nearly three times the 4.74% figure and nine-never has more than doubled. Situation b holds to about 4% and breaks between 4% and 3.5%.

## Against the asset base
The fund's share s = fund / base lowers the mean return by (r0 - g) x (1 - (1 - s)^(1/z)). "Holds" means breach and nine-never are each within 2 points of the fixed-return cell in both situations and under both councils: 11 of the 27 cells do.

| z | holds up to, share at year 100 (a / b) | first failing cells |
|---|---|---|
| 5 | about 20% / 35% | 39% / 63% (B0 40, g 1.57%): 8 points off |
| 1 | about 10% / 17% | 15% / 24% (B0 40, g 2.5%): 4 points off; 11% / 17% (B0 145, g 1.57%): 5 points off |
| 0.2 | none shown | 3% / 5% (B0 145, g 3%): 2.4 points off; 15% / 23% (B0 40, g 1.57%): 81 points off |

- **Worst cell** (B0 40, g 1.57%, z 0.2): a breach 94% unreactive and 16% proactive, nine never 80% and 85%; b breach 81% and 34%.
- **Best cells** (g 3%, z 5): the fixed-return result.
- The share at year 100 is a summary, not the whole cause. Two cells with the same year-100 share differ if one keeps growing (g 1.57%) and the other does not.

## Wealth growth
The `W` axis sets the external anchor, a ceiling on the arm's wealth growth. In a, W 2.1 and 3 give nearly the same run: the ceiling stops binding there. More wealth growth brings the six forward (a: 112 years at W 0.5, 85 at 3) and lowers nine-never. Its effect on the breach is not one-way at low returns (b, proactive, R 2.5%: 5.8% at W 0.5, 43.3% at 2.1, 9.7% at 3). I did not test why.

## Read with care
- **The fixed-return cell differs a little from 401c's** (a, unreactive: 15.1% against 15.8%; fund at year 100 1,820% against 1,810% of GDP). The likely cause is 404c's change to five pack lines since 401c; not tested.
- **"Share at first breach" in `tables.md` is not the size at which things fail.** A breach often follows the fund being run down, so the share is small by then.
- **The reference pace is x 10**, not run 9's grid. The six take 78 to 96 years here.
- **One seed.** Differences of a point or two are not measured against seed noise, so the 2-point "holds" line is a reading aid.
- **Asset bases are web reads**, not register rows (`returns-method.md` 12). z has no evidence at this horizon.
- The asset-base block was not crossed with the return or wealth axes.
- One base and one elasticity for all assets; the gain on earlier purchases is not counted, so the fall is on the strong side.

Artifact sha256 (situation, council, block): a unreactive base `94bd12ed4e5fdc10…`, b unreactive return `bdc83e9903bbb816…`, a proactive return `2134e03841bfcc28…`, a unreactive return `cef3334440ef75c3…`, b proactive base `2b9248fd686927e8…`, b proactive return `8986fa3221bc7a6f…`, b unreactive base `60e9f499858dbb5b…`, a proactive base `b8a603d4a607f3a4…`.

Files: `run.py`, `tables.py`, `tables.md`, `map.md`, `summary_*.json`, `.github/workflows/fund-return-asset-base.yml`.
