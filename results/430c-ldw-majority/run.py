"""430c S2: the majority block in the steady state with the threshold at all adults. ANALYSIS ONLY: nothing under `model/` changes.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/430c-ldw-majority/run.py --out out    (--smoke: 20 paths, one seed, four targets)

What it computes (definition and design: `results/430c-ldw-majority/definition.md`, S1, with the author's rulings of 2026-12-16 in `project/progress/430c.md`).
A household is in the block when its WDT bill is below its share of the nine taxes: position = the saving of its income decile (the nine's pounds per household, `burden.incidence` with the one
rescale factor `pack bill / nine's receipts`, all nine retired: phi = 1) less the WDT its wealth line pays in life net of refunds (`burden._net(fl, True)`). Wealth and income are independent (the author's
ruling; the pack has no joint table): every income decile holds the same wealth lines. Every line is a payer: the threshold is `ratio 0.005` (GBP 1,500 an adult, below D1's mean wealth, 319c).
The steady state is a cross-section: the pack's measured wealth distribution held at its base (no transition, no replacement path), 10 years of return paths (`returns.ar1_paths`, I-D1a, I-D1b, I-D1b2)
for the dispersion of the in-life WDT, line flows of the legacy arm (`burden.line_flows`, no household hook), GDP per head growth the context's constant.
The rate is a SHAPE times one SCALE: rate(W) = min(scale x f(W), 0.9). Shapes (author, 2026-12-16): `proportional` (f = 1), `low_logistic` (the logistic_ln curve tau_0 0.04, tau_m 0.7, k 1 anchored at the lowest
line's wealth: the 217c shape rescaled to W_min at the lowest wealth), `council_logistic` (the same curve anchored at GBP 150,000, the council's end threshold; the grid point 0.04, 0.7, 1, 0.5 of the 354c smoke
and of the tests: I did not confirm it is the council's `sw.SPEC`). The scale is solved so that the WDT's receipts equal a TARGET (% of GDP, mean over the paths and the 10 years, death assessments included).
Budget: WDT receipts + the fund's retained yield = the nine's receipts (the pack's lines, % of GDP). The fund's yield is fund return x fund size: so the block is computed on a grid of TARGETS and each fund case (a
return and a size) is read from it by interpolation. The fund size is an input: `fund_paths.json` (read from the stored 319c walk, interpolated) and, when 426c merges, `--fund-file` (same keys) replaces it.
Per target and shape: the share of households and of adults in the block, by income decile; the members' saving (GBP a year per household, % of their income, % of their previous tax); the complement (share,
extra tax, by wealth line); median, p10 and p90 over the paths (three seeds pooled). By age: the pack has no age by income decile or wealth line: not reported."""
import sys, json, argparse, time
from pathlib import Path

import numpy as np

sys.path.insert(0, 'model')
ROOT = Path('.')
RATIO_ALL = 0.005
WINDOW = 10                                       # years of return paths
SEEDS = (20261118, 20261119, 20261120)
CAP = 0.9                                         # the rate ceiling (a multiplier is capped at 1/tau_m, 249c)
SHAPES = ('proportional', 'low_logistic', 'council_logistic')
RETURNS = (3.5, 4.74, 5.5)                        # the fund return cases of run 10 (% a year)
TARGETS = (None, 28.0, 24.0, 20.0, 16.0, 12.0, 8.0, 5.0, 3.0, 1.5, 0.5)      # None: the nine's whole receipts (no fund yield); the rest % of GDP
CUT = (10, 50, 90)


