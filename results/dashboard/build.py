"""Build the provisional results dashboard (228c, v2 230c: household arm only, glossary, fund and revenue series): python -I results/dashboard/build.py FOLDER [--commit C] [--page results/dashboard/index.html]
Reads FOLDER/*_points.json (settings and measures of each saved point), the matching *_series.npz (yearly p10/median/p90 of each point and the full per-path series of a few) and *_paths.npz (per-path values of each point), and writes the
data of the page between the DATA markers of index.html. Same input, same bytes. Nothing runs the model."""
import argparse, glob, json, os, sys
import numpy as np

SER = ('S_pct_gdp', 'L_pct_gdp', 'D_pct_gdp', 'relief_pct_gdp', 'refunds_due', 'refunds_paid', 'unpaid_new', 'M1', 'M1a', 'M1b', 'M1c')   # saved per point; the page's fans
COMMON = ('gdp_index', 'gdp_bn', 'market_return')                      # the same on every point of an arm (one seed): saved once per arm
YEARS = list(range(1, 100, 2))                                         # array indices of the years kept in the page (years 2, 4, ..., 100)
SPAG = 25                                                              # paths drawn as spaghetti on a full-series point (every 8th of 200)
FILL = ('fill', 's_fill', 'l_fill')
ARMS = ('household',)                                                  # the legacy arm is not read (230c); its files stay in the repo
LATER = ('tax_',)                                                      # series of 231c (series2 file): the tax mix; its cover_S and cover_SL are wrong (233c), so they are not read
FIXED = ('cover_S_fix', 'cover_SL_fix')                                # corrected refund coverage, from the 233c file (series3)
MARK_YEARS = (10, 25, 50, 100)
GLOSSARY = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'glossary.json')
REQUIRED = ('x', 'n', 'p', 'o', 'S', 'L', 'Lstar', 'D', 'T', 'six', 'all9', 'fill', 'E0', 'E1', 'E2', 'E3', 'fund_failure', 'political_failure', 'paused', 'backstop', 'M1', 'M1a', 'M1b', 'M1c', 'relief',
            'refunds_due', 'refunds_paid', 'refunds_unpaid', 'gdp_index', 'market_return', 'line75', 'p10', 'median', 'p90', 'limit_case')
START, END = '/*DATA:START*/', '/*DATA:END*/'


def g3(v):
    return float(f'{v:.3g}')


def rnd(a):
    return [g3(v) if np.isfinite(v) else None for v in np.asarray(a, float).ravel()]


def glossary(page=None):
    g = json.load(open(GLOSSARY, encoding='utf-8'))
    for k, e in g.items():
        if not all(e.get(f) for f in ('name', 'def', 'ref', 'match')):
            raise SystemExit(f'glossary entry {k} lacks name, def, ref or match')
    miss = [t for t in REQUIRED if t not in g]
    if page:                                                    # terms the page names with G('term') must have an entry
        import re
        miss += [t for t in re.findall(r"G\('([^']+)'\)", open(page, encoding='utf-8').read()) if t not in g]
    if miss:
        raise SystemExit('terms used on the page without a glossary entry: ' + ', '.join(sorted(set(miss))))
    return g


def marks(q, full):
    m = {}
    for n in ('S_pct_gdp', 'L_pct_gdp'):
        m[n] = {y: [g3(q[f'{n}'][i][y - 1]) for i in range(3)] for y in MARK_YEARS}
    if full is not None:                                        # exact S plus L per path, the five full-path points only
        S, L = full['S_pct_gdp'], full['L_pct_gdp']; T = S + L
        m['SL'] = {y: [g3(v) for v in np.percentile(T[y - 1], (10, 50, 90))] for y in MARK_YEARS}
        m['above'] = {'S': g3(float(np.mean(S[99] > S[49]))), 'L': g3(float(np.mean(L[99] > L[49]))), 'SL': g3(float(np.mean(T[99] > T[49])))}
    return m


def build(folder, commit=None, page=None):
    gl = glossary(page)
    pts, common, metas = [], {}, []
    for f in sorted(glob.glob(os.path.join(folder, '*_points.json'))):
        stem, d = f[:-len('_points.json')], json.load(open(f))
        if d['arm'] not in ARMS:
            continue
        ser = np.load(stem + '_series.npz') if os.path.exists(stem + '_series.npz') else None
        extra = [np.load(stem + n) for n in ('_series2.npz', '_series3.npz') if os.path.exists(stem + n)]   # 231c tax mix, 233c corrected coverage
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
                for z in extra:
                    for n in z.files:
                        nm = n.split('/')[-1]
                        if n.startswith(f'q/{key}/') and (nm.startswith(LATER) or nm in FIXED) and z[n].shape == (3, 100):
                            r['ser'][nm] = [[], rnd(z[n][1][YEARS]), []] if nm.startswith(LATER) else [rnd(z[n][i][YEARS]) for i in range(3)]   # tax heads: the median only (the page stacks medians)
                fl = {n: ser[f'full/{key}/{n}'] for n in ('S_pct_gdp', 'L_pct_gdp')} if f'full/{key}/S_pct_gdp' in ser.files else None
                r['mk'] = marks({n: ser[f'q/{key}/{n}'] for n in ('S_pct_gdp', 'L_pct_gdp')}, fl)
                if f'full/{key}/{SER[0]}' in ser.files:
                    r['full'] = {n: [rnd(ser[f'full/{key}/{n}'][:, j][YEARS]) for j in range(0, ser[f'full/{key}/{n}'].shape[1], ser[f'full/{key}/{n}'].shape[1] // SPAG)][:SPAG] for n in SER}
            pts.append(r)
    commits = sorted({m['commit'] for m in metas})
    return dict(commit=commit or ', '.join(commits), commits=commits, seed=sorted({m['seed'] for m in metas}), paths=sorted({m['paths'] for m in metas}), schedule=metas[0]['schedule'] if metas else None,
                folder=os.path.basename(os.path.abspath(folder)), years=[i + 1 for i in YEARS], common=common, points=pts, glossary=gl)


def write(page, data):
    s = open(page, encoding='utf-8').read()
    a, b = s.index(START), s.index(END)
    open(page, 'w', encoding='utf-8', newline='\n').write(s[:a + len(START)] + '\nwindow.DATA=' + json.dumps(data, sort_keys=True, separators=(',', ':'), allow_nan=False) + ';\n' + s[b:])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('folder'); ap.add_argument('--commit'); ap.add_argument('--page', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html'))
    a = ap.parse_args()
    d = build(a.folder, a.commit, a.page); write(a.page, d)
    print(len(d['points']), 'points,', os.path.getsize(a.page) // 1024, 'KB', a.page)
