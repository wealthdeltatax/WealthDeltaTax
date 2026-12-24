"""280c S1: why line 10 still fails the every-line test under the ruled tolerance (relative 1e-12 in `kernel.assess`). Runs on Actions (.github/workflows/dust-trace.yml):
  python -I results/278c-batch-dependence/trace_280c.py --out out
Setting as tol_280c.py (the copied parts are its CANDS['rel'], go, rel): route A's price of line 10 times 1 + 4.4e-16 at year 45, every path and phase, council and parallel, 200 paths, seed 20261118. The tolerance is inserted into `assess` in memory; the model on disk is not changed.
Pass 1 finds the paths that fail the bar. Pass 2 records, for those paths only, every `assess` call in both runs and reports where the two runs part: the first call at which the declared inputs, the allocation shares, the fallback, the set of routes counted as dust and the balances after the call differ."""
import sys, os, json, argparse, importlib.util, inspect

ap = argparse.ArgumentParser()
ap.add_argument('--out', required=True)
ap.add_argument('--setting', default='council,parallel')
ap.add_argument('--line', type=int, default=10)
ap.add_argument('--max-paths', type=int, default=8)
ARGS = ap.parse_args()
sys.path.insert(0, 'model')
sys.argv = ['x', 'checks']

import numpy as np
from model_v3.core import kernel as K


def load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


L, P, YEAR, BUMP = 14, 200, 45, 1.0 + 4.4e-16
TOL = '1e-12 * (W_new + W_prev)'
MARK = '    up = delta > 0.0\n'
THR = (1e-12, 1e-9, 1e-6, 1e-3, 1e-1)
os.environ['WDT_PHASE_BATCH'] = '1'                      # one walk shape, so a line of a path can be addressed (278c: the phase loop gives the same bytes)

src = inspect.getsource(K.assess)
assert src.count(MARK) == 1 and 'np.abs(v) < ' not in src, 'the module already has a tolerance, or the marker moved'
ns = {}
exec(compile(src.replace(MARK, f'    d = {{r: np.where(np.abs(v) < {TOL}, 0.0, v) for r, v in d.items()}}\n' + MARK), 'assess-rel', 'exec'), K.__dict__, ns)
ASSESS = ns['assess']
K.assess = ASSESS

m = load('run268', 'results/268c-council-scenario/run.py')
from model_v3.runner import arm

RULES = {'council': (m.COUNCIL, 15), 'parallel': ({}, 5)}
PRE = arm.HouseholdHook.pre


def go(setting, bump=False, paths=()):
    """One run; returns the (T, P) arrays and, for each path in `paths`, the record of every assess call."""
    council, x = RULES[setting]
    state, log = dict(t=0), {j: [] for j in paths}

    def pre(self, book, t, g):
        state['t'] = int(t)
        if bump and t == YEAR:
            V = book.R['A']['V'].copy().reshape(-1, P, L)
            assert V.shape[0] == 10
            V[:, :, ARGS.line] *= BUMP
            book.R['A']['V'] = V.reshape(-1)
        return PRE(self, book, t, g)

    def assess(book, rate_fn, idx, Wn=None, Wp=None):
        if not paths:
            return ASSESS(book, rate_fn, idx, Wn, Wp)
        routes, n = list(book.routes), book.n
        full = lambda v: np.broadcast_to(np.asarray(v, float), n).copy()
        wn = {r: full(Wn[r] if Wn is not None else book.R[r]['f'] * book.R[r]['dd']) for r in routes}
        wp = {r: full(Wp[r] if Wp is not None else book.R[r]['Wp']) for r in routes}
        lien = book.b_mode == 'lien' and 'B' in book.R
        adj_n, adj_p = (full(book.LB), full(book.LBp)) if lien else (0.0, 0.0)
        pen, penp = full(book.pen), full(book.penp)
        fl = ASSESS(book, rate_fn, idx, Wn, Wp)
        # the allocation, as `assess` forms it (the same lines, repeated here only to record them)
        W_new = np.maximum(sum(wn.values()) + pen - adj_n, 0.0)
        W_prev = np.maximum(sum(wp.values()) + penp - adj_p, 0.0)
        delta = W_new - W_prev
        d = {r: wn[r] - wp[r] for r in routes}
        if lien:
            d['B'] = d['B'] - (adj_n - adj_p)
        tol = 1e-12 * (W_new + W_prev)
        dust = {r: (np.abs(d[r]) < tol) & (d[r] != 0.0) for r in routes}
        dz = {r: np.where(np.abs(d[r]) < tol, 0.0, d[r]) for r in routes}
        w = {r: np.where(delta > 0.0, np.maximum(dz[r], 0.0), np.where(delta < 0.0, np.maximum(-dz[r], 0.0), 0.0)) for r in routes}
        tot = sum(w.values())
        fb = (tot <= 0.0) & (delta != 0.0) & ((pen != 0.0) | (penp != 0.0))
        w = {r: np.where(fb, np.maximum(wn[r], 0.0), w[r]) for r in routes}
        tot = sum(w.values())
        share = {r: np.where(tot > 0.0, w[r] / np.where(tot > 0.0, tot, 1.0), 0.0) for r in routes}
        arr = dict(W_new=W_new, W_prev=W_prev, delta=delta, L=full(fl.L), pen=pen, penp=penp, fallback=fb.astype(float), tol=tol)
        for r in routes:
            arr.update({f'd.{r}': d[r], f'dust.{r}': dust[r].astype(float), f'share.{r}': share[r],
                        f'after_value.{r}': full(book.R[r]['f'] * book.R[r]['V']), f'after_f.{r}': full(book.R[r]['f'])})
        caller = sys._getframe(1).f_code.co_name
        for j in paths:
            log[j].append((state['t'], caller, {k: v.reshape(-1, P, L)[:, j, :].copy() for k, v in arr.items()}, routes))
        return fl

    arm.HouseholdHook.pre, K.assess = pre, assess
    try:
        ctx, th, gr, gd = m.context(20261118, 200)
        m.set_sit('a', ctx)
        raw = m.ct.core(ctx, {**th, 'I-D7a': m.LEVY}, gr[:, slice(0, P)], gd[:, slice(0, P)], x, council=dict(council), adv=None)
    finally:
        arm.HouseholdHook.pre, K.assess = PRE, ASSESS
    return dict(receipts=np.array(raw.r['M1a']), refunds=np.array(raw.run['refund']), L=np.array(raw.r['fund']['L'])), log