def blocks(pos_w, pos, inc_d, bill_d, hh, aph):
    """The block and its complement from positions. pos (D=10, N, ...) the position of a household of income decile d on wealth line n (pounds a household a year, base-year pounds; trailing axes the paths),
    pos_w (N,) the lines' share of households, inc_d and bill_d (10,) the decile's income and old tax bill, hh (N,) unused weight hook, aph (N,) adults per household of the line. Households are weighted
    0.1 x pos_w (independence: every income decile holds the same lines); adults by that times aph (every income decile has the line's household size: a limit). Returns a dict of arrays over the trailing axes."""
    w = 0.1 * pos_w.reshape((1, -1) + (1,) * (pos.ndim - 2))
    a = w * aph.reshape((1, -1) + (1,) * (pos.ndim - 2))
    a = 0.1 * a / a.sum(axis=1, keepdims=True)                                       # adults: each income decile is a tenth, the lines weighted by their adults
    inb, out = pos > 0, ~(pos > 0)
    d = lambda x: x.reshape((10, 1) + (1,) * (pos.ndim - 2))
    def mean_where(m, x, ww):
        den = (ww * m).sum(axis=(0, 1))
        return np.where(den > 0, (ww * m * x).sum(axis=(0, 1)) / np.where(den > 0, den, 1.0), np.nan)
    res = dict(share_hh=(w * inb).sum(axis=(0, 1)), share_adults=(a * inb).sum(axis=(0, 1)), by_decile=(w * inb).sum(axis=1) * 10.0)
    res['gain_gbp'] = mean_where(inb, pos, w)                                        # members: mean saving, pounds a household a year
    res['gain_pct_income'] = 100 * (w * inb * pos).sum(axis=(0, 1)) / (w * inb * d(inc_d)).sum(axis=(0, 1))
    res['gain_pct_tax'] = 100 * (w * inb * pos).sum(axis=(0, 1)) / (w * inb * d(bill_d)).sum(axis=(0, 1))
    res['pay_more_gbp'] = mean_where(out, -pos, w)                                   # complement: mean extra tax, pounds a household a year
    res['pay_more_pct_income'] = 100 * (w * out * -pos).sum(axis=(0, 1)) / np.where((w * out).sum(axis=(0, 1)) > 0, (w * out * d(inc_d)).sum(axis=(0, 1)), np.nan)
    res['by_line_out'] = (out * 0.1).sum(axis=0)                                     # share of each line's households in the complement (mean over the income deciles)
    res['net_gbp_all'] = (w * pos).sum(axis=(0, 1))                                  # mean position over all households
    return res


def quant(x, axis=-1):
    """Median, p10 and p90 over the paths of a per-path array (nan-aware)."""
    q = np.nanpercentile(x, CUT, axis=axis)
    return dict(p10=q[0], median=q[1], p90=q[2])


def interp(x, y, v):
    """y at v by linear interpolation of the pairs (x, y) with x rising; clamps at the ends, nan if v is nan."""
    o = np.argsort(x)
    return float(np.interp(v, np.asarray(x)[o], np.asarray(y)[o]))


def setup():
    import yaml
    from model_v3.core import burden as bd, pack as pk, returns as rt, schedule as sc
    from model_v3.runner import runner as R
    lv = json.loads((ROOT / 'model/model_v3/levers.json').read_text())
    out = yaml.safe_load((ROOT / 'model-specs/outputs.yml').read_text())
    tier1 = next(o for o in out['outputs'] if o['id'] == 'OT1')['by']['input']
    lv = dict(lv, incidence='etb', incidence_scope='nine')
    ctx = R.context(pk.load_pack(ROOT / 'data/country-packs/GBR'), pk.load_register(ROOT / 'data/input-register/inputs.json'), lv, tier1, [o['id'] for o in out['outputs']])
    return ctx, bd, rt, sc, R


def f_of(shape, sc, w_low):
    """The shape f(W), W in millions of pounds an adult."""
    if shape == 'proportional':
        return lambda W: np.ones_like(np.asarray(W, float))
    anchor = w_low if shape == 'low_logistic' else 0.15
    base = sc.rate_function(1.0, 0.04, 0.7, anchor, 'logistic_ln')
    return lambda W: np.asarray(base(np.maximum(np.asarray(W, float), 1e-12)), float)


