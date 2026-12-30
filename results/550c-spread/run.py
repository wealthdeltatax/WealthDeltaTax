"""550c: what one outcome per group hides. Each line of the model's base is walked by N households whose returns differ, through the same kernel, household arm and rate schedule. No model change.

A household is a column of the walk's path axis. Its return deviates from the group's by d (T,): persistent (one draw for life and for the heir) or redrawn every year. d is added to the property, net financial and physical
gains (pension is pooled and left as is). Backdrops: `fixed` (the household arm's scenario gains, the default point) and `market` (on top, the model's AR(1) market paths, which move net financial and pension as `paths: true` does).

    python results/550c-spread/run.py --smoke            # zero spread equals the model's own run; seconds
    python results/550c-spread/run.py --out DIR          # every cell
"""
import argparse, csv, json, sys, time
from dataclasses import replace
from pathlib import Path
from statistics import NormalDist

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'model'))
from model_v3 import run as RUN                                                    # noqa: E402
from model_v3.core import returns as rt, revenue as rv, schedule as sc            # noqa: E402
from model_v3.runner import arm as ab, runner as R, switches as sw                # noqa: E402

SPEC = dict(tau_0=0.04, tau_m=0.9, k_ln=1.0, ratio=0.5)                            # WDT.md 3.3, 3.5: entry 4%, ceiling 90%, threshold half the median house price
T, SEED = 100, 550
SPREAD = ('property', 'net_financial', 'physical')
# (kind, standard deviation in percentage points a year, where the size comes from)
ARMS = (('zero', 0.0, 'the representative'),
        ('persistent', 3.0, 'I-W2a: P10 to P90 of the fixed effect 7.7 points, as a normal SD'),
        ('persistent', 5.5, 'I-W1d: SD of the persistent component'),
        ('persistent', 7.0, 'I-W1a high: P10 to P90 gap of average return 18 points, as a normal SD'),
        ('dynasty', 5.5, 'I-W1d, the heir keeping the whole draw: an upper bound, not a source'),
        ('yearly', 4.0, 'no source: sweep'), ('yearly', 8.0, 'no source: sweep'), ('yearly', 12.0, 'no source: sweep'))
CHILD = 0.13                                                                       # I-W2b: slope of a child's return fixed effect on the parent's; `persistent` draws the heir's from it
GENS, PHASES, LIFE = 5, 10, 30                                                     # the walk's death phases and generation length (revenue.run_lines G, switches.N_PHASE)
WINDOWS = ((1, 30), (31, 100))                                                     # 19 §4.3's horizon, and the rest
MEASURES = ('receipts', 'refunds', 'net', 'lost_refunds', 'payer_share', 'lien_share', 'lien_balance', 'unpaid', 'bill_over_nf', 'bill_years', 'wealth')


