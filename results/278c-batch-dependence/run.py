"""278c: why a household-arm path depends on the other paths of its batch. ANALYSIS ONLY: nothing under `model/` changes; the candidate fix is patched in memory here.
Runs the 268c council (situation a, x 15, scenario none, seed 20261118, the first 200 paths of a 200-path draw). Run by hand from the repo root:
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/278c-batch-dependence/run.py all
Stages: repro (path alone, in 100, in 200), trace (the first call at which one path's values differ), growth (how that difference grows), jump (the assessment where it grows), dust (what is left with sub-1e-9 route changes zeroed), counts (paths that differ, today and with the gate made per line or per path),
pins (the same without the council, and how far a candidate moves one fixed batch), pinned (the move tripwire's four household cases under each candidate, in memory).
`--path N` sets the traced path (default 59, the 268c example). Output: JSON in this directory."""
import sys, json, argparse, importlib.util, os, subprocess

ap = argparse.ArgumentParser()
ap.add_argument('stage', choices=('repro', 'trace', 'growth', 'jump', 'dust', 'counts', 'pins', 'pinned', 'all'))
ap.add_argument('--path', type=int, default=59)
ap.add_argument('--out', default='results/278c-batch-dependence')
ARGS = ap.parse_args()
sys.path.insert(0, 'model')
sys.argv = ['x', 'checks']
spec = importlib.util.spec_from_file_location('run268', 'results/268c-council-scenario/run.py')
m = importlib.util.module_from_spec(spec)
sys.modules['run268'] = m
spec.loader.exec_module(m)
import numpy as np
from model_v3.core import kernel as K, pension_lien as pl
from model_v3.runner import arm

N, L, X = 200, 14, 15
TODAY = arm.HouseholdHook.settle
ROUTE_KEYS = ('V', 'dd', 'Wp', 'ppu')


def per_line(self, book):
    """The candidate fix: `HouseholdHook.settle` unchanged for a line with a lien; a line without one keeps its prices, `pen` and `penp` (today it is rewritten whenever any other line of the call has a lien)."""
    if not np.any(self.PL):
        return
    keep_where(self, book, np.broadcast_to(self.PL, book.n) > 0)


def keep_where(self, book, due):
    """Today's `settle`, then prices, `pen` and `penp` of the lines outside `due` put back."""
    old = {(r, k): x[k] for r, x in book.R.items() for k in ROUTE_KEYS}
    pen, penp = book.pen, book.penp
    TODAY(self, book)
    for r, x in book.R.items():
        for k in ROUTE_KEYS:
            x[k] = np.where(due, x[k], old[r, k])
    book.pen, book.penp = np.where(due, book.pen, pen), np.where(due, book.penp, penp)
    self._check(book)


def per_path(self, book):
    """The smaller candidate: the same gate asked once for each path's 14 lines (in one phase), which is what a path run alone does today. A path with no lien of its own is left alone."""
    if not np.any(self.PL):
        return
    n_lines = len(self.st['income'])
    own = np.repeat((np.broadcast_to(self.PL, book.n) != 0).reshape(-1, n_lines).any(axis=1), n_lines)
    keep_where(self, book, own)


def go(a, b, council=None, x=X):
    raw, hk = m.core('a', a, b, m.COUNCIL if council is None else council, x, n_draw=N)
    return raw, m.collect(raw, hk, None)


