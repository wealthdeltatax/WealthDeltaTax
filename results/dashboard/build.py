"""Build the results dashboard (briefs 228c, 230c): python -I results/dashboard/build.py FOLDER [--commit C] [--page results/dashboard/index.html]
Household arm only (230c: the legacy files stay in the repo, untouched, and are not read). Reads FOLDER/household*_points.json (settings and measures of each saved point),
the matching *_series.npz (yearly p10/median/p90, the full per-path series of a few), *_series2.npz (231c: refund cover, tax mix; read first, the older file is the fallback for a
point that lacks them) and *_paths.npz (per-path values), and writes the data of the page between the DATA markers of index.html. results/dashboard/glossary.json goes in with it.
The builder fails if a term the page uses has no glossary entry. Same input, same bytes. Nothing runs the model."""
import argparse, glob, json, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SER = ('S_pct_gdp', 'L_pct_gdp', 'D_pct_gdp', 'relief_pct_gdp', 'refunds_due', 'M1', 'M1a')   # saved per point (series.npz); banded
MED1 = ('refunds_paid', 'unpaid_new', 'M1b', 'M1c')                       # series.npz: the median only (the page draws no band on them)
SER2 = ('cover_S', 'cover_SL', 'tax_total_pct_gdp')                       # series2: banded
MED2 = ('tax_corp_pct_gdp', 'tax_fund_pct_gdp', 'tax_iht_pct_gdp', 'tax_stamp_duties_pct_gdp', 'tax_cgt_pct_gdp', 'tax_business_rates_pct_gdp', 'tax_council_tax_pct_gdp',
        'tax_corporation_tax_pct_gdp', 'tax_income_tax_pct_gdp', 'tax_nics_pct_gdp', 'tax_vat_pct_gdp', 'tax_rest_pct_gdp')   # series2: the median only (the split by head)
OPT = ('S_target_pct_gdp', 'L_target_pct_gdp', 'L_backstop')              # 233c: banded when a point holds them (placeholders switch on)
EVENTS = ('first_S_empty', 'first_L_below', 'first_unpaid', 'first_political')   # 233c: per-path years, when a point holds them
SPAGHETTI = ('S_pct_gdp', 'L_pct_gdp', 'D_pct_gdp', 'relief_pct_gdp', 'refunds_due', 'refunds_paid', 'unpaid_new', 'M1')
COMMON = ('gdp_index', 'gdp_bn', 'market_return')                          # the same on every point of an arm (one seed): saved once
RDY = (9, 24, 49, 99)                                                      # array indices of years 10, 25, 50, 100
RD = ('S_pct_gdp', 'L_pct_gdp', 'M1', 'M1a', 'M1b', 'M1c', 'D_pct_gdp', 'cover_S', 'cover_SL', 'tax_total_pct_gdp', 'tax_wealth_pct_gdp')   # readouts kept at 6 significant digits
YEARS = sorted(set(range(1, 100, 2)) | {24})                               # years 2, 4, ..., 24, 25, 26, ..., 100
SPAG = 25                                                                  # paths drawn as spaghetti on a full-series point (every 8th of 200)
FILL = ('fill', 's_fill', 'l_fill')
START, END = '/*DATA:START*/', '/*DATA:END*/'
# terms the page must define whatever the code says (brief 230c): the check below also scans the page for every G('term') it uses
REQUIRED = ('x', 'n', 'p', 'o', 'S', 'L', 'L*', 'D', 'T(q)', 'six', 'all nine', 'fill year', 'E0', 'E1', 'E2', 'E3', 'fund failure', 'political failure', 'paused years', 'backstop draw',
            'M1', 'M1a', 'M1b', 'M1c', 'relief', 'refunds due', 'paid', 'unpaid', 'GDP index', 'market return', '75% line', 'p10', 'median', 'p90', 'limit case')


def g3(v):
    return float(f'{v:.3g}')


def g6(v):
    return float(f'{v:.6g}')


def rnd(a, f=g3):
    return [f(v) if np.isfinite(v) else None for v in np.asarray(a, float).ravel()]