class Steady:
    """One steady-state cross-section: the base at the all-adults threshold, the return paths of a seed, and the nine's saving by income decile."""
    def __init__(self, ctx, bd, rt, sc, R, seed, n):
        self.ctx, self.bd, self.sc, self.n, self.seed = ctx, bd, sc, n, seed
        th = ctx.centre
        self.b = R.shaped(ctx, th, RATIO_ALL)
        assert (self.b.wealth >= self.b.w_min).all(), 'every line must be a payer at this threshold'
        self.g = rt.ar1_paths(rt.streams(seed)['level1_paths'], th['I-D1a'], th['I-D1b'], th['I-D1b2'], WINDOW, n)
        self.gg = np.full(self.g.shape, ctx.gdp_g)
        self.c, self.lam = th['I-D14c'] / 100, dict(lam_C=th['I-D14a'] / 100, lam_D=th['I-D14b'] / 100)
        order = list(ctx.rec) + ['income_tax', 'nics', 'vat']
        pk_ = R.patched(ctx, th)
        inc = bd.incidence(pk_, order, ctx.mp['parts'], ctx.mp['payer_taxes'], 'etb')
        bill, income = bd.pack_deciles(pk_)
        self.scale = float(bill.sum() / inc.sum())
        self.sav, self.bill, self.income, self.order = inc.sum(0) * self.scale, bill, income, order
        self.gdp = ctx.gdp0 * np.vstack([np.ones((1, n)), np.cumprod(1.0 + self.gg, axis=0)[:-1]])
        self.labels = list(self.b.labels)

    def flows(self, rate):
        return self.bd.line_flows(self.b, rate, self.g, self.gg, self.c, **self.lam)

    def receipts(self, fl):
        """WDT receipts, % of GDP, mean over paths and years (death assessments included), and the in-life part."""
        net = lambda x: np.einsum('tnp,n->tp', x, fl['wt']) * fl['adults_k']
        return 100 * np.mean(net(fl['net']) / self.gdp), 100 * np.mean(net(self.bd._net(fl, True)) / self.gdp)

    def block(self, fl):
        """Per-path block statistics (time mean over the years), from the in-life WDT per household in base-year pounds."""
        L = len(self.labels)
        k = len(fl['wt']) // L
        hh_k, ad_k = np.tile(self.b.households_k, k), np.tile(self.b.adults_k, k)
        aph = ad_k / hh_k
        wdt = 1e6 * self.bd._net(fl, True) * aph[None, :, None] / fl['idx'][:, None, :]              # (T, N, P) pounds a household a year
        pos_w = hh_k / hh_k.sum()
        pos = self.sav[:, None, None, None] - wdt.transpose(1, 0, 2)[None]                           # (10, N, T, P)
        r = blocks(pos_w, pos, self.income, self.bill, None, aph)
        out = {q: np.nanmean(v, axis=-2) for q, v in r.items() if q not in ('by_decile', 'by_line_out')}   # mean over the years -> (P,)
        out['by_decile'] = r['by_decile'].mean(axis=-2)                                              # (10, P)
        line = r['by_line_out'].mean(axis=-2)                                                        # (N, P): per phase copy of the line
        out['by_line_out'] = line.reshape(k, L, -1).mean(axis=0)                                     # (L, P)
        return out


def solve(st, f, target, lo=1e-4, hi=60.0, it=18):
    """The scale whose receipts equal `target` (% of GDP): bisection on the log scale (receipts rise with the scale); None target is the nine's receipts. Returns (scale, receipts, capped)."""
    rate = lambda s: (lambda W: np.minimum(s * f(W), CAP))
    r_lo, r_hi = st.receipts(st.flows(rate(lo)))[0], st.receipts(st.flows(rate(hi)))[0]
    if target <= r_lo:
        return lo, r_lo, False
    if target >= r_hi:
        return hi, r_hi, True                                                     # the cap binds: the target is not reachable with this shape
    a, b_ = np.log(lo), np.log(hi)
    for _ in range(it):
        m = 0.5 * (a + b_)
        if st.receipts(st.flows(rate(np.exp(m))))[0] < target:
            a = m
        else:
            b_ = m
    s = float(np.exp(0.5 * (a + b_)))
    return s, st.receipts(st.flows(rate(s)))[0], False