def batches(p):
    """The three batches holding path p: alone, its 100, the 200. Each with the path's column."""
    lo = 100 * (p // 100)
    return {'alone': (p, p + 1, 0), 'in_100': (lo, lo + 100, p - lo), 'in_200': (0, N, p)}


def repro(p):
    out = {}
    for name, (a, b, j) in batches(p).items():
        raw, c = go(a, b)
        rc = np.asarray(raw.r['M1a'])[:, j]
        out[name] = dict(receipts=rc, refund=np.asarray(raw.run['refund'])[:, j], L=np.asarray(raw.r['fund']['L'])[:, j],
                         outcomes={k: float(c[k][j]) for k in ('political_failure', 'fund_failure', 'years_six', 'years_nine')})
    res = dict(path=p, year100_receipts_pct_gdp={k: float(v['receipts'][99]) for k, v in out.items()}, outcomes={k: v['outcomes'] for k, v in out.items()}, pairs={})
    for u, v in (('alone', 'in_100'), ('alone', 'in_200'), ('in_100', 'in_200')):
        row = {}
        for k in ('receipts', 'refund', 'L'):
            a, b = out[u][k], out[v][k]
            rel = np.abs(a - b) / np.maximum(np.maximum(np.abs(a), np.abs(b)), 1e-12)
            first = lambda mask: int(np.argmax(mask)) + 1 if mask.any() else None
            row[k] = dict(first_year_any_bit=first(a != b), first_year_over_0p1pct=first(rel > 1e-3), rel_diff_year100=float(rel[99]), max_rel_diff=float(rel.max()))
        res['pairs'][f'{u} vs {v}'] = row
    return res


def lines_of(v, P, j):
    """The entries of path j in a per-line array of k * P * 14 lines (k phases): (k, 14); None for anything else."""
    return v.reshape(-1, P, L)[:, j, :].copy() if isinstance(v, np.ndarray) and v.ndim == 1 and v.size and v.size % (P * L) == 0 else None


def snapshot(book, hook, P, j):
    s = {}

    def walk(prefix, o):
        if isinstance(o, dict):
            for k, v in o.items():
                walk(f'{prefix}.{k}', v)
        else:
            c = lines_of(o, P, j)
            if c is not None:
                s[prefix] = c
    for k, v in vars(book).items():
        if k != 'cap_cb':
            walk(f'book.{k}', v)
    if hook is not None:
        for k, v in vars(hook).items():
            if k not in ('book', 'st', 'gn', 'cap_cb'):
                walk(f'hook.{k}', v)
    return s


def traced(a, b, j):
    """One run with a snapshot of path j after every kernel and hook call; returns the list of (year, call, snapshot, extra)."""
    P, log, state = b - a, [], dict(t=0, hook=None)
    saved = []

    def patch(obj, name, make):
        saved.append((obj, name, getattr(obj, name)))
        setattr(obj, name, make(getattr(obj, name)))

    def hooked(name):
        def make(f):
            def g(self, book, *args):
                state['hook'] = self
                extra = {}
                if name == 'pre':
                    state['t'] = args[0]
                if name == 'settle':
                    PL = np.broadcast_to(self.PL, book.n).reshape(-1, P, L)
                    extra = dict(gate_fired=bool(np.any(self.PL)), own_lines_with_lien=int((PL[:, j] != 0).sum()), other_paths_lines_with_lien=int((PL != 0).sum() - (PL[:, j] != 0).sum()))
                log.append((state['t'], f'{name}:in', snapshot(book, self, P, j), extra))
                r = f(self, book, *args)
                log.append((state['t'], f'{name}:out', snapshot(book, self, P, j), extra))
                return r
            return g
        return make

    def kern(name):
        def make(f):
            def g(book, *args, **kw):
                r = f(book, *args, **kw)
                log.append((state['t'], name, snapshot(book, state['hook'], P, j), {}))
                return r
            return g
        return make
    for n in ('pre', 'post', 'reconcile', 'settle'):
        patch(arm.HouseholdHook, n, hooked(n))
    for n in ('grow_and_consume', 'declare', 'assess', 'rebase', 'settle_D', 'settle_B'):
        patch(K, n, kern(n))
    env = os.environ.get('WDT_PHASE_BATCH')
    os.environ['WDT_PHASE_BATCH'] = '1'                       # one walk shape for the three batches (the 200-path run would otherwise take the phase loop; step `counts` shows the two give the same bytes)
    try:
        go(a, b)
    finally:
        for obj, name, f in reversed(saved):
            setattr(obj, name, f)
        os.environ.pop('WDT_PHASE_BATCH') if env is None else os.environ.update(WDT_PHASE_BATCH=env)
    return log


def first_difference(u, v):
    for i, ((t, call, s, ex), (t2, call2, s2, ex2)) in enumerate(zip(u, v)):
        assert (t, call) == (t2, call2), ('the call sequences differ', i, t, call, t2, call2)
        bad = [k for k in s if k in s2 and s[k].shape == s2[k].shape and not np.array_equal(s[k], s2[k], equal_nan=True)]
        if bad:
            arrays = {}
            for k in bad:
                d = np.abs(s[k] - s2[k])
                at = np.unravel_index(np.nanargmax(d), d.shape)
                a, b = float(s[k][at]), float(s2[k][at])
                arrays[k] = dict(entries=int((s[k] != s2[k]).sum()), phase_row=int(at[0]), line=int(at[1]), first=a, second=b, abs_diff=abs(a - b), rel_diff=abs(a - b) / max(abs(a), abs(b), 1e-300),
                                 ulps=abs(a - b) / float(np.spacing(max(abs(a), abs(b)))))
            return dict(call_index=i, year=t, call=call, previous_call=u[i - 1][1] if i else None, gate=dict(first=ex, second=ex2), arrays=arrays)
    return None


def trace(p):
    logs = {k: traced(*v) for k, v in batches(p).items()}
    res = dict(path=p, calls={k: len(v) for k, v in logs.items()})
    for u, v in (('alone', 'in_100'), ('alone', 'in_200'), ('in_100', 'in_200')):
        res[f'{u} vs {v}'] = first_difference(logs[u], logs[v])
    arm.HouseholdHook.settle = per_line
    try:
        logs = {k: traced(*v) for k, v in batches(p).items()}
        res['with_per_line_gate'] = {f'{u} vs {v}': first_difference(logs[u], logs[v]) for u, v in (('alone', 'in_100'), ('alone', 'in_200'), ('in_100', 'in_200'))}
    finally:
        arm.HouseholdHook.settle = TODAY
    return res


def growth(p):
    """How the first difference of path p (in its 100 against in the 200) grows: the first call at which a class balance of a line differs by more than a share of that line's gross class wealth, and the seed (the factor f of `settle` on the first line)."""
    b = batches(p)
    u, v = traced(*b['in_100']), traced(*b['in_200'])
    keys = [f'hook.q.{k}' for k in ('property', 'net_financial', 'physical', 'pension')]
    out, thr = dict(path=p, milestones={}), [1e-12, 1e-9, 1e-6, 1e-3, 1e-1]
    d = first_difference(u, v)
    i, line = d['call_index'], d['arrays']['book.R.A.V']['line']
    s = u[i - 1][2]                                           # path p at `settle:in`
    fam = sum(s[f'book.R.{r}.f'] * s[f'book.R.{r}.V'] for r in ('A', 'B', 'C', 'D', 'Cv') if f'book.R.{r}.f' in s)
    tot = sum(s[f'hook.q.{k}'] for k in ('property', 'net_financial', 'physical')) - (s['hook.PL'] - s['hook.PK'])
    t, rows = d['year'], max(x[2]['book.pen'].shape[0] for x in u)                    # the phases folded into the line axis; a death of phase k falls in year ceil(k * 30 / phases) + 30 m
    out['seed'] = dict(year=t, phases=rows, phase=next(k for k in range(1, rows + 1) if t >= -(-k * 30 // rows) and (t - -(-k * 30 // rows)) % 30 == 0), line=line,
                       family_value=float(fam[0, line]), class_total=float(tot[0, line]), f_minus_1=float(tot[0, line] / fam[0, line] - 1.0))
    for (t, call, s, _), (_, _, s2, _) in zip(u, v):
        scale = np.maximum(sum(np.abs(s[k]) for k in keys if k in s), 1e-6) if keys[0] in s else None
        if scale is None:
            continue
        for k in keys:
            if s[k].shape != s2[k].shape:
                continue
            rel = np.abs(s[k] - s2[k]) / scale
            at = np.unravel_index(np.argmax(rel), rel.shape)
            for h in [h for h in thr if rel[at] > h and str(h) not in out['milestones']]:
                out['milestones'][str(h)] = dict(year=t, call=call, array=k, line=int(at[1]), first=float(s[k][at]), second=float(s2[k][at]), line_gross_wealth=float(scale[at]),
                                                 line_balances={q.split('.')[-1]: float(s[q][at]) for q in keys})
    return out


def jump(p):
    """The assessment at which the growth milestones fall: on that line, each route's declared change d, the weight the kernel gives it and whether the pension fallback applies, in the two batches."""
    b = batches(p)
    at = growth(p)['milestones']['0.001']
    orig, seen = K.assess, {}

    def run(name):
        a, e, j = b[name]
        P, state, got = e - a, dict(t=0), []
        pre = arm.HouseholdHook.pre

        def pre2(self, book, t, g):
            state['t'] = t
            return pre(self, book, t, g)

        def assess(book, rate_fn, idx, Wn=None, Wp=None):
            wn = Wn if Wn is not None else {r: book.R[r]['f'] * book.R[r]['dd'] for r in book.routes}
            wp = Wp if Wp is not None else {r: book.R[r]['Wp'].copy() for r in book.routes}
            d = {r: lines_of(wn[r] - wp[r], P, j) for r in book.routes}
            dpen = lines_of(book.pen - book.penp, P, j)
            fl = orig(book, rate_fn, idx, Wn, Wp)
            if state['t'] == at['year']:
                got.append(dict(d=d, dpen=dpen, L=lines_of(fl.L, P, j), delta=lines_of(fl.delta, P, j), n=book.n, P=P))
            return fl
        arm.HouseholdHook.pre, K.assess = pre2, assess
        os.environ['WDT_PHASE_BATCH'] = '1'
        try:
            go(a, e)
        finally:
            arm.HouseholdHook.pre, K.assess = pre, orig
            os.environ.pop('WDT_PHASE_BATCH')
        return got[0]
    u, v = run('in_100'), run('in_200')
    line = at['line']
    k = int(np.argmax([abs(u['L'][i, line] - v['L'][i, line]) + sum(abs(u['d'][r][i, line] - v['d'][r][i, line]) for r in u['d']) for i in range(u['L'].shape[0])]))
    out = dict(path=p, year=at['year'], phase_row=k, phases=int(u['L'].shape[0]), line=line)
    for name, x in (('in_100', u), ('in_200', v)):
        d = {r: float(x['d'][r][k, line]) for r in x['d']}
        delta = float(x['delta'][k, line])
        w = {r: max(-v_, 0.0) if delta < 0 else max(v_, 0.0) for r, v_ in d.items()}
        tot = sum(w.values())
        out[name] = dict(d=d, d_pension=float(x['dpen'][k, line]), delta=delta, L=float(x['L'][k, line]), weights=w, weight_total=tot, pension_fallback=bool(tot <= 0.0 and delta != 0.0),
                         shares={r: w[r] / tot for r in w} if tot > 0 else 'by declared route value (fallback)')
    return out


DUST = 1e-9


def snapping(orig):
    """`kernel.assess` with every route's declared change under `DUST` set to zero first."""
    def snapped(book, rate_fn, idx, Wn=None, Wp=None):
        Wn = Wn if Wn is not None else {r: book.R[r]['f'] * book.R[r]['dd'] for r in book.routes}
        Wp = Wp if Wp is not None else {r: book.R[r]['Wp'].copy() for r in book.routes}
        Wn = {r: np.where(np.abs(Wn[r] - Wp[r]) < DUST, Wp[r], Wn[r]) for r in book.routes}
        return orig(book, rate_fn, idx, Wn, Wp)
    return snapped


def dust():
    """Experiment, not a proposed fix: a route's declared change under 1e-9 (millions of pounds per adult) is set to zero before every assessment. How much of the sensitivity does that remove?"""
    orig = K.assess
    res = {}
    K.assess = snapping(orig)
    try:
        runs = {}
        for name, fn in (('today', TODAY), ('per_path_gate', per_path)):
            arm.HouseholdHook.settle = fn
            runs[name] = arrays_of(0, N)
            res[f'{name} + dust snapped: 200 vs 2 x 100'] = compare(*runs[name], [arrays_of(0, 100), arrays_of(100, N)])
        res['dust snapped: today vs per_path_gate, same 200 batch'] = compare(*runs['today'], [runs['per_path_gate']])
    finally:
        K.assess, arm.HouseholdHook.settle = orig, TODAY
    return res


def arrays_of(a, b):
    raw, c = go(a, b)
    return dict(receipts=np.asarray(raw.r['M1a']), refund=np.asarray(raw.run['refund']), L=np.asarray(raw.r['fund']['L'])), c


OUTCOMES = ('political_failure', 'fund_failure', 'years_six', 'years_nine', 'replaced_six', 'replaced_nine', 'D_pct_gdp', 'P14_unmet_years')


def compare(w, cw, parts):
    j = {k: np.concatenate([p[0][k] for p in parts], axis=1) for k in w}
    out = {}
    for k in w:
        rel = np.abs(w[k] - j[k]) / np.maximum(np.maximum(np.abs(w[k]), np.abs(j[k])), 1e-12)
        out[k] = dict(paths_any_bit=int((w[k] != j[k]).any(axis=0).sum()), paths_over_0p1pct_in_year100=int((rel[99] > 1e-3).sum()), paths_over_0p1pct_in_any_year=int((rel > 1e-3).any(axis=0).sum()),
                      largest_rel_diff_year100=float(rel[99].max()), first_year_any_bit=int(np.argmax((w[k] != j[k]).any(axis=1))) + 1 if (w[k] != j[k]).any() else None)
    jc = {k: np.concatenate([p[1][k] for p in parts], axis=-1) for k in cw}
    out['collected_fields_with_any_difference'] = sorted(k for k in cw if not np.array_equal(cw[k], jc[k], equal_nan=True))
    out['outcome_fields_differing'] = sorted(k for k in OUTCOMES if not np.array_equal(cw[k], jc[k], equal_nan=True))
    return out


def counts():
    res = {}
    for name, fn in (('today', TODAY), ('per_line_gate', per_line), ('per_path_gate', per_path)):
        arm.HouseholdHook.settle = fn
        whole = arrays_of(0, N)
        res[name] = {'200 vs 2 x 100': compare(*whole, [arrays_of(0, 100), arrays_of(100, N)])}
        os.environ['WDT_PHASE_BATCH'] = '1'
        res[name]['200 phase loop vs 200 phase batch'] = compare(*whole, [arrays_of(0, N)])
        os.environ.pop('WDT_PHASE_BATCH')
        alone = [arrays_of(i, i + 1) for i in range(N)]
        res[name]['200 vs 200 paths each alone'] = compare(*whole, alone)
        if name == 'today':
            res['_alone_today'] = alone
        else:
            res[name]['alone, today vs this gate'] = compare({k: np.concatenate([a[0][k] for a in res['_alone_today']], axis=1) for k in alone[0][0]},
                                                             {k: np.concatenate([a[1][k] for a in res['_alone_today']], axis=-1) for k in alone[0][1]}, alone)
    arm.HouseholdHook.settle = TODAY
    del res['_alone_today']
    return res


def pins():
    """Without the council (the model's parallel rule at x 5): does the batch still matter, and how far does each candidate move a run of one fixed batch?"""
    res, runs = {}, {}
    for name, fn in (('today', TODAY), ('per_line_gate', per_line), ('per_path_gate', per_path)):
        arm.HouseholdHook.settle = fn
        raw, c = go(0, N, council={}, x=5)
        runs[name] = (dict(receipts=np.asarray(raw.r['M1a']), refund=np.asarray(raw.run['refund']), L=np.asarray(raw.r['fund']['L'])), c)
        parts = []
        for a, b in ((0, 100), (100, N)):
            raw, c2 = go(a, b, council={}, x=5)
            parts.append((dict(receipts=np.asarray(raw.r['M1a']), refund=np.asarray(raw.run['refund']), L=np.asarray(raw.r['fund']['L'])), c2))
        res[f'{name}: 200 vs 2 x 100'] = compare(*runs[name], parts)
        if name != 'today':
            res[f'today vs {name}, same 200 batch'] = compare(*runs['today'], [runs[name]])
    arm.HouseholdHook.settle = TODAY
    return res


def pinned():
    """The expected effect on the one pinned household number set: the four cases of the move tripwire (`project/restructure/move_tripwire.py`, 20 paths), computed in memory with today's `settle` and each candidate. Nothing is captured or written to the baseline."""
    s = importlib.util.spec_from_file_location('tw', 'project/restructure/move_tripwire.py')
    tw = importlib.util.module_from_spec(s)
    s.loader.exec_module(tw)
    want = json.loads(tw.BASELINE.read_text())['checks']['evaluation']
    got = {}
    for name, fn in (('today', TODAY), ('per_path_gate', per_path), ('per_line_gate', per_line)):
        calls = dict(settle=0, fired=0, fired_with_a_path_without_a_lien=0, fired_with_a_line_without_a_lien=0)

        def counted(self, book, fn=fn, calls=calls):
            PL = np.broadcast_to(self.PL, book.n) != 0
            calls['settle'] += 1
            if PL.any():
                calls['fired'] += 1
                calls['fired_with_a_path_without_a_lien'] += int((~PL.reshape(-1, L).any(axis=1)).any())
                calls['fired_with_a_line_without_a_lien'] += int((~PL).any())
            fn(self, book)
        arm.HouseholdHook.settle = counted
        got[name] = tw.c_evaluation()
        got[name + '_calls'] = calls
    arm.HouseholdHook.settle = TODAY
    orig = K.assess
    arm.HouseholdHook.settle, K.assess = per_path, snapping(orig)
    got['per_path_gate_and_dust_snapped'], got['per_path_gate_and_dust_snapped_calls'] = tw.c_evaluation(), None
    arm.HouseholdHook.settle, K.assess = TODAY, orig
    res = {}
    for name in ('today', 'per_path_gate', 'per_line_gate', 'per_path_gate_and_dust_snapped'):
        res[name] = dict(settle_calls=got[name + '_calls'], differs_from_baseline=[f'{c}.{k}' for c, v in want.items() if isinstance(v, dict) for k in v if got[name][c][k] != v[k]],
                         differs_from_today=[f'{c}.{k}' for c, v in got['today'].items() if isinstance(v, dict) for k in v if got[name][c][k] != v[k]])
    return res


if __name__ == '__main__':
    for stage, fn in (('repro', lambda: repro(ARGS.path)), ('trace', lambda: trace(ARGS.path)), ('growth', lambda: growth(ARGS.path)), ('jump', lambda: jump(ARGS.path)), ('dust', dust), ('counts', counts), ('pins', pins), ('pinned', pinned)):
        if ARGS.stage == 'all' and stage == 'pinned':                      # a fresh process: the council stages leave their reinvestment settings in the modules, which would move the tripwire cases
            subprocess.run([sys.executable, '-I', __file__, 'pinned', '--out', ARGS.out], check=True)
        elif ARGS.stage in (stage, 'all'):
            r = fn()
            json.dump(r, open(f'{ARGS.out}/{stage}.json', 'w'), indent=1)
            print(stage, json.dumps(r, indent=1), flush=True)