def deviations(kind, sd, N):
    """(GENS or T, N) deviations, fractions. `persistent` and `dynasty`: (GENS, N), a draw a generation of a household; the first is the N normal quantiles (mean 0, SD close to sd), an heir's is CHILD x the parent's
    plus a reshuffle of the quantiles (`dynasty`: the parent's). `yearly` and `zero`: (T, N), antithetic draws, so every year's mean is 0."""
    if kind == 'zero' or sd == 0.0:
        return np.zeros((T, N))
    rng = np.random.default_rng(SEED)
    if kind in ('persistent', 'dynasty'):
        q = np.array([NormalDist().inv_cdf((i + 0.5) / N) for i in range(N)]) * sd / 100.0
        a = [q]
        for _ in range(GENS - 1):
            a.append(a[-1] if kind == 'dynasty' else CHILD * a[-1] + np.sqrt(1.0 - CHILD ** 2) * rng.permutation(q))
        return np.array(a)
    z = rng.standard_normal((T, N // 2))
    return np.hstack([z, -z]) * sd / 100.0


def by_year(dev, phase, t):
    """The deviations (N,) of year t for the death phase: a generation's row (deaths at the end of years ph, ph + LIFE, ...) or the year's."""
    if len(dev) == T:
        return dev[t - 1]
    ph = int(np.ceil((phase + 1) * LIFE / PHASES))
    return dev[0 if t <= ph else 1 + (t - ph - 1) // LIFE]


def setup(rule):
    a = argparse.Namespace(size='rough', lever=[f'assessment_rule={rule}'], arm='household', point=['median_mid'], fund='off', replacement='', paths=None, o1e_draws=None, fixed_gains=True)
    g = RUN.setup(a)
    ctx = replace(g.ctx, arm=dict(arm='household', inputs=g.inp, saving='median', regime='mid'))
    theta = ctx.centre
    b = R.shaped(ctx, theta, SPEC['ratio'])
    rate = sc.rate_function(SPEC['k_ln'], SPEC['tau_0'], SPEC['tau_m'], b.w_min, 'logistic_ln')
    if ctx.area:
        rate = sc.with_area(rate, sc.area_function(SPEC['k_ln'], SPEC['tau_0'], SPEC['tau_m'], b.w_min, 'logistic_ln'), SPEC['tau_m'])
    lam = {**R.env_of(ctx, theta).lam, **sw.phase_kw(ctx.arm)}
    return ctx, theta, b, rate, lam


def market_paths(ctx, theta, M):
    """(T, M) the model's market returns (AR(1) at the register's mean, SD and autocorrelation)."""
    eps = np.random.default_rng(SEED + 1).standard_normal((T, M))
    return R.paths(eps, theta['I-D1a'], theta['I-D1b'], theta['I-D1b2']), theta['I-D1a'] / 100.0


def untaxed(x, *a, **k):
    return np.zeros(np.shape(x))


def walk(env, dev, market=None, free=False, offsets=None, target=None, record=None):
    """One cell: (run_lines' result, per window a dict of per-line measures). `dev` as `deviations` gives it; `market` None (fixed gains) or ((T, M) returns, mean). P = M x N columns, every line with the same N draws.
    Second pass (equal wealth): `free` walks untaxed; `record` collects the households' mean wealth by (phase, year), (M, 1, L); given `target` (the representative's record), the return of each line is lowered (`offsets`, filled here, by phase, year and market path) until that mean equals it; a taxed walk given `offsets` applies the same."""
    ctx, theta, b, rate, lam = env
    rate = untaxed if free else rate
    N = dev.shape[1]
    M = 1 if market is None else market[0].shape[1]
    P, L = M * N, len(b.labels)
    mu = theta['I-D1a'] / 100.0 if market is None else market[1]
    m = np.full((T, 1), mu) if market is None else market[0]
    g = np.repeat(m, N, axis=1) if market is not None else np.full((T, P), mu)       # the market's return; the household's own deviation is added in the hook
    D = np.tile(dev, (1, M))
    ar = ab.build(ctx.arm, ctx, theta, b, g, np.full((T, P), ctx.gdp_g))
    acc = {w: {k: np.zeros((P, L)) for k in MEASURES} for w in WINDOWS}
    st = dict(book=None, phase=-1, t=0, lost=0.0)
    sh = lambda x: np.broadcast_to(x, P * L).reshape(P, L)

    def window():
        return next(w for w in WINDOWS if w[0] <= st['t'] <= w[1])

    def make():
        h = ar.make()
        orig = dict(pre=h.pre, post=h.post, receipts=h.receipts, gn=h._gn, year=h._year)
        cur = {}

        def pre(book, t, gg):
            if book is not st['book']:
                st.update(book=book, phase=st['phase'] + 1, lost=0.0)
            st['t'] = t
            d = np.repeat(by_year(D, st['phase'], t), L)
            market_part = 0.0 if market is None else np.repeat(g[t - 1], L) - mu
            cur.update(d=d, m=market_part)
            c = 0.0 if offsets is None or target is not None else np.broadcast_to(offsets[st['phase'], t], (M, N, L)).reshape(-1)
            d = d - c                                                               # in a solving walk the offset is not known yet; untaxed, no share is priced
            book.asset_p = book.asset_p * ((1.0 + mu + market_part + d) / (1.0 + mu + market_part))      # the price of a share paid in tax moves with the household's own return
            return orig['pre'](book, t, gg)

        def gn(gg):
            base = orig['gn'](gg)                                                   # the scenario gains (the hook has no `mu`)
            return {k: base[k] + (cur['d'] if k in SPREAD else 0.0) + (cur['m'] if k in ('net_financial', 'pension') else 0.0) for k in base}

        def year(q, inc, sav, acc, gains):
            key = (st['phase'], st['t'])

            def lowered(c):                                                         # the spread classes' gains less c (M, 1, L); a debt earns 0% either way (arm.returns)
                c = np.broadcast_to(c, (M, N, L)).reshape(-1)
                return {k: v - np.where((q[k] < 0) & (k != 'physical'), 0.0, c) if k in SPREAD else v for k, v in gains.items()}

            def mean_wealth(out):
                return sum(out[0][k] for k in ab.CLASSES).reshape(M, N, L).mean(axis=1, keepdims=True)

            if target is not None:                                                  # the step is linear in the gains, so one difference gives the offset exactly
                w0 = mean_wealth(orig['year'](q, inc, sav, acc, gains))
                slope = (w0 - mean_wealth(orig['year'](q, inc, sav, acc, lowered(0.01)))) / 0.01
                offsets[key] = np.divide(w0 - target[key], slope, out=np.zeros_like(w0), where=np.abs(slope) > 1e-12)
            res = orig['year'](q, inc, sav, acc, gains if offsets is None else lowered(offsets[key]))
            if target is not None:
                gap = np.abs(mean_wealth(res) - target[key])
                assert np.all(gap <= 1e-6 * np.maximum(np.abs(target[key]), 1.0)), f'equal wealth not reached, year {key[1]}: {gap.max()}'
            if record is not None:
                record[key] = mean_wealth(res)
            return res

        def post(book, fl):
            orig['post'](book, fl)
            a = acc[window()]
            bill = np.maximum(sum(fl.value.values()) if fl.value else 0.0 * fl.L, 0.0)
            a['payer_share'] += sh(fl.rate > 0)
            a['bill_years'] += sh(bill > 1e-12)
            a['bill_over_nf'] += sh((bill > 1e-12) & (bill > np.maximum(h.q1['net_financial'], 0.0)))

        def receipts():
            out = orig['receipts']()
            a, book, t = acc[window()], h.book, st['t']
            net = sh(sum(out.values()))
            a['receipts'] += np.maximum(net, 0.0)
            a['refunds'] += np.maximum(-net, 0.0)
            a['net'] += net
            a['lien_share'] += sh(h.PL > 1e-9)
            a['lien_balance'] += sh(h.PL)
            if t == window()[1]:                                                    # cumulative in the book (one book a phase): what the window added
                lost = sh(book.lost_refund)
                a['lost_refunds'] += lost - st['lost']
                st['lost'] = lost.copy()
                a['unpaid'] += sh(book.unpaid_B + book.unpaid_D)
                a['wealth'] += sh(sum(h.q[k] for k in ab.CLASSES) - h.PL)           # closing wealth net of the lien
            return out

        h.pre, h._gn, h._year, h.post, h.receipts = pre, gn, year, post, receipts
        return h

    run = rv.run_lines(b, rate, g, np.full((T, P), ctx.gdp_g), ar.c, hook=make(), batch=False, **lam)
    V = st['phase'] + 1
    out = {}
    for w, a in acc.items():
        n = w[1] - w[0] + 1
        out[w] = {k: v.mean(axis=0) / V / (1 if k in ('lost_refunds', 'unpaid', 'wealth') else n) for k, v in a.items()}   # per line: a year's mean over households and phases; lost refunds the window's total, unpaid the balance at its end
    return run, out


def representative(env, market):
    """The untaxed representative's wealth by (phase, year): the target of the equal-wealth arms."""
    rec = {}
    walk(env, deviations('zero', 0, 1), market, free=True, record=rec)
    return rec


def pair(env, dev, market, target=None):
    """(taxed per-window measures, untaxed closing wealth) of one arm; with `target`, at equal untaxed total wealth."""
    offsets = None if target is None else {}
    _, free = walk(env, dev, market, free=True, offsets=offsets, target=target)
    _, got = walk(env, dev, market, offsets=offsets)
    for w in got:
        got[w]['wealth_free'] = free[w]['wealth']
    return got


def check_zero():
    """Zero spread reproduces the model's own walk: the driver's hook with no deviation against the unwrapped hook, and N households against one."""
    env = setup('endpoint')
    ctx, theta, b, rate, lam = env
    P = 4
    g = np.full((T, P), theta['I-D1a'] / 100.0)
    gdp_g = np.full((T, P), ctx.gdp_g)
    ar = ab.build(ctx.arm, ctx, theta, b, g, gdp_g)
    plain = rv.run_lines(b, rate, g, gdp_g, ar.c, hook=ar.make(), batch=False, **lam)
    mine, one = walk(env, deviations('zero', 0, 1))
    four, many = walk(env, deviations('zero', 0, P))
    keys = ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D', 'payers', 'assessed')
    for k in keys:
        assert np.array_equal(plain[k][:, 0], mine[k][:, 0]), f'{k}: the driver differs from the model at zero spread'
        assert np.allclose(four[k], plain[k], rtol=1e-12, atol=1e-12), f'{k}: {P} households differ from the model'
    for w in WINDOWS:
        for k in MEASURES:
            assert np.allclose(one[w][k], many[w][k], rtol=1e-12, atol=1e-12), f'{k}: one and {P} households differ at zero spread'
    m = market_paths(ctx, theta, 3)                                                    # the market backdrop against the model's own per-path arm (`paths: true`)
    pa = ab.build({**ctx.arm, 'paths': True}, ctx, theta, b, m[0], np.full((T, 3), ctx.gdp_g))
    plain = rv.run_lines(b, rate, m[0], np.full((T, 3), ctx.gdp_g), pa.c, hook=pa.make(), batch=False, **lam)
    mine, _ = walk(env, deviations('zero', 0, 1), m)
    for k in keys:
        assert np.allclose(mine[k], plain[k], rtol=1e-12, atol=1e-12), f'{k}: the market backdrop differs from the model at zero spread'
    print(f'zero spread: equal to the model on {keys}, fixed gains and market paths')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--smoke', action='store_true')
    ap.add_argument('--out', default='out')
    ap.add_argument('--households', type=int, default=1000)
    ap.add_argument('--market', type=int, nargs=2, default=(40, 100), metavar=('PATHS', 'HOUSEHOLDS'))
    ap.add_argument('--workers', type=int, default=1)                               # the reusable workflow passes it; the cells run one after another
    a = ap.parse_args()
    check_zero()
    if a.smoke:
        t = time.time()
        env = setup('area')
        mk = market_paths(env[0], env[1], 2)
        got = pair(env, deviations('persistent', 5.5, 10), mk, representative(env, mk))
        rep = pair(env, deviations('zero', 0, 1), mk)
        for w in WINDOWS:
            assert np.allclose(got[w]['wealth_free'], rep[w]['wealth_free'], rtol=1e-6), 'equal-wealth arm: untaxed wealth differs from the representative'
            print(f"years {w}: total wealth, GBP bn: representative {(env[2].adults_k * rep[w]['wealth']).sum():,.0f}, households {(env[2].adults_k * got[w]['wealth']).sum():,.0f}")
        print(f'smoke: one market cell of 2 paths x 10 households, {time.time() - t:.0f} s')
        return
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for rule in ('endpoint', 'area'):
        env = setup(rule)
        ctx, theta, b = env[:3]
        M, K = a.market
        for back, mk, N in (('fixed', None, a.households), ('market', market_paths(ctx, theta, M), K)):
            cells = [(kind, sd, N) for kind, sd, _ in ARMS] + [(kind, sd, 2 * N) for kind, sd in (('persistent', 5.5), ('yearly', 8.0))]     # the last two: does doubling the households move the figures?
            target = representative(env, mk)
            for kind, sd, n in cells:
                for match, tg in (('', None), (', equal wealth', target)):
                    if match and kind == 'zero':
                        continue
                    t = time.time()
                    for w, per in pair(env, deviations(kind, sd, n), mk, tg).items():
                        for i, label in enumerate(b.labels):
                            rows.append(dict(rule=rule, backdrop=back, spread=kind + match, sd=sd, households=n, years=f'{w[0]}-{w[1]}', line=label, adults_k=float(b.adults_k[i]), wealth_m=float(b.wealth[i]),
                                             **{k: float(per[k][i]) for k in (*MEASURES, 'wealth_free')}))
                    print(f'{rule} {back} {kind}{match} {sd} x{n}: {time.time() - t:.0f} s', flush=True)
    with open(out / 'cells.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    (out / 'meta.json').write_text(json.dumps(dict(spec=SPEC, T=T, households=a.households, market=list(a.market), seed=SEED, arms=ARMS, child=CHILD, w_min_m=float(setup('endpoint')[2].w_min)), indent=1))


if __name__ == '__main__':
    main()
