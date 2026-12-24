"""223c: the 221c part A scripts (copied, so that outputs land here), run on the model after the two fixes; `new_charges` is added. Part A text follows.

221c part A: the grid walk that fails identity I1 on household market paths. A diagnostic: it reads the model and changes no model file; `probe` patches the hook inside this process only.

Run from the repository root, with NPY_DISABLE_CPU_FEATURES=X86_V4:
    python -I results/234c-household-headline/part_a.py repro                 the failing walk at 50 and 200 paths
    python -I results/234c-household-headline/part_a.py trace                 the failing line, year by year (writes trace.csv)
    python -I results/234c-household-headline/part_a.py probe                 the same walk with a settlement remainder inside the model's own floor treated as zero
    python -I results/234c-household-headline/part_a.py survey N [point ...]  every grid schedule at N paths: failures and the states that lead to them (writes survey_N.csv)
    python -I results/234c-household-headline/part_a.py classify N            each failing walk of survey_N.csv: the failing line's history and the probe (writes failures_N.csv)
    python -I results/234c-household-headline/part_a.py compare N [point ...]  what the probe changes in the walks that pass (writes compare_N.csv)
    python -I results/234c-household-headline/part_a.py charges N [point ...]  how often the refund step charges the family, with `paths` off and on (writes charges_N.csv)
    python -I results/234c-household-headline/part_a.py headline DIR          today's rough run with the refund step as it is and held at zero or above (writes headline.csv; run files in DIR)
All walks: the tornado's innovation stream, switches off, GDP paths off, `paths` on (except the fixed-gains setting of `charges`).
"""
import sys

sys.path.insert(0, 'model')
from model_v3 import run as RUN  # noqa: E402  (imports numerics before numpy)
import csv                       # noqa: E402
import json                      # noqa: E402
from dataclasses import replace  # noqa: E402
from pathlib import Path         # noqa: E402
from types import SimpleNamespace  # noqa: E402
import numpy as np               # noqa: E402
from model_v3.core import kernel as K  # noqa: E402
from model_v3.runner import arm as ab, sweeps as S  # noqa: E402

HERE = Path(__file__).resolve().parent
R, rt = RUN.R, RUN.rt
H = ab.HouseholdHook
SPEC = dict(k_ln=2.0, tau_0=0.04, tau_m=0.9, ratio=0.25)
FLOOR, NEAR = 1e-12, 1e-9            # FLOOR: the model's own (arm.py `dead`, `reconcile`); NEAR: this script's band just above it
g = RUN.setup(SimpleNamespace(size='quick', arm='household', point=list(RUN.POINTS), paths=200, o1e_draws=0))


def walk(spec, n, point='median_mid', paths=True):
    saving, regime = RUN.POINTS[point]
    ctx = replace(g.ctx, arm=dict(arm='household', inputs=g.inp, saving=saving, regime=regime, **({'paths': True} if paths else {})))
    eps = rt.streams(RUN.SEED)['tornado_crn'].standard_normal((R.T, n))
    p = R.paths(eps, *(ctx.centre[R.RET[k]] for k in ('mean', 'sd', 'phi')))
    return R.core_run(ctx, ctx.centre, spec, p, np.full(p.shape, ctx.gdp_g))


def net(hook):
    """The non-pension total the unit book must equal: the classes less the part of the lien netted from the units (arm.py `_check`)."""
    return hook._n(hook.q) - (hook.PL - hook.PK)


