"""556c: what the spread within groups does to the retirement year. ANALYSIS ONLY, no model change. A side study on 508c's central cells: each of the model's 14 lines becomes N household types (same opening balances, unequal shares), whose returns
differ for life and are redrawn for the heir, and the model's own walk, fund and council run on the longer line axis. The mean untaxed wealth of a line's types equals the representative's (550c's equal wealth), by death phase, year and path.
    python results/556c-spread-retirement/run.py --check                      # zero spread equals the model's own cell; small (--paths, --horizon)
    python results/556c-spread-retirement/run.py --cost --sd 5.5 --types 10   # one full cell: time and peak memory

Choices of this driver (to be stated in the report):
- The anchor and the cohort cap act on a line as a whole, its types together; a type's deviation is added inside them. Applied type by type, the cap would take back every high return.
- Ten types with shares 10, 15, 15, 15, 15, 10, 10, 6, 3, 1% bottom to top; an heir's draw has the model's 0.13 slope on the parent's, by weighted projection (not 550c's reshuffle, which unequal shares do not allow).
- The equal-wealth step moves a line's return by at most 25 points a year. Where no return can move the line (only pension and debt left), the line-year is counted and its gap reported.
- The fund's public ledger keeps the group's class returns. Distribution measures (burden_*, refund_over_*) count lines and are not comparable with the unsplit cell.
"""
import argparse
import importlib.util
import json
import os
import resource
import sys
import time
from dataclasses import replace
from pathlib import Path
from statistics import NormalDist

os.environ['WDT_PHASE_BATCH'] = '0'                                              # one book a death phase: the hook tells the phases apart
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('s508', ROOT / 'results' / '508c-new-design' / 'run.py')
S = importlib.util.module_from_spec(spec)
sys.modules['s508'] = S
spec.loader.exec_module(S)
E = S.E
ENGINE_SETUP = E.setup

SEED, CHILD, LIFE = 556, 0.13, 30                                                # I-W2b: slope of a child's return fixed effect on the parent's
SPREAD = ('property', 'net_financial', 'physical')                               # pension is pooled, as 550c
CLASSES = ('property', 'net_financial', 'physical', 'pension')
SHARES = {10: (.10, .15, .15, .15, .15, .10, .10, .06, .03, .01)}                # the types' population shares, bottom to top: more in the top tail
SPEC = dict(sd=0.0, types=1)                                                     # sd in percentage points a year; types 1: the model as it is


def shares(N):
    return np.array(SHARES.get(N, np.full(N, 1.0 / N)))


def deviations(sd, N, gens):
    """(gens, N) return deviations, fractions. The first row is the mean of a normal in each share's slice, rescaled to a weighted mean of 0 and SD of sd; an heir's row is CHILD x the parent's plus a fresh draw, with the same mean and SD."""
    p = shares(N)
    if sd == 0.0 or N == 1:
        return np.zeros((gens, N))
    edge = np.r_[0.0, np.cumsum(p)]
    pdf = lambda u: 0.0 if u <= 1e-12 or u >= 1 - 1e-12 else NormalDist().pdf(NormalDist().inv_cdf(u))
    unit = lambda x: (x - p @ x) / np.sqrt(p @ (x - p @ x) ** 2)
    a = [unit(np.array([(pdf(lo) - pdf(hi)) / (hi - lo) for lo, hi in zip(edge, edge[1:])]))]
    rng = np.random.default_rng(SEED)
    for _ in range(gens - 1):
        z = unit(rng.standard_normal(N))
        z = unit(z - (p @ (z * a[-1])) * a[-1])                                  # no weighted correlation with the parent, so the slope is exactly CHILD
        a.append(CHILD * a[-1] + np.sqrt(1.0 - CHILD ** 2) * z)
    return np.array(a) * sd / 100.0


def split(b, N):
    """The base with every line repeated N times, its people and wealth in the types' shares; per-adult figures unchanged."""
    LINES[0], ADULTS[0] = len(b.labels), np.asarray(b.adults_k, float)
    p = np.tile(shares(N), len(b.labels))
    r = lambda x: np.repeat(x, N)
    return replace(b, labels=tuple(x for x in b.labels for _ in range(N)), band=tuple(x for x in b.band for _ in range(N)), households_k=r(b.households_k) * p, adults_k=r(b.adults_k) * p,
                   weights=r(b.weights) * p, wealth_bn=r(b.wealth_bn) * p, wealth=r(b.wealth), income=r(b.income), liquid=r(b.liquid), V0={k: r(v) for k, v in b.V0.items()})