def nine_receipts(ctx):
    """The nine's receipts, % of GDP, from the pack's lines in the model's order (the six, income tax, NICs, VAT; the pack's own receipts rows, the pack's `parts` for a tax made of lines)."""
    from model_v3.core import pack as pk
    tot = 0.0
    for k in list(ctx.rec) + ['income_tax', 'nics', 'vat']:
        for m in ctx.mp['parts'].get(k, [k]):
            tot += pk.lookup(ctx.pack, 'receipts', line=m)[0]['pct_gdp']
    return tot


def run(args):
    t0 = time.time()
    ctx, bd, rt, sc, R = setup()
    n = 20 if args.smoke else 200
    seeds = SEEDS[:1] if args.smoke else SEEDS
    targets = (None, 20.0, 8.0, 1.5) if args.smoke else TARGETS
    nine = nine_receipts(ctx)
    sts = [Steady(ctx, bd, rt, sc, R, s, n) for s in seeds]
    w_low = float(sts[0].b.wealth.min())
    res = dict(meta=dict(paths=n, seeds=list(seeds), window=WINDOW, ratio=RATIO_ALL, w_min_gbp_per_adult=1e6 * float(sts[0].b.w_min), w_lowest_line_gbp=1e6 * w_low, factor=sts[0].scale,
                         nine_receipts_pct_gdp=nine, cap=CAP, order=sts[0].order, labels=sts[0].labels, saving_by_decile_gbp=sts[0].sav.tolist(), bill_gbp=sts[0].bill.tolist(), income_gbp=sts[0].income.tolist(),
                         households_k=sts[0].b.households_k.tolist(), adults_k=sts[0].b.adults_k.tolist(), wealth_gbp_per_adult=(1e6 * sts[0].b.wealth).tolist(), shapes=list(SHAPES), returns=list(RETURNS)),
               cells=[])
    for shape in SHAPES:
        f = f_of(shape, sc, w_low)
        for tg in targets:
            want = nine if tg is None else tg
            scale, got, capped = solve(sts[0], f, want)
            rate = lambda W, s=scale, f=f: np.minimum(s * f(W), CAP)
            per, rec, inl = [], [], []
            for st in sts:
                fl = st.flows(rate)
                per.append(st.block(fl))
                r_, i_ = st.receipts(fl)
                rec.append(r_), inl.append(i_)
            pool = lambda q: np.concatenate([p[q] for p in per], axis=-1)
            cell = dict(shape=shape, target=want, scale=scale, receipts=float(np.mean(rec)), receipts_in_life=float(np.mean(inl)), capped=bool(capped),
                        median_rate_pct={}, stats={})
            for q in ('share_hh', 'share_adults', 'gain_gbp', 'gain_pct_income', 'gain_pct_tax', 'pay_more_gbp', 'pay_more_pct_income', 'net_gbp_all'):
                cell['stats'][q] = {k: float(v) for k, v in quant(pool(q)).items()}
            cell['by_decile'] = {k: [float(x) for x in v] for k, v in quant(pool('by_decile'), axis=-1).items()}
            cell['by_line_out'] = {k: [float(x) for x in v] for k, v in quant(pool('by_line_out'), axis=-1).items()}
            wl = 1e6 * sts[0].b.wealth
            cell['rate_at_line_pct'] = [float(100 * min(scale * f(w / 1e6), CAP)) for w in wl]
            res['cells'].append(cell)
            print(f'{shape} target {want:.2f}: scale {scale:.4g} receipts {cell["receipts"]:.2f} block {cell["stats"]["share_hh"]["median"]:.3f} ({time.time() - t0:.0f}s)', flush=True)
    fund = json.load(open(args.fund_file))
    res['fund'] = fund
    Path(args.out).mkdir(parents=True, exist_ok=True)
    json.dump(res, open(Path(args.out) / 'results.json', 'w'), indent=1)
    print(f'done in {time.time() - t0:.0f}s', flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='out')
    ap.add_argument('--workers', type=int, default=1)            # unused: the cells run in one process (the study caller passes it)
    ap.add_argument('--smoke', action='store_true')
    ap.add_argument('--fund-file', default='results/430c-ldw-majority/fund_paths.json')
    run(ap.parse_args())