class Watch:
    """Patches the hook for one walk: counts the states that precede a failure and keeps the failing line."""

    def __init__(self):
        self.c = dict(collapsed_price=0, near_floor_alive=0, dead_lien_writeoff=0, writeoff_max=0.0, units_max=0.0, residual_max=0.0)
        self.fail = None

    def __enter__(self):
        w, c = self, self.c
        self.orig = {k: getattr(H, k) for k in ('pre', 'post', 'settle', '_year', '_check')}
        o = self.orig

        def pre(h, book, t, gr):
            out = o['pre'](h, book, t, gr)
            wo = np.broadcast_to(h.wo, book.n)
            c['dead_lien_writeoff'] += int((wo > 0).sum())
            c['writeoff_max'] = max(c['writeoff_max'], float(wo.max()))
            return out

        def year(h, q, *a):
            if q is getattr(h, 'q', None) and hasattr(h, 'PL'):                     # the call in `pre` (not the untaxed or comparator paths)
                n0 = np.abs(net(h))
                c['near_floor_alive'] += int(((n0 > FLOOR) & (n0 <= NEAR)).sum())
            return o['_year'](h, q, *a)

        def post(h, book, fl):
            o['post'](h, book, fl)
            c['residual_max'] = max(c['residual_max'], float(np.abs(h.account()['residual']).max()))
            c['units_max'] = max(c['units_max'], float(max(np.abs(x['f']).max() for x in book.R.values())))

        def settle(h, book):
            fam = book.family_true().copy() if np.any(h.PL) else None
            due = np.broadcast_to(h.PL, book.n) > 0
            out = o['settle'](h, book)
            if fam is not None:
                n1 = np.abs(net(h))
                c['collapsed_price'] += int((due & (fam != 0) & (n1 > 0) & (n1 <= FLOOR)).sum())     # a rescale of every price by a rounding remainder over the family value
            return out

        def check(h, book):
            try:
                o['_check'](h, book)
            except ValueError:
                n, fam = net(h), book.family_true()
                tol = np.maximum(1e-7, 1e-9 * np.abs(n))
                i = int(np.argmax(np.abs(fam - n) / tol))
                labels = len(h.st['income'])
                w.fail = dict(path=i // labels, line=i % labels, year=len(h.gh), family=float(fam[i]), total=float(n[i]), gap=float(abs(fam[i] - n[i])), tolerance=float(tol[i]))
                raise

        H.pre, H.post, H.settle, H._year, H._check = pre, post, settle, year, check
        return self

    def __exit__(self, *exc):
        for k, v in self.orig.items():
            setattr(H, k, v)
        return False


def attempt(spec, n, point='median_mid'):
    with Watch() as w:
        try:
            walk(spec, n, point)
            return w, ''
        except ValueError as e:
            return w, str(e)


def repro():
    for n in (50, 200):
        w, err = attempt(SPEC, n)
        print(f'{n} paths: ' + (f'FAILS: {err}' if err else 'passes'))
        if w.fail:
            print(' ', w.fail, f"gap over tolerance {w.fail['gap'] / w.fail['tolerance']:.2g}")


def trace():
    w, err = attempt(SPEC, 200)
    f = w.fail
    if not f:
        sys.exit('the walk passes: nothing to trace')
    i, rows, state = f['path'] * 14 + f['line'], [], dict(book=0, hook=None)
    o = {k: getattr(H, k) for k in ('_start', 'pre', 'post', 'reconcile', 'settle', '_restart')}

    def snap(h, book, tag):
        if book.n <= i:
            return
        routes = {r: x for r, x in book.R.items()}
        rows.append(dict(book=state['book'], year=len(h.gh), step=tag, total=float(net(h)[i]), family=float(book.family_true()[i]),
                         **{k: float(h.q[k][i]) for k in ab.CLASSES}, lien=float(h.PL[i]), lien_netted=float(np.broadcast_to(h.PK, book.n)[i]),
                         **{f'units_{r}': float(x['f'][i]) for r, x in routes.items()}, **{f'price_{r}': float(x['V'][i]) for r, x in routes.items()}))

    def start(h, book):
        state['book'] += 1
        o['_start'](h, book)

    def pre(h, book, t, gr):
        out = o['pre'](h, book, t, gr)
        snap(h, book, 'pre')
        return out

    def wrap(name):
        def run(h, book, *a):
            out = o[name](h, book, *a)
            snap(h, book, name.strip('_'))
            return out
        return run

    def restart(h, book, want):
        if book.n > i and want[i]:
            snap(h, book, 'restart_in')
        out = o['_restart'](h, book, want)
        if book.n > i and want[i]:
            snap(h, book, 'restart_out')
        return out

    H._start, H.pre, H._restart = start, pre, restart
    for name in ('post', 'reconcile', 'settle'):
        setattr(H, name, wrap(name))
    try:
        walk(SPEC, 200)
    except ValueError:
        pass
    bad = max(r['book'] for r in rows)
    rows = [r for r in rows if r['book'] == bad]
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with (HERE / 'trace.csv').open('w', newline='') as fh:
        out = csv.DictWriter(fh, keys, lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
    labels = g.ctx.cache[SPEC['ratio']].labels
    print(f"phase {bad}, path {f['path']}, line {labels[f['line']]}; settlements in years {sorted({r['year'] for r in rows if r['step'] == 'settle'})}; {len(rows)} rows in trace.csv")
    show = [k - 1 for k, r in enumerate(rows) if r['step'] == 'settle' and r['year'] in (66, 96)]          # the row before each settlement
    show += [k for k, r in enumerate(rows) if (r['year'], r['step']) in ((38, 'post'), (66, 'settle'), (67, 'restart_out'), (96, 'settle'), (97, 'restart_out'))]
    for k in sorted(show):
        r = rows[k]
        print(f"year {r['year']:3} {r['step']:11} total {r['total']:.6g} family {r['family']:.6g} price A {r['price_A']:.4g} units A {r['units_A']:.4g} units Cv {r.get('units_Cv', 0):.4g}")


def history(spec, n, point, i, book_no):
    """The failing line's settlements that collapsed its price, its largest units and its state at the last `pre` (before the year's flow)."""
    o = {k: getattr(H, k) for k in ('_start', 'post', 'settle', '_year')}
    h_ = dict(book=0, collapsed=[], units_max=0.0)

    def start(h, book):
        h_['book'] += 1
        o['_start'](h, book)

    def post(h, book, fl):
        o['post'](h, book, fl)
        if h_['book'] == book_no:
            h_['units_max'] = max(h_['units_max'], float(max(abs(x['f'][i]) for x in book.R.values())))

    def settle(h, book):
        due = h_['book'] == book_no and np.broadcast_to(h.PL, book.n)[i] > 0
        before = float(book.family_true()[i]) if due else 0.0
        o['settle'](h, book)
        if due and before != 0 and 0 < abs(net(h)[i]) <= FLOOR:
            h_['collapsed'].append((len(h.gh), float(net(h)[i]), before))

    def year(h, q, *a):
        out = o['_year'](h, q, *a)
        if h_['book'] == book_no and q is getattr(h, 'q', None) and hasattr(h, 'PL'):
            h_.update(n0=float(net(h)[i]), fam0=float(h.book.family_true()[i]), n1=float(h._n(out[0])[i]))
        return out

    H._start, H.post, H.settle, H._year = start, post, settle, year
    try:
        attempt(spec, n, point)
    finally:
        for k, v in o.items():
            setattr(H, k, v)
    return h_


def classify(n):
    """Every walk that fails in survey_N.csv: the failing line's history, and the same walk under the probe."""
    with (HERE / f'survey_{n}.csv').open() as fh:
        bad = [r for r in csv.DictReader(fh) if r['result'] == 'fails']
    rows = []
    for r in bad:
        spec = {k: float(r[k]) for k in ('k_ln', 'tau_0', 'tau_m', 'ratio')}
        i = int(r['fail_path']) * 14 + int(r['fail_line'])
        books, o = [0], H._start
        H._start = lambda h, book: (books.__setitem__(0, books[0] + 1), o(h, book))[1]
        try:
            attempt(spec, n, r['point'])                     # the phase the walk stops in
        finally:
            H._start = o
        h = history(spec, n, r['point'], i, books[0])
        after = probe(spec, n, r['point'], quiet=True)
        year, left, fam = h['collapsed'][0] if h['collapsed'] else ('', '', '')
        rows.append(dict(point=r['point'], paths=n, **spec, path=r['fail_path'], line=g.ctx.cache[spec['ratio']].labels[int(r['fail_line'])], phase=books[0], fail_year=r['fail_year'], gap=r['fail_gap'], tolerance=r['fail_tolerance'],
                         collapse_year=year, total_left=left, family_before=fam, units_max=h['units_max'], total_before_year=h.get('n0'), family_before_year=h.get('fam0'), probe=after or 'passes'))
    with (HERE / f'failures_{n}.csv').open('w', newline='') as fh:
        out = csv.DictWriter(fh, list(rows[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
    for r in rows:
        print({k: (f'{v:.4g}' if isinstance(v, float) else v) for k, v in r.items() if k not in ('paths', 'tau_0')})


FLOWS = ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D')


def compare(n, points):
    """Every walk that passes both ways: the largest difference the probe makes to any year-and-path flow, in billions (writes compare_N.csv)."""
    rows, o = [], H.settle
    for point in points:
        for spec in S.grid(g.lv):
            try:
                a = walk(spec, n, point).run
                H.settle = zeroed(o, dict(n=0))
                try:
                    b = walk(spec, n, point).run
                finally:
                    H.settle = o
            except ValueError:
                rows.append(dict(point=point, paths=n, **spec, largest_gap_bn='', largest_flow_bn='', flow='', note='a walk fails'))
                continue
            gaps = {k: float(np.abs(a[k] - b[k]).max()) for k in FLOWS}
            k = max(gaps, key=gaps.get)
            rows.append(dict(point=point, paths=n, **spec, largest_gap_bn=gaps[k], largest_flow_bn=float(max(np.abs(a[x]).max() for x in FLOWS)), flow=k, note=''))
    with (HERE / f'compare_{n}.csv').open('w', newline='') as fh:
        out = csv.DictWriter(fh, list(rows[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
    both = [r for r in rows if not r['note']]
    top = max(both, key=lambda r: r['largest_gap_bn'])
    print(f"{n} paths: {len(both)} walks pass both ways; the probe changes a flow by more than 1e-6 bn in {sum(r['largest_gap_bn'] > 1e-6 for r in both)}; largest change {top['largest_gap_bn']:.3g} bn "
          f"({top['flow']}, {top['point']}, tau_m {top['tau_m']} k_ln {top['k_ln']} ratio {top['ratio']})")


def zeroed(o, seen):
    """`settle` with the probe: the price a remainder inside the floor would set is set to 0, as an exact zero sets it."""
    def settle(h, book):
        due = np.broadcast_to(getattr(h, 'PL', 0.0), book.n) > 0
        out = o(h, book)
        zero = due & (np.abs(net(h)) <= FLOOR)
        seen['n'] += int(zero.sum())
        for x in book.R.values():
            x.update({k: np.where(zero, 0.0, x[k]) for k in ('V', 'dd', 'Wp', 'ppu')})
        return out
    return settle


def refund_step(count, clamp):
    """kernel._refund_cash with a count of the lines where it returns a negative refund (a charge on the family); `clamp` (a probe) holds the refund at zero or above."""
    def run(book, fl, r, rest):
        x = book.R[r]
        stake = x['s'] * x['V']
        if book.ledger is not None:
            tot = sum(y['s'] * y['V'] for y in book.R.values())
            stake = np.where(tot > 0, sum(book.ledger.values()) * stake / np.where(tot > 0, tot, 1.0), 0.0)
        val = np.minimum(np.minimum(rest, book.E_cash), stake)
        low = val < -1e-9
        if low.any():
            count['line_years'] += int(low.sum())
            count['largest'] = max(count['largest'], float(-val.min()))
            led = np.broadcast_to(0.0 if book.ledger is None else sum(book.ledger.values()), val.shape)          # no ledger (the legacy arm): nothing to split
            count['ledger_below_zero'] += int((low & (val == stake) & (led < 0)).sum())          # the state's account for the line is negative
            count['route_share_below_zero'] += int((low & (val == stake) & (led >= 0)).sum())    # it is not: the route's share of it is (its state units x price are negative)
        if clamp:
            val = np.maximum(val, 0.0)
        book.lost_refund = book.lost_refund + (rest - val)
        u = K._div(val, x['V'])
        K._move(book, fl, r, -u)
        book.E_cash = book.E_cash - val
        K._credit(book, fl, r, -val)
    return run


def charges(n, points):
    """Every grid walk under three settings: how often the refund step charges the family, and what holding it at zero or above changes in the flows (writes charges_N.csv)."""
    rows, orig, settle = [], K._refund_cash, H.settle
    for setting in ('fixed gains (run default)', 'paths', 'paths, remainder probe'):
        for point in points:
            for spec in S.grid(g.lv):
                runs, counts = [], []
                for clamp in (False, True):
                    count = dict(line_years=0, largest=0.0, ledger_below_zero=0, route_share_below_zero=0)
                    K._refund_cash = refund_step(count, clamp)
                    if setting.endswith('probe'):
                        H.settle = zeroed(settle, dict(n=0))
                    try:
                        runs.append(walk(spec, n, point, paths=setting != 'fixed gains (run default)').run)
                    except ValueError:
                        runs.append(None)
                    finally:
                        K._refund_cash, H.settle = orig, settle
                    counts.append(count)
                a, b = runs
                ok = a is not None and b is not None
                rows.append(dict(setting=setting, point=point, paths=n, **spec, walk_fails=a is None, line_years=counts[0]['line_years'], largest_charge_m=counts[0]['largest'], ledger_below_zero=counts[0]['ledger_below_zero'], route_share_below_zero=counts[0]['route_share_below_zero'],
                                 tax_bn=float(a['tax'].sum()) if a is not None else '', tax_held_bn=float(b['tax'].sum()) if b is not None else '',
                                 largest_gap_bn=max(float(np.abs(a[k] - b[k]).max()) for k in FLOWS) if ok else ''))
    with (HERE / f'charges_{n}.csv').open('w', newline='') as fh:
        out = csv.DictWriter(fh, list(rows[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
    for setting in dict.fromkeys(r['setting'] for r in rows):
        r = [x for x in rows if x['setting'] == setting]
        both = [x for x in r if x['largest_gap_bn'] != '']
        share = [100 * (x['tax_bn'] / x['tax_held_bn'] - 1) for x in both]
        print(f"{setting:26} {n} paths: walks with a charge {sum(x['line_years'] > 0 for x in r)} of {len(r)}; line-years {sum(x['line_years'] for x in r)} (account below zero {sum(x['ledger_below_zero'] for x in r)}, route share below zero {sum(x['route_share_below_zero'] for x in r)}); largest charge {max(x['largest_charge_m'] for x in r):.3g} m per adult; "
              f"flows changed by over 1e-6 bn in {sum(x['largest_gap_bn'] > 1e-6 for x in both)}; total tax against held-at-zero {min(share):+.3g}% to {max(share):+.3g}%")


def headline(out):
    """The rough headline run as it is today (fixed class gains; points median_mid and min_mid) with the refund step as it is and held at zero or above: the cells that differ."""
    orig, docs = K._refund_cash, {}
    for name, clamp in (('as_is', False), ('held', True)):
        K._refund_cash = refund_step(dict(line_years=0, largest=0.0, ledger_below_zero=0, route_share_below_zero=0), clamp)
        try:
            RUN.main(['--size', 'rough', '--arm', 'household', '--point', 'median_mid', '--point', 'min_mid', '--run-date', '2026-01-01', '--out', f'{out}/{name}'])
        finally:
            K._refund_cash = orig
        docs[name] = json.loads(next(Path(f'{out}/{name}').glob('*.json')).read_text())['outputs']
    rows = []
    for oid, entry in docs['as_is'].items():
        for a, b in zip(entry.get('cells', []), docs['held'][oid].get('cells', [])):
            for k, v in a.items():
                if k in ('p10', 'mean', 'p90', 'lo', 'hi') and isinstance(v, (int, float)) and v != b.get(k):
                    key = ' '.join(f'{x}={a[x]}' for x in a if x not in ('p10', 'mean', 'p90', 'lo', 'hi'))
                    rows.append(dict(output=oid, cell=key, field=k, as_is=v, held=b.get(k)))
    with (HERE / 'headline.csv').open('w', newline='') as fh:
        w = csv.DictWriter(fh, ['output', 'cell', 'field', 'as_is', 'held'], lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    total = sum(len(e.get('cells', [])) for e in docs['as_is'].values())
    changed = {(r['output'], r['cell']) for r in rows}
    print(f"{len(changed)} of {total} cells differ, in outputs {sorted({r['output'] for r in rows})}")


def probe(spec=SPEC, n=200, point='median_mid', quiet=False):
    o, seen = H.settle, dict(n=0)
    H.settle = zeroed(o, seen)
    try:
        w, err = attempt(spec, n, point)
    finally:
        H.settle = o
    if quiet:
        return err[:8]
    print(f"probe, {n} paths: {'FAILS: ' + err if err else 'passes'}; line settlements that left a total within the floor {seen['n']}; largest units {w.c['units_max']:.3g}; largest account residual {w.c['residual_max']:.2g}")


def survey(n, points):
    rows = []
    for point in points:
        for spec in S.grid(g.lv):
            w, err = attempt(spec, n, point)
            rows.append(dict(point=point, paths=n, **spec, result='fails' if err else 'passes', **w.c,
                             **{f'fail_{k}': (w.fail or {}).get(k, '') for k in ('path', 'line', 'year', 'gap', 'tolerance')}, error=err[:60]))
    with (HERE / f'survey_{n}.csv').open('w', newline='') as fh:
        out = csv.DictWriter(fh, list(rows[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
    for point in points:
        r = [x for x in rows if x['point'] == point]
        bad = [x for x in r if x['result'] == 'fails']
        print(f"{point:12} {n} paths: {len(bad)} of {len(r)} schedules fail; walks with a collapsed price {sum(x['collapsed_price'] > 0 for x in r)}, with a line alive just above the floor "
              f"{sum(x['near_floor_alive'] > 0 for x in r)}, with a dead-line lien write-off {sum(x['dead_lien_writeoff'] > 0 for x in r)}; largest account residual {max(x['residual_max'] for x in r):.2g}")
        for x in bad:
            print(f"    fails: tau_m {x['tau_m']} k_ln {x['k_ln']} ratio {x['ratio']}, path {x['fail_path']} line {x['fail_line']} year {x['fail_year']}, gap {x['fail_gap']:.3g} against {x['fail_tolerance']:.1g}")


def new_charges(n, points):
    """On the fixed model: per grid walk, the line-years where the refund step has a negative stake (what the old step charged as a refund below zero; now held at 0), the refunds it lost, and the total tax (writes new_charges_N.csv). Settings: fixed gains and paths."""
    rows, orig = [], K._refund_cash
    for setting in ('fixed gains (run default)', 'paths'):
        for point in points:
            for spec in S.grid(g.lv):
                c = dict(neg_stake=0, ledger_below_zero=0, route_share_below_zero=0, neg_ecash=0)

                def run(book, fl, r, rest, c=c):
                    x = book.R[r]
                    stake = x['s'] * x['V']
                    led = np.broadcast_to(0.0 if book.ledger is None else sum(book.ledger.values()), stake.shape)
                    if book.ledger is not None:
                        tot = sum(y['s'] * y['V'] for y in book.R.values())
                        stake = np.where(tot > 0, sum(book.ledger.values()) * stake / np.where(tot > 0, tot, 1.0), 0.0)
                    low = np.minimum(np.minimum(rest, book.E_cash), stake) < -1e-9
                    c['neg_stake'] += int(low.sum())
                    c['ledger_below_zero'] += int((low & (led < 0)).sum())
                    c['route_share_below_zero'] += int((low & (led >= 0)).sum())
                    c['neg_ecash'] += int((np.asarray(book.E_cash) < -1e-9).sum())
                    return orig(book, fl, r, rest)
                K._refund_cash = run
                try:
                    a = walk(spec, n, point, paths=setting != 'fixed gains (run default)').run
                    err = ''
                except ValueError as e:
                    a, err = None, str(e)[:60]
                finally:
                    K._refund_cash = orig
                rows.append(dict(setting=setting, point=point, paths=n, **spec, walk_fails=a is None, error=err, **c, tax_bn=float(a['tax'].sum()) if a is not None else ''))
    with (HERE / f'new_charges_{n}.csv').open('w', newline='') as fh:
        out = csv.DictWriter(fh, list(rows[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
    for setting in dict.fromkeys(r['setting'] for r in rows):
        r = [x for x in rows if x['setting'] == setting]
        print(f"{setting:26} {n} paths: walks failing {sum(x['walk_fails'] for x in r)}; walks with a negative stake {sum(x['neg_stake'] > 0 for x in r)} of {len(r)}; line-years {sum(x['neg_stake'] for x in r)} (account below zero {sum(x['ledger_below_zero'] for x in r)}, route share below zero {sum(x['route_share_below_zero'] for x in r)}); negative envelope line-years {sum(x['neg_ecash'] for x in r)}")


def wo_probe(n, points):
    """223c item 3 (148c's account residual): on the fixed model, at every line-year with a lien write-off `wo` in `pre` (a dead line), the account residual against `wo`: how many have residual 0 (the floor term offsets `wo`) and how many have residual = wo (a pure omission), split by whether the line restarted (the floor added nothing). Prints; writes wo_probe.csv."""
    rows, o, o_restart = [], H.post, H._restart
    for point in points:
        for spec in S.grid(g.lv):
            c = dict(restarts=0, restart_tiny_price=0, wo_lines=0, res_zero=0, res_is_wo=0, other=0, restart_res_is_wo=0, restart_res_zero=0, restart_other=0, norestart_res_zero=0, norestart_res_is_wo=0, norestart_other=0, res_max=0.0, wo_max=0.0)

            def post(h, book, fl, c=c):
                o(h, book, fl)
                res = np.abs(np.broadcast_to(h.account()['residual'], book.n))
                wo = np.broadcast_to(h.wo, book.n)
                m = wo > 1e-12
                restart = np.broadcast_to(h.fl, book.n) == 0
                zero, iswo = res <= 1e-9, np.abs(res - wo) <= 1e-9
                c['res_max'] = max(c['res_max'], float(res.max()))
                c['wo_max'] = max(c['wo_max'], float(wo.max()))
                c['wo_lines'] += int(m.sum())
                for key, sel in (('', m), ('restart_', m & restart), ('norestart_', m & ~restart)):
                    c[key + 'res_zero'] += int((sel & zero).sum())
                    c[key + 'res_is_wo'] += int((sel & iswo & ~zero).sum())
                    c[(key + 'other') if key else 'other'] += int((sel & ~zero & ~iswo).sum())
            def restart(h, book, want, c=c):
                tot = sum(x['V'] for r, x in book.R.items() if r != 'Cv')
                c['restarts'] += int(np.broadcast_to(want, book.n).sum())
                c['restart_tiny_price'] += int((want & (tot > 0) & (tot <= 1e-12)).sum())              # a restart at a price the dead-price test (<= 0) keeps although it is inside the floor
                return o_restart(h, book, want)
            H.post, H._restart = post, restart
            try:
                walk(spec, n, point)
            except ValueError as e:
                c['error'] = str(e)[:60]
            finally:
                H.post, H._restart = o, o_restart
            rows.append(dict(point=point, paths=n, **spec, **c))
    with (HERE / 'wo_probe.csv').open('w', newline='') as fh:
        out = csv.DictWriter(fh, list(dict.fromkeys(k for r in rows for k in r)), lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
    keys = ('restarts', 'restart_tiny_price', 'wo_lines', 'res_zero', 'res_is_wo', 'other', 'restart_res_zero', 'restart_res_is_wo', 'restart_other', 'norestart_res_zero', 'norestart_res_is_wo', 'norestart_other')
    print({k: sum(r[k] for r in rows) for k in keys}, 'largest residual', max(r['res_max'] for r in rows), 'largest wo', max(r['wo_max'] for r in rows), 'walks failing', sum('error' in r for r in rows))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'survey':
        survey(int(sys.argv[2]), sys.argv[3:] or list(RUN.POINTS))
    elif cmd == 'wo_probe':
        wo_probe(int(sys.argv[2]), sys.argv[3:] or list(RUN.POINTS))
    elif cmd == 'new_charges':
        new_charges(int(sys.argv[2]), sys.argv[3:] or list(RUN.POINTS))
    elif cmd == 'headline':
        headline(sys.argv[2])
    elif cmd == 'charges':
        charges(int(sys.argv[2]), sys.argv[3:] or list(RUN.POINTS))
    elif cmd == 'compare':
        compare(int(sys.argv[2]), sys.argv[3:] or list(RUN.POINTS))
    elif cmd == 'classify':
        classify(int(sys.argv[2]))
    elif cmd in ('repro', 'trace', 'probe'):
        dict(repro=repro, trace=trace, probe=probe)[cmd]()
    else:
        sys.exit(__doc__)