def terms_used(page_text):
    """The glossary terms a page source refers to: G('term') calls and data-g="term" attributes."""
    found = set(re.findall(r"\bG\('((?:[^'\\]|\\.)*)'", page_text)) | set(re.findall(r'data-g="([^"]+)"', page_text)) | set(re.findall(r"\{([A-Za-z0-9 %()*]+)\|[^{}]*\}", page_text))
    return sorted(t for t in found if "'" not in t.replace("\\'", '') and '+' not in t)   # a key built at run time (k, gk) is checked in the headless run


def check_glossary(glossary, page_text):
    """Fail (ValueError) if a term the page uses, or a required one, has no complete entry."""
    need = set(REQUIRED) | {t.replace("\\'", "'") for t in terms_used(page_text)}
    bad = sorted(t for t in need if not (isinstance(glossary.get(t), dict) and all(glossary[t].get(k) for k in ('name', 'definition', 'ref'))))
    if bad:
        raise ValueError('glossary entry missing or incomplete for: ' + ', '.join(bad))


def per_path_stats(S, L, start=1):
    """Exact statistics over the paths of a full-series point (S, L: (100, paths) in % of GDP)."""
    SL = S + L
    out = {'ser': {}, 'trp': {}, 'up': {}}
    out['ser']['SL_pct_gdp'] = [rnd(np.percentile(SL, q, axis=1)[YEARS]) for q in (10, 50, 90)]
    out['sl_rd'] = [[g6(v) for v in np.percentile(SL[i], (10, 50, 90))] for i in RDY]
    for nm, a in (('S', S), ('L', L), ('SL', SL)):
        mn = a[start - 1:].min(axis=0); yr = a[start - 1:].argmin(axis=0) + start
        out['trp'][nm] = [[g6(v) for v in np.percentile(mn, (10, 50, 90))], [float(v) for v in np.percentile(yr, (10, 50, 90))]]
        out['up'][nm] = g3(float(np.mean(a[99] > a[49])))
    return out


def curve_min(q, start=1):
    """Lowest value of each of the three quantile curves from year `start` on, and its year (the saved quantile series; not the quantile of each path's own minimum)."""
    return [[g6(float(np.min(c[start - 1:]))), int(np.argmin(c[start - 1:])) + start] for c in np.asarray(q, float)]