def rel(a, b):
    r = np.abs(a - b) / np.maximum(np.maximum(np.abs(a), np.abs(b)), 1e-12)
    return np.where(np.isnan(r), 0.0, r)


def parts(a, b):
    """Where the two records of one path first differ, per measure; each event with the line's whole record in both runs at that call and at the call before."""
    assert [x[:2] for x in a] == [x[:2] for x in b], 'the call sequences differ'
    events, series = {}, {}

    def line_of(i, k, ln):
        return dict(year=a[i][0], caller=a[i][1], base={q: float(v[k, ln]) for q, v in a[i][2].items()}, bumped={q: float(v[k, ln]) for q, v in b[i][2].items()})

    def note(name, i, value, mask_or_value):
        if name in events:
            return
        k, ln = (int(z) for z in mask_or_value)
        rows = a[i][2]['W_new'].shape[0]
        prev = next((h for h in range(i - 1, -1, -1) if a[h][2]['W_new'].shape[0] == rows), None)     # not every call has the same phase rows: the last earlier one that does
        events[name] = dict(call_index=i, year=a[i][0], caller=a[i][1], rows=rows, phase_row=k, line=ln, value=float(value[k, ln]), at=line_of(i, k, ln), before=None if prev is None else line_of(prev, k, ln))

    for i, ((t, _, u, routes), (_, _, v, _)) in enumerate(zip(a, b)):
        scale = np.maximum.reduce([np.abs(u['W_new']), np.abs(u['W_prev']), np.abs(v['W_new']), np.abs(v['W_prev']), np.full(u['W_new'].shape, 1e-6)])
        material = np.maximum(np.abs(u['L']), np.abs(v['L'])) > 1e-9 * scale
        inputs = np.maximum(np.abs(u['W_new'] - v['W_new']), np.abs(u['W_prev'] - v['W_prev'])) / scale
        tax = np.abs(u['L'] - v['L']) / scale
        after = np.maximum.reduce([np.abs(u[f'after_value.{r}'] - v[f'after_value.{r}']) for r in routes]) / scale
        share = np.where(material, np.maximum.reduce([np.abs(u[f'share.{r}'] - v[f'share.{r}']) for r in routes]), 0.0)
        flip = np.where(material, (u['fallback'] != v['fallback']).astype(float), 0.0)
        dust = np.where(material, np.maximum.reduce([(u[f'dust.{r}'] != v[f'dust.{r}']).astype(float) for r in routes]), 0.0)
        sign = np.where(material, (np.sign(u['delta']) != np.sign(v['delta'])).astype(float), 0.0)
        worst = lambda x: np.unravel_index(np.argmax(x), x.shape)
        for name, x, thresholds in (('inputs', inputs, THR), ('tax', tax, THR), ('after', after, THR), ('share', share, (1e-9, 1e-6, 1e-1)), ('fallback_differs', flip, (0.5,)), ('dust_set_differs', dust, (0.5,)), ('delta_sign_differs', sign, (0.5,))):
            for h in thresholds:
                if x.max() > h:
                    note(f'{name}>{h:g}', i, x, worst(x))
        s = series.setdefault(t, dict(inputs=0.0, tax=0.0, after=0.0, share=0.0))
        for name, x in (('inputs', inputs), ('tax', tax), ('after', after), ('share', share)):
            s[name] = max(s[name], float(x.max()))
    return dict(events=dict(sorted(events.items(), key=lambda kv: kv[1]['call_index'])), by_year=series)


