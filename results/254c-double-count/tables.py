"""254c tables from the saved runs (no model run). Run from the repo root:  python -I results/254c-double-count/tables.py
Writes results/254c-double-count/mapping.csv (per overlap case and s: growth, boundary, success at x 5, failure by x; the 247c reading of the same growth by interpolation) and uniform_check.json (the wrapper against the 247c files)."""
import json, csv
import numpy as np

D, R = 'results/254c-double-count', 'results/247c-reinvest'
K = lambda x: f'x{x}_n3_E0_p0.75_o20'
LINE = 0.25


def boundary(fail):
    ok = [f <= LINE for f in fail]
    if all(ok):
        return 10, None
    if not ok[0]:
        return 0, None
    i = ok.index(False)
    a, b = fail[i - 1], fail[i]
    return i, round(i + (LINE - a) / (b - a), 2)


def main():
    s247 = list(csv.DictReader(open(f'{R}/summary.csv')))
    sg = np.array([float(r['s_pct']) for r in s247])
    gg = np.array([float(r['realised_growth_pct']) for r in s247])
    bx = np.array([float(r['boundary_x_interpolated']) for r in s247])
    sx5 = np.array([float(r['political_success_x5']) for r in s247])
    p247 = {s: json.load(open(f'{R}/s{s}_points.json'))['points'] for s in range(0, 101, 10)}
    # the wrapper against 247c: failure shares at x 1 to 10, s 50, 85 (no 247c file: interpolated), 100
    U = json.load(open(f'{D}/corrected_uniform.json'))
    chk = {}
    for name, r in U['runs'].items():
        if name in ('50', '100'):
            fu = [r['points'][str(x)]['fail'] for x in range(1, 11)]
            f7 = [p247[int(name)][K(x)]['measures']['political_failure_share'] for x in range(1, 11)]
            chk[name] = dict(wrapper=fu, r247=f7, max_abs_diff=max(abs(a - b) for a, b in zip(fu, f7)), growth_x5_wrapper=U['growth_x5_by_s_pct'][name], growth_x5_247=float(next(r_['realised_growth_pct'] for r_ in s247 if r_['s_pct'] == name)))
    json.dump(chk, open(f'{D}/uniform_check.json', 'w'), indent=1)
    rows = []
    for case in ('low', 'high'):
        C = json.load(open(f'{D}/corrected_{case}.json'))
        for name, r in C['runs'].items():
            s = r['s_pct']
            f = [r['points'][str(x)]['fail'] for x in range(1, 11)]
            g = C['growth_x5_by_s_pct'][str(int(round(s)))] if abs(s - round(s)) < 1e-9 and str(int(round(s))) in C['growth_x5_by_s_pct'] else 100 * r['points']['5']['growth']
            last, interp = boundary(f)
            s_eq = float(np.interp(g, gg, sg))                                                # the labelled 247c s with this growth (growth is monotone in s)
            rows.append(dict(case=case, run=name, s_true_pct=round(s, 2), growth_pct=round(g, 3), last_x_passing=last, boundary_x=interp, success_x5=round(1 - f[4], 3), fund_failure_x5=r['points']['5']['fund_fail'],
                             L_zero_y100_x5=r['points']['5']['L_zero_y100'], **{f'fail_x{x}': f[x - 1] for x in range(1, 11)},
                             s247_same_growth=round(s_eq, 1), interp247_boundary_x=round(float(np.interp(s_eq, sg, bx)), 2), interp247_success_x5=round(float(np.interp(s_eq, sg, sx5)), 3)))
    with open(f'{D}/mapping.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(json.dumps({k: (v['max_abs_diff'], v['growth_x5_wrapper'], v['growth_x5_247']) for k, v in chk.items()}))
    for r in rows: print({k: r[k] for k in ('case', 'run', 's_true_pct', 'growth_pct', 'last_x_passing', 'boundary_x', 'success_x5', 'fund_failure_x5', 'L_zero_y100_x5', 's247_same_growth', 'interp247_boundary_x', 'interp247_success_x5')})


main()