def build(folder, commit=None, glossary=None):
    pts, common, metas = [], {}, []
    for f in sorted(glob.glob(os.path.join(folder, 'household*_points.json'))):
        stem, d = f[:-len('_points.json')], json.load(open(f))
        if d['arm'] != 'household':
            continue
        ex = lambda suf: np.load(stem + suf) if os.path.exists(stem + suf) else None
        ser, ser2, pp = ex('_series.npz'), ex('_series2.npz'), ex('_paths.npz')
        metas.append({k: d[k] for k in ('arm', 'family', 'stage', 'commit', 'seed', 'paths', 'schedule')})
        for key, p in d['points'].items():
            r = dict(id=f"{d['stage']}{d['family']}|{key}", fam=d['family'], stage=d['stage'], key=key, s=p['settings'], m=p['measures'])
            if pp is not None and f'{key}/fill' in pp.files:
                r['fill'] = {n: sorted(int(v) for v in pp[f'{key}/{n}']) for n in FILL}
                r['pp'] = {}
                for n in pp.files:
                    if n.startswith(key + '/') and not n.split('/')[1].startswith('T_'):
                        v = np.asarray(pp[n], float); v = v[np.isfinite(v)]
                        if v.size: r['pp'][n.split('/')[1]] = [g3(x) for x in np.percentile(v, (10, 50, 90))]
                for ev in EVENTS:
                    if f'{key}/{ev}' in pp.files:
                        v = np.asarray(pp[f'{key}/{ev}'], float)
                        r.setdefault('ev', {})[ev] = [g3(x) for x in np.percentile(v[np.isfinite(v)], (10, 50, 90))] if np.isfinite(v).any() else None
            if ser is not None and f'q/{key}/{SER[0]}' in ser.files:
                q = lambda n: np.asarray(ser[f'q/{key}/{n}'], float)
                r['ser'] = {n: [rnd(q(n)[i][YEARS]) for i in range(3)] for n in SER}
                r['med'] = {n: rnd(q(n)[1][YEARS]) for n in MED1}
                r['rd'] = {n: [[g6(q(n)[i][j]) if np.isfinite(q(n)[i][j]) else None for i in range(3)] for j in RDY] for n in ('S_pct_gdp', 'L_pct_gdp', 'M1', 'M1a', 'M1b', 'M1c', 'D_pct_gdp')}
                fy = (p['measures']['fill'].get('p10_p50_p90') or [None] * 3)[1]
                t0 = int(fy) + 1 if fy else 1                                   # the trough is taken after the median fill year: before it the fund is filling from zero
                r['t0'] = t0
                r['tr'] = {'S': curve_min(q('S_pct_gdp'), t0), 'L': curve_min(q('L_pct_gdp'), t0)}
                for n in OPT:
                    if f'q/{key}/{n}' in ser.files:
                        r['ser'][n] = [rnd(q(n)[i][YEARS]) for i in range(3)]
                if d['arm'] not in common:
                    common[d['arm']] = {n: [rnd(q(n)[i]) for i in range(3)] for n in COMMON}
                if f'full/{key}/{SER[0]}' in ser.files:
                    fl = lambda n: np.asarray(ser[f'full/{key}/{n}'], float)
                    r['full'] = {n: [rnd(fl(n)[:, j][YEARS]) for j in range(0, fl(n).shape[1], fl(n).shape[1] // SPAG)][:SPAG] for n in SPAGHETTI}
                    st = per_path_stats(fl('S_pct_gdp'), fl('L_pct_gdp'), t0)
                    r['ser'].update(st['ser']); r['trp'] = st['trp']; r['up'] = st['up']; r['rd']['SL_pct_gdp'] = st['sl_rd']
                    r['npaths'] = int(fl('S_pct_gdp').shape[1])
            if ser2 is not None and f'q/{key}/{SER2[0]}' in ser2.files and 'ser' in r:
                q2 = lambda n: np.asarray(ser2[f'q/{key}/{n}'], float)
                for n in SER2:
                    r['ser'][n] = [rnd(q2(n)[i][YEARS]) for i in range(3)]
                r['med'].update({n: rnd(q2(n)[1][YEARS]) for n in MED2})
                r['covern'] = rnd(q2('cover_n')[YEARS])
                for n in ('cover_S', 'cover_SL', 'tax_total_pct_gdp', 'tax_wealth_pct_gdp'):
                    r['rd'][n] = [[g6(q2(n)[i][j]) if np.isfinite(q2(n)[i][j]) else None for i in range(3)] for j in RDY]
                r['s2'] = 1
            pts.append(r)
    commits = sorted({m['commit'] for m in metas})
    data = dict(commit=commit or ', '.join(commits), commits=commits, seed=sorted({m['seed'] for m in metas}), paths=sorted({m['paths'] for m in metas}), schedule=metas[0]['schedule'] if metas else None,
                folder=os.path.basename(os.path.abspath(folder)), years=[i + 1 for i in YEARS], rdyears=[i + 1 for i in RDY], common=common, points=pts,
                glossary=glossary if glossary is not None else json.load(open(os.path.join(HERE, 'glossary.json'), encoding='utf-8')))
    return data


def write(page, data):
    s = open(page, encoding='utf-8').read()
    a, b = s.index(START), s.index(END)
    check_glossary(data['glossary'], s[:a] + s[b:])
    open(page, 'w', encoding='utf-8', newline='\n').write(s[:a + len(START)] + '\nwindow.DATA=' + json.dumps(data, sort_keys=True, separators=(',', ':'), allow_nan=False) + ';\n' + s[b:])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('folder'); ap.add_argument('--commit'); ap.add_argument('--page', default=os.path.join(HERE, 'index.html'))
    a = ap.parse_args()
    d = build(a.folder, a.commit); write(a.page, d)
    print(len(d['points']), 'points,', os.path.getsize(a.page) // 1024, 'KB', a.page)
