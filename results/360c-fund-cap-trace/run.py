"""360c: trace the `fund_cap` `replace` cell that ends with L 0 (350c: c 1, 2, 3, 5 all do). Analysis only: nothing here changes a default or a model file.
The tiny case is 350c's own cell machinery (results/350c-fund-middle-path/run.py `run_cell`): situation a, x 20, 50 paths, 30 years, seed 20261118, S on A2 at s 6, `promise_regime` backstop unlimited, `lines` cohort, `line_anchor` external, `fund_cap` 3 x L* with `replace`, `l_bound` 2 x GDP.
Three more cells are traced beside it: the same with `rebate` (the other use), the same with no `fund_cap` (the cell 'A2 s 6 alone'), and the same with `l_bound` off (what `l_bound` does).
Per year, the median over the 50 paths (and the first path), pounds as percent of that year's GDP: L before the release, L*, the cap c L*, the surplus X above it, what X bought (cap_cut), D (the revenue already replaced), the planned step, the pause test L >= p L*.
Usage (Actions): python -I results/360c-fund-cap-trace/run.py [--sit a|b] [--out out]. Situation a is the brief's tiny case; b is run beside it to see why `l_bound` binds more there."""
import sys, os, json, importlib.util, argparse
ap = argparse.ArgumentParser()
ap.add_argument('--out', default='out')
ap.add_argument('--sit', default='a', choices=('a', 'b'))
A_ = ap.parse_args()
OUT = A_.out
sys.argv = ['x', '--stage', A_.sit, '--smoke', '--x', '20', '--workers', '1']          # the 350c driver reads its own arguments at import: smoke is 50 paths, 30 years, one seed
sys.path.insert(0, 'model')
_s = importlib.util.spec_from_file_location('mp350', 'results/350c-fund-middle-path/run.py')
mp350 = importlib.util.module_from_spec(_s)
sys.modules['mp350'] = mp350
_s.loader.exec_module(mp350)
import numpy as np

SEED = 20261118
CELLS = {
    'replace c3 l_bound 2 (the cell)': dict(a='A2', s=6.0, sb=None, lb=2.0, cap='off', fc=3, use='replace'),
    'replace c3, l_bound off': dict(a='A2', s=6.0, sb=None, lb='off', cap='off', fc=3, use='replace'),
    'rebate c3 l_bound 2': dict(a='A2', s=6.0, sb=None, lb=2.0, cap='off', fc=3, use='rebate'),
    'no fund_cap, l_bound 2': dict(a='A2', s=6.0, sb=None, lb=2.0, cap='off', fc=None, use=None),
    'no fund_cap, l_bound off (A2 s 6 alone)': dict(a='A2', s=6.0, sb=None, lb='off', cap='off', fc=None, use=None),
}


def med(v):
    return float(np.median(np.asarray(v, float)))


