"""Build the provisional results dashboard (brief 228c): python -I results/dashboard/build.py FOLDER [--commit C] [--page results/dashboard/index.html]
Reads FOLDER/*_points.json (settings and measures of each saved point), the matching *_series.npz (yearly p10/median/p90 of each point and the full per-path series of a few) and *_paths.npz (per-path values of each point), and writes the
data of the page between the DATA markers of index.html. Same input, same bytes. Nothing runs the model."""
import argparse, glob, json, os, sys
import numpy as np

SER = ('S_pct_gdp', 'L_pct_gdp', 'D_pct_gdp', 'relief_pct_gdp', 'refunds_due', 'refunds_paid', 'unpaid_new', 'M1')   # saved per point; the page's fans
COMMON = ('gdp_index', 'gdp_bn', 'market_return')                      # the same on every point of an arm (one seed): saved once per arm
YEARS = list(range(1, 100, 2))                                         # array indices of the years kept in the page (years 2, 4, ..., 100)
SPAG = 25                                                              # paths drawn as spaghetti on a full-series point (every 8th of 200)
FILL = ('fill', 's_fill', 'l_fill')
START, END = '/*DATA:START*/', '/*DATA:END*/'


def g3(v):
    return float(f'{v:.3g}')


def rnd(a):
    return [g3(v) if np.isfinite(v) else None for v in np.asarray(a, float).ravel()]


def build(folder, commit=None):
    pts, common, metas = [], {}, []
    for f in sorted(glob.glob(os.path.join(folder, '*_points.json'))):
        stem, d = f[:-len('_points.json')], json.load(open(f))
        ser = np.load(stem + '_series.npz') if os.path.exists(stem + '_series.npz') else None
        pp = np.load(stem + '_paths.npz') if os.path.exists(stem + '_paths.npz') else None
        metas.append({k: d[k] for k in ('arm', 'family', 'stage', 'commit', 'seed', 'paths', 'schedule')})
        for key, p in d['points'].items():
            r = dict(id=f"{d['arm']}|{d['stage']}{d['family']}|{key}", arm=d['arm'], fam=d['family'], stage=d['stage'], key=key, s=p['settings'], m=p['measures'])
            if pp is not None and f'{key}/fill' in pp.files:
                r['fill'] = {n: sorted(int(v) for v in pp[f'{key}/{n}']) for n in FILL}
                r['pp'] = {}
                for n in pp.files:
                    if n.startswith(key + '/') and not n.split('/')[1].startswith('T_'):
                        v = np.asarray(pp[n], float); v = v[np.isfinite(v)]
                        if v.size: r['pp'][n.split('/')[1]] = [g3(x) for x in np.percentile(v, (10, 50, 90))]
            if ser is not None and f'q/{key}/{SER[0]}' in ser.files:
                r['ser'] = {n: [rnd(ser[f'q/{key}/{n}'][i][YEARS]) for i in range(3)] for n in SER}
                if d['arm'] not in common:
                    common[d['arm']] = {n: [rnd(ser[f'q/{key}/{n}'][i]) for i in range(3)] for n in COMMON}
                if f'full/{key}/{SER[0]}' in ser.files:
                    r['full'] = {n: [rnd(ser[f'full/{key}/{n}'][:, j][YEARS]) for j in range(0, ser[f'full/{key}/{n}'].shape[1], ser[f'full/{key}/{n}'].shape[1] // SPAG)][:SPAG] for n in SER}
            pts.append(r)
    commits = sorted({m['commit'] for m in metas})
    return dict(commit=commit or ', '.join(commits), commits=commits, seed=sorted({m['seed'] for m in metas}), paths=sorted({m['paths'] for m in metas}), schedule=metas[0]['schedule'] if metas else None,
                folder=os.path.basename(os.path.abspath(folder)), years=[i + 1 for i in YEARS], common=common, points=pts)


def write(page, data):
    s = open(page, encoding='utf-8').read()
    a, b = s.index(START), s.index(END)
    open(page, 'w', encoding='utf-8', newline='\n').write(s[:a + len(START)] + '\nwindow.DATA=' + json.dumps(data, sort_keys=True, separators=(',', ':'), allow_nan=False) + ';\n' + s[b:])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('folder'); ap.add_argument('--commit'); ap.add_argument('--page', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html'))
    a = ap.parse_args()
    d = build(a.folder, a.commit); write(a.page, d)
    print(len(d['points']), 'points,', os.path.getsize(a.page) // 1024, 'KB', a.page)