def untaxed(x, *a, **k):
    return np.zeros(np.shape(x))


def install():
    """Wrap the runner's base, arm and walk. Once, after the model is importable."""
    from model_v3.core import revenue as rv
    from model_v3.runner import arm as ab, line_growth as lg, runner as rn, switches as sw
    shaped, build, walk = rn.shaped, ab.build, rv.run_lines
    PHASE = {}                                                                   # the books of the walk in hand, in the order they start: death phase 0, 1, ...

    def d10_pension(base, comp, wd):                                             # the model's takes the tail lines by position (from the tenth); here by label
        w = {r['band']: r['value'] for r in wd if r['variable'] == 'wealth_total'}
        tail = np.array([x in ab.TAKES_D10 for x in base.labels])
        return ab.comp_share(comp, 'D10', 'pension') * w['D10'] * w['all'] / sum(w[f'D{i}'] for i in range(1, 11)) / base.adults_k[tail].sum()
    ab.d10_pension = d10_pension

    def run_lines(*a, **k):
        PHASE.clear()
        return walk(*a, **k)
    rv.run_lines = run_lines

    SCEN = [None]                                                                # the gains line_anchor's measurement of the line is run with: no spread on those
    returns, year0, cap0 = ab.returns, ab.HouseholdHook._year, lg.cap

    def new_returns(pos, g):
        out = returns(pos, g)
        if g is GN.get(id(g)):
            SCEN[0] = out
        return out
    ab.returns = new_returns

    def added(q, k, d):
        """d on class k's gain; a debt earns 0% either way (arm.returns)."""
        return np.where((q[k] < 0) & (k != 'physical'), 0.0, d)

    def new_year(h, q, inc, sav, acc, gn):
        """The innermost household year, inside the anchor and the cap: each type's deviation, less the line's offset, on the spread classes. `record` collects the line's mean wealth by (phase, year); `target` solves the offsets."""
        cur = getattr(h, 'spread', None)
        if not cur or q is not h.q or gn is SCEN[0]:
            return year0(h, q, inc, sav, acc, gn)
        N, M, key, offsets, target, record = (cur[k] for k in ('N', 'P', 'key', 'offsets', 'target', 'record'))
        p = shares(N)
        mean = lambda out: (sum(out[0][k] for k in CLASSES).reshape(M, -1, N) * p).sum(axis=2)
        run = lambda d: year0(h, q, inc, sav, acc, {k: v + added(q, k, d) if k in SPREAD else v for k, v in gn.items()})
        if target is not None:                                                   # the step is linear in the gains, so one difference gives the offset
            w0 = mean(run(cur['d']))
            slope = (w0 - mean(run(cur['d'] - 0.01))) / 0.01
            want = np.divide(w0 - target[key], slope, out=np.zeros_like(w0), where=np.abs(slope) > 1e-12)
            want = np.where(np.abs(w0 - target[key]) <= 1e-12 * np.abs(target[key]), 0.0, want)      # already equal up to rounding: move nothing (at zero spread, every line)
            offsets[key] = np.clip(want, -MAX_OFFSET, MAX_OFFSET)
            cur['d'] = cur['d'] - np.repeat(offsets[key], N, axis=1).reshape(-1)
        res = run(cur['d'])
        if target is not None:
            gap = np.abs(mean(res) - target[key])
            off = gap > 1e-6 * np.maximum(np.abs(target[key]), 1.0)
            free = (np.abs(want) < MAX_OFFSET) & (np.abs(slope) > 1e-9)          # where a return within the bound can move the line, it must be matched
            assert not np.any(off & free), f'equal wealth not reached where a return can move it, {key}: {gap.max()}'
            UNMET['line_years'] += int(off.sum())                                # a line with next to nothing but pension and debt left (the bottom lines, late): counted, never hidden
            UNMET['of'] += off.size
            UNMET['gap'] += float((gap * off * ADULTS[0]).sum())
            UNMET['wealth'] += float((np.abs(target[key]) * ADULTS[0]).sum())
        if record is not None:
            record[key] = mean(res)
        return res
    ab.HouseholdHook._year = new_year

    def new_cap(q, q1, acct, adults):
        """338c's cohort cap on the line as a whole (its types together), so that one factor lowers every type of a line and the spread stays."""
        N = 1 if len(adults) == LINES[0] else SPEC['types']          # the representative walk has the unsplit lines
        if N == 1:
            return cap0(q, q1, acct, adults)
        p, two = shares(N), np.ndim(q['pension']) == 2
        flat = lambda x: np.asarray(x, float).T.ravel() if two else np.asarray(x, float)      # the untaxed path carries (lines, paths)
        line = lambda x: (flat(x).reshape(-1, N) * p).sum(axis=1)
        a, b = ({k: line(v[k]) for k in CLASSES} for v in (q, q1))
        z = np.zeros_like(a['pension'])
        capped, _ = cap0(a, b, dict(dNW=z, CG=z), adults.reshape(-1, N).sum(axis=1))
        W1 = sum(b.values())
        f = np.repeat(np.where(W1 != 0, sum(capped[k] for k in CLASSES) / np.where(W1 != 0, W1, 1.0), 1.0), N)
        f = f.reshape(-1, len(adults)).T if two else f
        dd = (1.0 - f) * sum(q1[k] for k in CLASSES)
        return {k: (v * f if k in CLASSES else v) for k, v in q1.items()}, {**acct, 'dNW': acct['dNW'] - dd, 'CG': acct['CG'] - dd}
    lg.cap = new_cap

    def hooked(h, N, dev, offsets, target=None, record=None):
        """The household hook told each type's deviation and the line's offset, year by year. The growth the kernel is given carries them too (the route units' price), the year's closing total unchanged."""
        pre, cur = h.pre, {}
        GN[id(h.gn)] = h.gn

        def new_pre(book, t, g):
            if id(book) not in PHASE:
                PHASE[id(book)] = (len(PHASE), book)
            ph, V = PHASE[id(book)][0], h.V
            end = int(np.ceil((ph % V + 1) * LIFE / V))                          # the phase's first death
            d = np.tile(dev[0 if t <= end else 1 + (t - end - 1) // LIFE], book.n // N)
            if offsets is not None and target is None:
                d = d - np.repeat(offsets[ph, t], N, axis=1).reshape(-1)
            cur.update(d=d, key=(ph, t), P=book.n // len(h.st['income']), N=N, offsets=offsets, target=target, record=record)
            h.spread = cur
            g_n, share = pre(book, t, g)
            d, q = cur['d'], h.q                                                 # (the solving walk has lowered d by now)
            N0 = sum(q[k] for k in CLASSES[:3])
            extra = np.divide(sum(added(q, k, d) * q[k] for k in SPREAD), N0, out=np.zeros_like(N0), where=np.abs(N0) > 1e-12)
            gp = np.broadcast_to(g, book.n)
            book.asset_p = book.asset_p * ((1.0 + gp + d) / (1.0 + gp))          # the price of a share paid in tax moves with the household's own return
            return g_n + extra, (1.0 + g_n) * (1.0 + share) / (1.0 + g_n + extra) - 1.0
        h.pre = new_pre
        return h

    def new_build(arm, ctx, theta, base, g=None, gdp_g=None):
        ar, N = build(arm, ctx, theta, base, g, gdp_g), SPEC['types']
        if N == 1 or g is None:
            return ar
        dev = deviations(SPEC['sd'], N, 2 + np.shape(g)[0] // LIFE)
        kw = sw.phase_kw(ctx.arm)
        V = kw.get('n_phase', 6)
        lam = {**rn.env_of(ctx, theta).lam, **kw}
        lam.pop('threshold_path', None)
        one = split_back(base, N)
        key = (np.asarray(g).tobytes(), np.asarray(gdp_g).tobytes(), SPEC['sd'], N, ctx.arm.get('saving'), ctx.arm.get('regime'))
        if CACHE.get('key') != hash(key):
            t0 = time.time()
            rep, offsets = {}, {}
            for b, n, kwargs, a in ((one, 1, dict(record=rep), None), (base, N, dict(target=rep), offsets)):
                arm_ = ar if n == N else build(arm, ctx, theta, b, g, gdp_g)
                h = hooked(arm_.make(), n, np.zeros((len(dev), 1)) if n == 1 else dev, a, **kwargs)
                h.V = V
                run_lines(b, untaxed, g, gdp_g, arm_.c, hook=h, batch=False, **lam)
            CACHE.update(key=hash(key), offsets=offsets)
            print(f"556c: equal-wealth offsets solved in {time.time() - t0:.0f} s; {UNMET['line_years']} of {UNMET['of']} line-years not matched, their gap {UNMET['gap'] / max(UNMET['wealth'], 1e-12):.2e} of all lines' wealth", flush=True)

        def make():
            h = hooked(ar.make(), N, dev, CACHE['offsets'])
            h.V = V
            return h
        return replace(ar, make=make)

    def split_back(b, N):
        """The unsplit base of a split one (the first type of each line stands for the line)."""
        i = np.arange(0, len(b.labels), N)
        s = lambda x: x[i]
        tot = lambda x: x.reshape(-1, N).sum(axis=1)
        return replace(b, labels=tuple(b.labels[j] for j in i), band=tuple(b.band[j] for j in i), households_k=tot(b.households_k), adults_k=tot(b.adults_k), weights=tot(b.weights), wealth_bn=tot(b.wealth_bn),
                       wealth=s(b.wealth), income=s(b.income), liquid=s(b.liquid), V0={k: s(v) for k, v in b.V0.items()})

    rn.shaped = lambda ctx, theta, ratio: split(shaped(ctx, theta, ratio), SPEC['types']) if SPEC['types'] > 1 else shaped(ctx, theta, ratio)
    ab.build = new_build


CACHE = {}
UNMET = dict(line_years=0, of=0, gap=0.0, wealth=0.0)                            # line-years (by phase and path) the equal-wealth step could not match; their gap and all lines' wealth, people-weighted
ADULTS = [None]                                                                  # the model's lines' adults
MAX_OFFSET = 0.25                                                                # the most the equal-wealth step moves a line's return, either way, a year
LINES = [0]                                                                      # the model's lines before the split
GN = {}                                                                          # the hooks' own scenario gains, by id


def widen_account_check():
    """The household step checks that the account closes, to 1e-8 of the year's change. At a large balance a small change is less than one rounding step of the balance (seen in an S2 slice: net worth 7.8e7, change 1.7, gap 1.8e-8),
    so the study also allows 1e-12 of the opening net worth. Only the check is widened: no number changes."""
    import inspect
    from model_v3.core import household as hh
    src = inspect.getsource(hh.household_step)
    old, new = 'np.maximum(1.0, np.abs(dnw))', 'np.maximum(np.maximum(1.0, np.abs(dnw)), 1e-4 * np.abs(nw0))'
    if new in src:
        return
    assert src.count(old) == 1, "the model's account check has changed"
    exec(compile(src.replace(old, new), hh.__file__, 'exec'), hh.__dict__)


def setup(*a, **k):
    R = ENGINE_SETUP(*a, **k)
    install()
    widen_account_check()
    return R


def cells():
    """508c's two central cells under each assessment rule (554c's two levers are added here once it is merged)."""
    return [c for c in S.core_cells() if c['arm508'] in ('area', 'endpoint') and c['cell'].split('|')[1:] and c['cell'].split('|')[-1] in S.S.CENTRALS and c['cell'].split('|')[1] == S.S.T.POLICY]


SPREADS, TYPES, PATHS, SLICES = (0.0, 3.0, 5.5, 7.0), 10, 1000, 8          # S2: one seed's 1,000 paths in slices (10 types need about 1.5 GB plus 0.063 GB a path); SD 0 is the model's own cell
METER = {}                                                                       # per path: refunds lost to the caps by years 100 and the end, and the unpaid balances at the end (GBP bn)


def meter():
    """Read the book's running totals off every hook of the walk (nothing is walked differently). A line's figure is GBP m an adult: times its thousands of adults it is GBP bn."""
    from model_v3.runner import arm as ab
    build = ab.build

    def metered(arm, ctx, theta, base, g=None, gdp_g=None):
        ar = build(arm, ctx, theta, base, g, gdp_g)
        if g is None:
            return ar
        T, adults, V = np.shape(g)[0], np.asarray(base.adults_k, float), METER['V']

        def make():
            h = ar.make()
            receipts = h.receipts

            def read():
                out = receipts()
                book = h.book
                t = int(book.t)
                if t in (100, T):
                    for key, v in (('lost', book.lost_refund), ('unpaid', book.unpaid_B + book.unpaid_D)):
                        x = (np.broadcast_to(v, book.n).reshape(-1, len(adults)) * adults).sum(axis=1) / V
                        METER[f'{key}_{"end" if t == T else "y100"}'] = METER.get(f'{key}_{"end" if t == T else "y100"}', 0.0) + x
                return out
            h.receipts = read
            return h
        return replace(ar, make=make)
    ab.build = metered


def jobs():
    """(cell, spread, first path, paths) of S2: both central scenarios under both rules, each spread, in slices; then the representative unsliced (spread -1), which shows what slicing itself does.
    A slice is not a part of the 1,000-path run: the council acts on medians over the paths of its own run. Spread and representative are sliced alike."""
    n = PATHS // SLICES
    return [(c, sd, k * n, n) for c in cells() for sd in SPREADS for k in range(SLICES)] + [(c, -1.0, 0, PATHS) for c in cells()]


# pooled as path-weighted means over the slices: each is a mean or a share over paths
MEANS = ('tier1_paths_pct', 'tier2_paths_pct', 'unpaid_refund_paths_pct', 'backstop_paths_pct', 'management_failure_paths_pct', 'unpaid_D_bn', 'floor_written_off_bn_p50')


def study(a):
    R = setup(a.out, 0, a.horizon)
    meter()
    job = R.job
    c, sd, first, n = jobs()[a.group]
    n = a.paths or n
    R.job = lambda *x, **k: job(*x, **{**k, 'a': first, 'n': n})
    METER.update(V=c['nph'])
    row, _, raw, seconds = run_cell(c, E.SEEDS[0], max(sd, 0.0), TYPES if sd > 0 else 1)
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'], float)
    T, P = gdp.shape
    assert P == n, (P, n)
    cols, _, _ = E.ENV['record'].read(r, raw.thr, E.ENV['NOW']['ctx'].thr, E.ENV['NOW']['ctx'].levy)
    hk = E.ENV['got']['hk']
    six = np.asarray(R.AR.summary_functions()['times'](hk.time(1.0, list(hk.names)[:6]), R.H), float)
    m = np.asarray(r['M1a'], float)
    lien = np.asarray(raw.run['ledger']['rec']['bal'], float)
    per = dict(retired_year=np.asarray(cols['retired_year'], float), six_year=six, shortfall_peak=np.asarray(cols['shortfall_peak_pct_gdp'], float))
    for y in (100, T):
        if y <= T:
            tag = 'end' if y == T else 'y100'
            per[f'fund_{tag}'] = 100.0 * np.asarray(f['stock'], float)[y - 1] / gdp[y - 1]
            per[f'lien_{tag}'] = lien[y - 1]
            per[f'lost_{tag}'], per[f'unpaid_{tag}'] = METER[f'lost_{tag}'], METER[f'unpaid_{tag}']
    for lo, hi in ((1, 30), (31, 100), (101, T)):
        if lo <= hi <= T:
            per[f'receipts_y{lo}_{hi}'] = m[lo - 1:hi].mean(axis=0)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    head = dict(arm=c['arm508'], scenario=c['cell'].split('|')[-1], sd=sd, first=first, paths=P, horizon=T)
    with open(out / 'paths.csv', 'w') as fh:
        fh.write(','.join((*head, *per)) + '\n')
        for i in range(P):
            fh.write(','.join([str(v) for v in head.values()] + [f'{per[k][i]:.6g}' for k in per]) + '\n')
    got = dict(**head, **{k: row[k] for k in MEANS if k in row}, unmet=dict(UNMET), seconds=round(seconds), peak_rss_gb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1048576, 2))
    (out / 'row.json').write_text(json.dumps(got))
    print(json.dumps(got), flush=True)


def run_cell(c, seed, sd, types):
    SPEC.update(sd=sd, types=types)
    t = time.time()
    _, row, ser, err = E.work((0, dict(c, seed=seed)))
    if err:
        sys.exit(err)
    raw = E.ENV['got']['raw']
    return row, ser, raw, time.time() - t


SKIP = ('seconds', 'block_seconds', 'peak_rss_gb')                               # costs, not results


BY_LINE = ('burden_', 'refund_over_', 'paying_', 'paths_any_payment_')            # read line by line, not summed: percentiles interpolated between lines' mid-points move when a line is split, and counts of lines paying more than nothing or than income flip on rounding. Not compared, nor reported


def differ(a, b, name):
    """The result columns of two cells that differ."""
    out = []
    for k in a:
        if k not in SKIP and not k.startswith(BY_LINE):
            x, y = a[k], b[k]
            if not (x == y if isinstance(x, (str, bool)) else np.allclose(x, y, rtol=1e-8, atol=2e-6, equal_nan=True)):
                out.append(f'{name} {k}: {x} != {y}')
    return out


def close(was, now):
    """Equal up to rounding: within 1e-8 of the largest size the series reaches on its path (by year 300 the fund is billions of billions, and its sums over ten times the lines round differently), and 1e-6."""
    was, now = np.asarray(was, float), np.asarray(now, float)
    if not np.array_equal(np.isfinite(was), np.isfinite(now)) or not np.array_equal(was[~np.isfinite(was)], now[~np.isfinite(now)], equal_nan=True):
        return False
    x, y = (np.where(np.isfinite(v), v, 0.0) for v in (was, now))
    return bool(np.all(np.abs(x - y) <= 1e-6 + 1e-8 * np.abs(x).max(axis=0, keepdims=True))) if x.ndim else bool(abs(x - y) <= 1e-6 + 1e-8 * abs(x))


def check(a):
    setup(a.out, a.paths, a.horizon)
    bad = []
    for c in cells():
        row, ser, raw, s0 = run_cell(c, E.SEEDS[0], 0.0, 1)
        run = {k: np.array(v) for k, v in raw.run.items() if isinstance(v, np.ndarray)}
        fund = {k: np.array(v) for k, v in raw.r['fund'].items() if isinstance(v, np.ndarray)}
        row1, ser1, raw1, s1 = run_cell(c, E.SEEDS[0], 0.0, a.types)
        assert len(raw1.base.labels) == len(raw.base.labels) * a.types, 'the walk did not take the types'
        found = [f'{c["cell"]}: {name} {k} differs' for name, was, now in (('walk', run, raw1.run), ('fund', fund, raw1.r['fund'])) for k, v in was.items() if not close(v, now[k])]
        found += differ(row, row1, c['cell'])
        for x, y in zip(ser, ser1):
            found += differ(x, y, f'{c["cell"]} year {x["year"]}')
        bad += found
        print('\n'.join(found) if found else f'zero spread equals the model: {c["cell"]}: {len(run)} walk and {len(fund)} fund arrays, {len(row)} row columns, {len(ser)} series years ({s0:.0f} s model, {s1:.0f} s with {a.types} types)', flush=True)
        if a.one:
            break
    assert not bad, f'{len(bad)} differences at zero spread, listed above'


def cost(a):
    """One cell: the model as it is (--types 1) or with the spread. The unsplit cell is the comparison."""
    setup(a.out, a.paths, a.horizon)
    c = next(x for x in cells() if x['arm508'] == 'area')
    row, _, _, s = run_cell(c, E.SEEDS[0], a.sd, a.types)
    got = dict(cell=c['cell'], sd=a.sd if a.types > 1 else 0.0, types=a.types, paths=row['paths'], horizon=row['horizon'], seconds=round(s), peak_rss_gb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1048576, 2), unmet=UNMET,
               retired_year_p50=row['retired_year_p50'], receipts_pct_gdp_y1_30=row['receipts_pct_gdp_y1_30'])
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / 'cost.json').write_text(json.dumps(got))
    print(json.dumps(got), flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--cost', action='store_true')
    ap.add_argument('--study', action='store_true')
    ap.add_argument('--group', type=int, default=0, help='study: which job of jobs()')
    ap.add_argument('--one', action='store_true', help='check: the first cell only')
    ap.add_argument('--sd', type=float, default=5.5)
    ap.add_argument('--types', type=int, default=10)
    ap.add_argument('--paths', type=int, default=0)
    ap.add_argument('--horizon', type=int, default=0)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--out', default='out')
    a = ap.parse_args()
    assert a.check + a.cost + a.study == 1, 'name one of --check, --cost, --study'
    (check if a.check else cost if a.cost else study)(a)