os.makedirs(ARGS.out, exist_ok=True)
stored = json.load(open('results/278c-batch-dependence/tol280_stress_none_a9_a12_rel_council_parallel.json'))
res, md = {}, [f'# 280c S1: trace of line {ARGS.line} under relative 1e-12', '']
for setting in ARGS.setting.split(','):
    base, _ = go(setting)
    pert, _ = go(setting, bump=True)
    r = {k: rel(base[k], pert[k]) for k in base}
    got = {k: dict(max_rel_year100=float(v[99].max()), max_rel_any_year=float(v.max()), paths_over_1e6_year100=int((v[99] > 1e-6).sum()), paths_over_0p1pct_any_year=int((v > 1e-3).any(axis=0).sum())) for k, v in r.items()}
    fail = (r['receipts'][99] > 1e-6) | (r['receipts'] > 1e-3).any(axis=0) | (r['refunds'] > 1e-3).any(axis=0)
    worst = np.maximum(r['receipts'].max(axis=0), r['refunds'].max(axis=0))
    order = [int(j) for j in np.argsort(-worst)]
    paths = ([j for j in order if fail[j]] or order[:2])[:ARGS.max_paths]
    _, la = go(setting, paths=paths)
    _, lb = go(setting, bump=True, paths=paths)
    out = dict(failing_paths=[int(j) for j in np.nonzero(fail)[0]], traced=paths, measured=got,
               stored={k: {q: stored[f'rel | {setting}'][str(ARGS.line)][k][q] for q in got[k]} for k in got}, paths={})
    md += [f'## {setting}', '', f'Failing paths: {out["failing_paths"]}. Traced: {paths}.', '', '| figure | | year 100 max | any year max | paths over 1e-6 | paths over 0.1% |', '|---|---|---:|---:|---:|---:|']
    for k in got:
        for name in ('measured', 'stored'):
            md.append(f'| {k} | {name} | ' + ' | '.join(f'{x:.3g}' for x in out[name][k].values()) + ' |')
    for j in paths:
        p = parts(la[j], lb[j])
        p['years_over'] = {k: [int(t) + 1 for t in np.nonzero(r[k][:, j] > 1e-3)[0]] for k in ('receipts', 'refunds')}
        p['year100'] = {k: float(r[k][99, j]) for k in r}
        out['paths'][j] = p
        md += ['', f'### path {j}', '', f'Years over 0.1%: {p["years_over"]}. Year 100: {p["year100"]}.', '', '| event | year | call | phase | line | value |', '|---|---:|---|---:|---:|---:|']
        md += [f'| {name} | {e["year"]} | {e["caller"]} | {e["phase_row"]} | {e["line"]} | {e["value"]:.3g} |' for name, e in p['events'].items()]
        first = next((n for n in ('share>0.1', 'share>1e-06', 'fallback_differs>0.5', 'inputs>0.001') if n in p['events']), None)
        if first:
            e = p['events'][first]
            md += ['', f'`{first}` at year {e["year"]}: the line in both runs', '', '| field | base | bumped |', '|---|---:|---:|']
            md += [f'| {q} | {v:.17g} | {e["at"]["bumped"][q]:.17g} |' for q, v in e['at']['base'].items()]
    res[setting] = out
    json.dump(res, open(f'{ARGS.out}/trace.json', 'w'), indent=1)
    open(f'{ARGS.out}/tables.md', 'w').write('\n'.join(md) + '\n')
    print(setting, json.dumps(dict(failing=out['failing_paths'], measured=got)), flush=True)