def trace(name, cell):
    raw, hk, x = mp350.run_cell(cell, SEED)
    r, f = raw.r, raw.r['fund']
    g = lambda k: np.asarray(f[k], float)
    gdp = np.asarray(r['gdp'], float)
    T, P = gdp.shape
    pc = lambda v: 100.0 * np.asarray(v, float) / gdp
    z = np.zeros((T, P))
    cuts, back = (g('cap_cut'), g('rebate')) if 'cap_cut' in f else (z, z)
    L, Lt = g('L'), g('L_target')
    Lpre = L + cuts + back                                                                       # L before the cap's release, after everything else of the year
    spec = hk.spec
    c = cell['fc']
    X = np.maximum(Lpre - (c or np.inf) * Lt, 0.0) if c else z                                   # the surplus above the cap (before the S, floor and unpaid limits)
    D = g('D')
    planned = np.asarray(hk.PLANNED, float)
    paused, started = np.asarray(hk.PAUSED, bool), np.asarray(hk.STARTED, bool)
    phi6 = hk.phi_group(hk.names[:spec['n_one']])
    unmet = g('unmet') if 'unmet' in f else None
    rows = []
    for t in range(T):
        rows.append(dict(year=t + 1, started=float(started[t].mean()), L_pre=med(pc(Lpre)[t]), L_star=med(pc(Lt)[t]), cap=med(pc((c or np.nan) * Lt)[t]) if c else None, X=med(pc(X)[t]), cut=med(pc(cuts)[t]), back=med(pc(back)[t]),
                         L_end=med(pc(L)[t]), D=med(pc(D)[t]), planned=med(pc(planned)[t]), paused=float(paused[t].mean()), L_over_pL=med(L[t] / np.where(Lt[t] > 0, spec['p'] * Lt[t], np.nan)) if (Lt[t] > 0).any() else None,
                         phi6=med(phi6[t]), unpaid=float((g('unpaid')[t] > 1e-9).mean()), political=float(np.asarray(f['political_flag'])[t].mean()), paidL=med(pc(g('paidL'))[t]), dL_repl=med(pc(g('dL_repl'))[t]), dL_plan=med(pc(g('dL_plan'))[t])))
    six = np.asarray(hk.time(1.0, hk.names[:spec['n_one']]))
    out = dict(name=name, x=x, n=float(spec['n']), p=float(spec['p']), paths=int(P), horizon=int(T), rows=rows, six_years_median=med(np.where(six > 0, six, np.nan)[np.isfinite(np.where(six > 0, six, np.nan))]) if (six > 0).any() else None, six_done=float((six > 0).mean()),
               L_star_max_pct_gdp=float(pc(Lt).max()), L_star_max_median_path=med(pc(Lt).max(axis=0)), A_max_pct_gdp=float(pc(g('A')).max()), political_failure=float((np.asarray(f['political_year']) > 0).mean()), L_end_year30_median_pct_gdp=med(pc(L)[-1]), cap_bound_year=np.asarray(f['cap_bound_year']).tolist() if 'cap_bound_year' in f else None, start_year=np.asarray(hk.start_year).tolist(),
               path0=dict(L_pre=pc(Lpre)[:, 0].tolist(), L_star=pc(Lt)[:, 0].tolist(), X=pc(X)[:, 0].tolist(), cut=pc(cuts)[:, 0].tolist(), D=pc(D)[:, 0].tolist(), L_end=pc(L)[:, 0].tolist(), phi6=phi6[:, 0].tolist(), paused=paused[:, 0].tolist(), started=started[:, 0].tolist()))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    res = []
    for name, cell in CELLS.items():
        o = trace(name, cell)
        res.append(o)
        print(f"\n## [{A_.sit}] {name}: L* largest over all paths and years {o['L_star_max_pct_gdp']:.0f}% of GDP (median over paths of the path maximum {o['L_star_max_median_path']:.0f}%), reserve unit A largest {o['A_max_pct_gdp']:.2f}% of GDP; x {o['x']}, n {o['n']:g}, p {o['p']:g}, six finish {100 * o['six_done']:.0f}% of paths (median {o['six_years_median']}), political failure {100 * o['political_failure']:.0f}%, L at year 30 {o['L_end_year30_median_pct_gdp']:.2f}% of GDP; start years (first 10 paths) {o['start_year'][:10]}")
        print('year | started | L before release | L* | cap c L* | X | cut | back | L end | D | planned | paused | L/(pL*) | Phi six | unpaid | political | paidL | dL_repl | dL_plan   (median over paths, % of GDP)')
        for q in o['rows']:
            f = lambda v, d=2: '' if v is None or v != v else f'{v:.{d}f}'
            print(f"{q['year']} | {q['started']:.2f} | {f(q['L_pre'])} | {f(q['L_star'])} | {f(q['cap'])} | {f(q['X'])} | {f(q['cut'])} | {f(q['back'])} | {f(q['L_end'])} | {f(q['D'])} | {f(q['planned'])} | {q['paused']:.2f} | {f(q['L_over_pL'])} | {f(q['phi6'], 3)} | {q['unpaid']:.2f} | {q['political']:.2f} | {f(q['paidL'])} | {f(q['dL_repl'])} | {f(q['dL_plan'])}")
        p0 = o['path0']
        print('path 0 by year (L before release, L*, X, cut, D, L end, Phi six, started, paused), % of GDP:')
        for t in range(o['horizon']):
            print(f"  {t + 1}: {p0['L_pre'][t]:.2f} {p0['L_star'][t]:.2f} {p0['X'][t]:.2f} {p0['cut'][t]:.2f} {p0['D'][t]:.2f} {p0['L_end'][t]:.2f} {p0['phi6'][t]:.3f} {int(p0['started'][t])} {int(p0['paused'][t])}")
    json.dump(res, open(f'{OUT}/trace_{A_.sit}.json', 'w'))


if __name__ == '__main__':
    main()
