"""Build the results dashboard (briefs 228c, 230c): python -I results/dashboard/build.py FOLDER [--commit C] [--page results/dashboard/index.html]
Household arm only (230c: the legacy files stay in the repo, untouched, and are not read). Reads FOLDER/household*_points.json (settings and measures of each saved point),
the matching *_series.npz (yearly p10/median/p90, the full per-path series of a few), *_series2.npz (231c: tax mix) and *_series3.npz (233c: the short reserve alone, targets, L draws, flags, first events, corrected cover) and *_paths.npz (per-path values), and writes the data of the page between the DATA markers of index.html. results/dashboard/glossary.json goes in with it.
The builder fails if a term the page uses has no glossary entry. Same input, same bytes. Nothing runs the model.
232c: `--headline OUTPUTS.json [--headline-commit C]` adds the tab "Headline run": the cells of one household run (revenue M1, burden M2 and M2b, the declaration curve M7c and M7d with M7, liquidity timing M15b), copied as the file holds them (no rounding, no new statistic); what the file lacks goes in `missing` and is stated on the tab.
242c: `--all-outputs OUTPUTS.json [--all-commit C] [--all-compare OUTPUTS.json [--all-compare-commit C] [--all-compare-gains TEXT]]` adds the tab "All outputs": every output id of the file with its title and unit from model-specs/outputs.yml and its one-line meaning from the glossary (an entry per id is required),
every cell as the file holds it (no rounding, no new statistic), the run record (size, paths, date, status, failed points, met, sha256) and, for the side-by-side toggle, the second file's cells under the same keys."""
import argparse, glob, hashlib, json, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SER = ('S_pct_gdp', 'L_pct_gdp', 'D_pct_gdp', 'relief_pct_gdp', 'refunds_due', 'M1', 'M1a')   # series.npz, banded. Its S_pct_gdp is S + L (233c correction): stored as SL_pct_gdp
MED1 = ('refunds_paid', 'unpaid_new', 'M1b', 'M1c')                       # series.npz: the median only
SER3 = (('S_short_pct_gdp', 'S_pct_gdp'), ('cover_S_fix', 'cover_S'), ('cover_SL_fix', 'cover_SL'))   # series3 (233c): the short reserve alone and the corrected cover, stored under the right-hand names
TGT3 = (('S_target_pct_gdp', 'S'), ('L_target_pct_gdp', 'L'))             # series3: the reserve targets, the median
DRAW3 = ('L_draw_refunds', 'L_draw_S', 'L_draw_replacement', 'L_draw_plan')   # series3: L's draws by use, real GBP bn, the median
FLAG3 = ('S_below_flag', 'L_below_flag', 'S_empty_flag')                  # series3: share of paths by year
SCAL3 = ('first_S_empty', 'first_S_empty_after_fill', 'first_L_below', 'first_L_below_after_fill', 'first_unpaid_refund', 'first_political', 'longest_below_S', 'longest_below_L', 'min_S_over_target', 'min_L_over_target')
SER2 = ('tax_total_pct_gdp',)                                              # series2: banded
MED2 = ('tax_corp_pct_gdp', 'tax_fund_pct_gdp', 'tax_iht_pct_gdp', 'tax_stamp_duties_pct_gdp', 'tax_cgt_pct_gdp', 'tax_business_rates_pct_gdp', 'tax_council_tax_pct_gdp',
        'tax_corporation_tax_pct_gdp', 'tax_income_tax_pct_gdp', 'tax_nics_pct_gdp', 'tax_vat_pct_gdp', 'tax_rest_pct_gdp')   # series2: the median only. Its cover_S and cover_SL are wrong (233c) and not read
SPAGHETTI = ('L_pct_gdp', 'D_pct_gdp', 'relief_pct_gdp', 'refunds_due', 'refunds_paid', 'unpaid_new', 'M1')
COMMON = ('gdp_index', 'gdp_bn', 'market_return')                          # the same on every point of an arm (one seed): saved once
RDY = (9, 24, 49, 99)                                                      # array indices of years 10, 25, 50, 100
YEARS = sorted(set(range(1, 100, 2)) | {24})                               # years 2, 4, ..., 24, 25, 26, ..., 100
SPAG = 25                                                                  # paths drawn as spaghetti on a full-series point (every 8th of 200)
FILL = ('fill', 's_fill', 'l_fill')
START, END = '/*DATA:START*/', '/*DATA:END*/'
START2, END2 = '/*STUDIES:START*/', '/*STUDIES:END*/'                           # 258c: the study tabs' code (studies.js) is inlined here; their data is data['studies'] (studies.py)
# terms the page must define whatever the code says (brief 230c): the check below also scans the page for every G('term') it uses
REQUIRED = ('x', 'n', 'p', 'o', 'S', 'L', 'L*', 'D', 'T(q)', 'six', 'all nine', 'fill year', 'E0', 'E1', 'E2', 'E3', 'fund failure', 'political failure', 'paused years', 'backstop draw',
            'M1', 'M1a', 'M1b', 'M1c', 'relief', 'refunds due', 'paid', 'unpaid', 'GDP index', 'market return', '75% line', 'p10', 'median', 'p90', 'limit case',
            'M2', 'M2b', 'M7', 'M7c', 'M7d', 'M15b', 'wealth band', 'declaration ratio', 'tolerant zone', 'no central value', 'no payer at launch', 'paths left out', 'named schedule', 'grid point', 'horizon')   # 232c: the headline tab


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


def check_glossary(glossary, page_text, extra=()):
    """Fail (ValueError) if a term the page uses, or a required one (REQUIRED, and `extra`: the output ids of the all-outputs tab), has no complete entry."""
    need = set(REQUIRED) | set(extra) | {t.replace("\\'", "'") for t in terms_used(page_text)}
    bad = sorted(t for t in need if not (isinstance(glossary.get(t), dict) and all(glossary[t].get(k) for k in ('name', 'definition', 'ref'))))
    if bad:
        raise ValueError('glossary entry missing or incomplete for: ' + ', '.join(bad))


def per_path_stats(S, L, start=1):
    """Exact statistics over the paths of a full-series point (S the short reserve, L the long reserve: (100, paths) in % of GDP)."""
    out = {'trp': {}, 'up': {}}
    for nm, a in (('S', S), ('L', L), ('SL', S + L)):
        mn = a[start - 1:].min(axis=0); yr = a[start - 1:].argmin(axis=0) + start
        out['trp'][nm] = [[g6(v) for v in np.percentile(mn, (10, 50, 90))], [float(v) for v in np.percentile(yr, (10, 50, 90))]]
        out['up'][nm] = g3(float(np.mean(a[99] > a[49])))
    return out


def curve_min(q, start=1):
    """Lowest value of each of the three quantile curves from year `start` on, and its year (the saved quantile series; not the quantile of each path's own minimum)."""
    return [[g6(float(np.min(c[start - 1:]))), int(np.argmin(c[start - 1:])) + start] for c in np.asarray(q, float)]


# 232c: the headline run tab. WANT: tab key, output id, the lines kept (None: the id has no lines), the dimension of `by` that names a row.
WANT = (('rev', 'O1', ('M1', 'M1a', 'M1b', 'M1c', 'M1d'), None), ('m2', 'O2', None, 'wealth_band'), ('m2b', 'O2b', None, 'wealth_band'), ('m7', 'O7', None, None),
        ('m7cd', 'OD1', ('M7c', 'M7d'), 'alpha_grid'), ('m15b', 'OW3', ('M15b',), 'wealth_band'))
HLABEL = {'rev': 'revenue M1 and its parts (O1)', 'm2': 'burden, share of wealth M2 (O2)', 'm2b': 'burden, share of income M2b (O2b)', 'm7': 'tolerant-zone measure M7 (O7)',
          'm7cd': 'declaration curve M7c and lost refund protection M7d (OD1)', 'm15b': 'liquidity timing of the cap M15b (OW3)'}
TRIPLE = {'p10_mean_p90': ('p10', 'mean', 'p90'), 'point_and_range': ('lo', 'point', 'hi')}


def headline(path, commit=None):
    """The cells of a run's outputs file for the headline tab, exactly as the file holds them. Nothing is computed from them: what the file does not hold is listed in `missing`."""
    doc = json.load(open(path, encoding='utf-8')); run, outs = doc['run'], doc['outputs']; arm = run.get('arm') or {}
    root = os.path.abspath(os.path.join(HERE, '..', '..'))
    rel = os.path.relpath(os.path.abspath(path), root)
    h = dict(file=(rel if not rel.startswith('..') else os.path.basename(path)).replace(os.sep, '/'), commit=commit, size=arm.get('size'), seed=run.get('seed'), paths=run.get('paths'),
             draws=run.get('level2_draws'), run_date=run.get('run_date'), points=arm.get('points') or [], met=arm.get('met'), gains=arm.get('gains'), note=arm.get('note'),
             manifest=run.get('manifest_version'), cells={}, missing=[], schedules=[], horizons=[], bands=[])
    sched, hor, band = [], [], []
    for key, oid, lines, dim in WANT:
        e = outs.get(oid)
        cells = (e or {}).get('cells') or []
        if lines:
            cells = [c for c in cells if c.get('line') in lines]
        if not cells:
            why = 'no cells' if e is not None else 'the id is not in the file'
            why = (e or {}).get('not_run') or (e or {}).get('pending') or (e or {}).get('withheld') or why
            h['missing'].append(dict(key=key, what=HLABEL[key], why=str(why)))
            continue
        tri = TRIPLE[e['summary']]
        rows = []
        for c in cells:
            by = c.get('by') or {}
            rows.append([c['schedule'], c['horizon'], c.get('line'), by.get(dim) if dim else None, by.get('cutoff_pct_of_income'), c[tri[0]], c[tri[1]], c[tri[2]], c.get('n_left_out'), c.get('n_kept')])
            sched.append(c['schedule']); hor.append(c['horizon'])
            if dim == 'wealth_band':
                band.append(by.get(dim))
        h['cells'][key] = dict(summary=e['summary'], fields=list(tri), rows=rows)
        if e['summary'] == 'p10_mean_p90' and not any('median' in c for c in cells):
            h['missing'].append(dict(key=key, what=HLABEL[key] + ': median', why='the file holds p10, mean and p90 only, and the mean is a status (no central value) wherever the grid points differ'))
        if key == 'm2b' and not any('cutoff_pct_of_income' not in (c.get('by') or {}) for c in cells):
            h['missing'].append(dict(key=key, what=HLABEL[key] + ': the plain share of income', why='every cell is the share of payers above a cutoff share of income (5, 10 or 20 per cent); no cell holds the burden itself'))
        if key == 'm15b' and {(c.get('by') or {}).get('entry_year') for c in cells} <= {'value_per_cohort'} and {c['horizon'] for c in cells} == {'transition'}:
            h['missing'].append(dict(key=key, what=HLABEL[key] + ': by year', why='one value per wealth band for the transition horizon (by entry year: value per cohort); no series by year'))
    h['schedules'] = [x for x in ('S_low', 'S_central', 'S_high') if x in set(sched)] + sorted(set(sched) - {'S_low', 'S_central', 'S_high'})
    h['horizons'] = [x for x in ('transition', 'short', 'long', 'single') if x in set(hor)]
    h['bands'] = [x for x in ('overall', 'D4_5', 'D6_7', 'D8_9', 'D10') if x in set(band)]
    return h


# 242c: the all-outputs tab. A cell is [schedule, horizon, line, [value of each dimension], [the summary fields], n_left_out, n_kept], copied as the file holds it.
MANIFEST = os.path.join(HERE, '..', '..', 'model-specs', 'outputs.yml')
FIELDS = {'p10_mean_p90': ('p10', 'mean', 'p90'), 'point_and_range': ('lo', 'point', 'hi'), 'point': ('point',)}
CELLKEYS = ('by', 'horizon', 'schedule', 'line', 'n_left_out', 'n_kept')
ALLOUT_TERMS = ('mean', 'point and range', 'market paths', 'fixed gains', 'failed point', 'reform not defined', 'no sign change', 'p10', 'p90', 'no central value', 'no payer at launch',
                'paths left out', 'named schedule', 'horizon')    # terms the tab shows besides the output ids: the builder fails if one has no entry


def unit_label(tag):
    """The plain label of a manifest unit tag (outputs.yml unit_tags); an unknown wording fails the build rather than guess."""
    if tag.startswith('number then '):
        return tag[len('number then '):]
    return {'number alone': 'plain number', '£ number bn': '£ bn', '£ number a month': '£ a month', 'number with thousands separators': 'count'}[tag]


def allout_run(path, commit=None, gains=None):
    """The run record of one outputs file (what the page shows at the top) and its outputs. The sha256 is of the file as read."""
    raw = open(path, 'rb').read()
    doc = json.loads(raw.decode('utf-8')); run, outs = doc['run'], doc['outputs']; arm = run.get('arm') or {}
    root = os.path.abspath(os.path.join(HERE, '..', '..'))
    rel = os.path.relpath(os.path.abspath(path), root)
    rel = (rel if not rel.startswith('..') else os.path.basename(path)).replace(os.sep, '/')
    m = re.search(r'run[-_ ]?(\d+)', rel)
    pts, failed = arm.get('points') or [], list(arm.get('failed') or [])
    meta = dict(label='run ' + m.group(1) if m else os.path.basename(os.path.dirname(rel)) or 'run', file=rel, commit=commit, sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw), size=arm.get('size'), seed=run.get('seed'),
                paths=run.get('paths'), draws=run.get('level2_draws'), run_date=run.get('run_date'), status=run.get('status'), gains=arm.get('gains') or gains, points=pts, failed=failed, planned=len(pts) + len(failed),
                met=arm.get('met'), note=arm.get('note'), manifest=run.get('manifest_version'), n_ids=len(outs), n_cells=sum(len(e.get('cells') or []) for e in outs.values()))
    return meta, outs


def allout(path, cmp_path=None, commit=None, cmp_commit=None, cmp_gains=None, manifest=MANIFEST):
    """Every output id of the outputs file `path`, in the manifest's order, with its cells as the file holds them and, where `cmp_path` carries the same cell (same schedule, horizon, line and dimension values), the second file's cells.
    Titles, units and decimals come from model-specs/outputs.yml; an id the manifest does not know, a unit tag it does not define, or a cell field outside the summary form fails the build."""
    import yaml
    man = yaml.safe_load(open(manifest, encoding='utf-8'))
    items = {o['id']: o for o in man['outputs'] + man.get('checks', [])}
    m1, o1 = allout_run(path, commit)
    m2, o2 = allout_run(cmp_path, cmp_commit, cmp_gains) if cmp_path else (None, {})
    unknown = sorted((set(o1) | set(o2)) - set(items))
    if unknown:
        raise ValueError('output ids in the file but not in the manifest: ' + ', '.join(unknown))
    outs, used = [], set()
    for oid, it in items.items():
        if oid not in o1:
            continue
        e = o1[oid]; summ = e['summary']
        if summ not in FIELDS or it.get('summary') != summ:
            raise ValueError(f'{oid}: summary form {summ!r} in the file, {it.get("summary")!r} in the manifest')
        fields = FIELDS[summ]; cells = e.get('cells') or []
        order = list(it.get('by') or {}); present = {d for c in cells + (o2.get(oid, {}).get('cells') or []) for d in (c.get('by') or {})}
        dims = [d for d in order if d in present] + sorted(present - set(order))

        def rows(cs):
            out = []
            for c in cs:
                if set(c) - set(CELLKEYS) - set(fields) or not set(fields) <= set(c):
                    raise ValueError(f'{oid}: a cell holds {sorted(c)}, not the summary form {summ} ({", ".join(fields)})')
                by = c.get('by') or {}
                out.append([c.get('schedule'), c['horizon'], c.get('line'), [by.get(d) for d in dims], [c[f] for f in fields], c.get('n_left_out'), c.get('n_kept')])
            return out
        unit, dec = it.get('unit'), it.get('decimals')
        lines = {c.get('line') for c in cells}
        for what, spec in (('unit', unit), ('decimals', dec)):
            if isinstance(spec, dict) and (None in lines or not lines <= set(spec)):
                raise ValueError(f'{oid}: {what} is a map by line ({sorted(spec)}) but the cells carry lines {sorted(map(str, lines))}')
            if what == 'unit' and cells and spec is None:
                raise ValueError(f'{oid}: the manifest gives no unit')
        for t in (list(unit.values()) if isinstance(unit, dict) else [unit] if unit else []):
            if t not in man['unit_tags']:
                raise ValueError(f'{oid}: unit tag {t!r} is not in the manifest unit_tags')
            used.add(t)
        kind = next((k for k in ('not_run', 'pending', 'withheld') if e.get(k)), None)
        cells2 = (o2.get(oid) or {}).get('cells') if oid in o2 else None
        outs.append(dict(id=oid, title=it['title'], metric=it.get('metric'), kind=it.get('kind'), summary=summ, fields=list(fields), dims=dims, unit=unit, decimals=dec, once=bool(it.get('once_not_per_schedule')),
                         switch=it.get('needs_switch'), status=[kind, str(e[kind])] if kind else None, n=[len(cells), len(cells2) if cells2 is not None else None],
                         rows=[rows(cells), rows(cells2) if cells2 is not None else None]))
    return dict(runs=[m1, m2], manifest=man['version'], unit_labels={t: unit_label(man['unit_tags'][t]) for t in sorted(used)}, outputs=outs)


def load_studies():
    import importlib.util
    sp = importlib.util.spec_from_file_location('dash_studies', os.path.join(HERE, 'studies.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m


def build(folder, commit=None, glossary=None, head=None, allo=None, study=None):
    pts, common, metas = [], {}, []
    for f in sorted(glob.glob(os.path.join(folder, 'household*_points.json'))):
        stem, d = f[:-len('_points.json')], json.load(open(f))
        if d['arm'] != 'household':
            continue
        ex = lambda suf: np.load(stem + suf) if os.path.exists(stem + suf) else None
        ser, ser2, ser3, pp = ex('_series.npz'), ex('_series2.npz'), ex('_series3.npz'), ex('_paths.npz')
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
            if ser is not None and f'q/{key}/{SER[0]}' in ser.files:
                q = lambda n: np.asarray(ser[f'q/{key}/{n}'], float)
                bands = lambda a: [[g6(a[i][j]) if np.isfinite(a[i][j]) else None for i in range(3)] for j in RDY]
                r['ser'] = {n: [rnd(q(n)[i][YEARS]) for i in range(3)] for n in SER if n != 'S_pct_gdp'}
                r['ser']['SL_pct_gdp'] = [rnd(q('S_pct_gdp')[i][YEARS]) for i in range(3)]      # the old S series is S + L, exactly
                r['med'] = {n: rnd(q(n)[1][YEARS]) for n in MED1}
                r['rd'] = {n: bands(q(n)) for n in ('L_pct_gdp', 'M1', 'M1a', 'M1b', 'M1c', 'D_pct_gdp')}
                r['rd']['SL_pct_gdp'] = bands(q('S_pct_gdp'))
                fy = (p['measures']['fill'].get('p10_p50_p90') or [None] * 3)[1]
                t0 = int(fy) + 1 if fy else 1                                   # the trough is taken after the median fill year
                r['t0'] = t0
                r['tr'] = {'L': curve_min(q('L_pct_gdp'), t0), 'SL': curve_min(q('S_pct_gdp'), t0)}
                if d['arm'] not in common:
                    common[d['arm']] = {n: [rnd(q(n)[i]) for i in range(3)] for n in COMMON}
                has3 = ser3 is not None and f'q/{key}/{SER3[0][0]}' in ser3.files
                if has3:
                    q3 = lambda n: np.asarray(ser3[f'q/{key}/{n}'], float)
                    for src, nm in SER3:
                        r['ser'][nm] = [rnd(q3(src)[i][YEARS]) for i in range(3)]
                        r['rd'][nm] = bands(q3(src))
                    r['tr']['S'] = curve_min(q3('S_short_pct_gdp'), t0)
                    r['tgt'] = {nm: rnd(q3(src)[1][YEARS]) for src, nm in TGT3}
                    r['draw'] = {n: rnd(q3(n)[1][YEARS]) for n in DRAW3}
                    r['flags'] = {n: rnd(np.asarray(ser3[f'q/{key}/{n}'], float)[YEARS]) for n in FLAG3}
                    r['sc'] = {n: [g6(v) if np.isfinite(v) else None for v in np.asarray(ser3[f'scalar/{key}/{n}'], float)] for n in SCAL3}
                    r['s3'] = 1
                if f'full/{key}/{SER[0]}' in ser.files:
                    fl = lambda n: np.asarray(ser[f'full/{key}/{n}'], float)
                    r['full'] = {n: [rnd(fl(n)[:, j][YEARS]) for j in range(0, fl(n).shape[1], fl(n).shape[1] // SPAG)][:SPAG] for n in SPAGHETTI}
                    r['npaths'] = int(fl('L_pct_gdp').shape[1])
                    if has3 and f'full/{key}/S_short_pct_gdp' in ser3.files:
                        Sf = np.asarray(ser3[f'full/{key}/S_short_pct_gdp'], float)
                        r['full']['S_pct_gdp'] = [rnd(Sf[:, j][YEARS]) for j in range(0, Sf.shape[1], Sf.shape[1] // SPAG)][:SPAG]
                        st = per_path_stats(Sf, fl('L_pct_gdp'), t0)
                        r['trp'] = st['trp']; r['up'] = st['up']
            if ser2 is not None and f'q/{key}/{SER2[0]}' in ser2.files and 'ser' in r:
                q2 = lambda n: np.asarray(ser2[f'q/{key}/{n}'], float)
                for n in SER2:
                    r['ser'][n] = [rnd(q2(n)[i][YEARS]) for i in range(3)]
                r['med'].update({n: rnd(q2(n)[1][YEARS]) for n in MED2 if f'q/{key}/{n}' in ser2.files})
                r['covern'] = rnd(q2('cover_n')[YEARS])
                for n in ('tax_total_pct_gdp', 'tax_wealth_pct_gdp'):
                    r['rd'][n] = [[g6(q2(n)[i][j]) if np.isfinite(q2(n)[i][j]) else None for i in range(3)] for j in RDY]
                r['s2'] = 1
            pts.append(r)
    commits = sorted({m['commit'] for m in metas})
    data = dict(commit=commit or ', '.join(commits), commits=commits, seed=sorted({m['seed'] for m in metas}), paths=sorted({m['paths'] for m in metas}), schedule=metas[0]['schedule'] if metas else None,
                folder=os.path.basename(os.path.abspath(folder)), years=[i + 1 for i in YEARS], rdyears=[i + 1 for i in RDY], common=common, points=pts,
                glossary=glossary if glossary is not None else json.load(open(os.path.join(HERE, 'glossary.json'), encoding='utf-8')), headline=head, allout=allo, studies=study)
    return data


def write(page, data):
    s = open(page, encoding='utf-8').read()
    if START2 in s:                                                                # 258c: inline the study tabs' code, so the glossary check below reads it too
        c, d = s.index(START2), s.index(END2)
        s = s[:c + len(START2)] + '\n' + (open(os.path.join(HERE, 'studies.js'), encoding='utf-8').read() if data.get('studies') else '') + s[d:]
    a, b = s.index(START), s.index(END)
    ao = data.get('allout')
    check_glossary(data['glossary'], s[:a] + s[b:], extra=([o['id'] for o in ao['outputs']] + list(ALLOUT_TERMS)) if ao else ())
    open(page, 'w', encoding='utf-8', newline='\n').write(s[:a + len(START)] + '\nwindow.DATA=' + json.dumps(data, sort_keys=True, separators=(',', ':'), allow_nan=False) + ';\n' + s[b:])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('folder'); ap.add_argument('--commit'); ap.add_argument('--page', default=os.path.join(HERE, 'index.html'))
    ap.add_argument('--headline', help='outputs.json of the headline run (232c)'); ap.add_argument('--headline-commit', help='the commit the headline run was made at (the file holds none)')
    ap.add_argument('--all-outputs', help='outputs.json of the run the All outputs tab shows (242c)'); ap.add_argument('--all-commit', help='the commit that run was made at (the file holds none)')
    ap.add_argument('--no-studies', action='store_true', help='258c: leave out the study tabs and the full-run slot')
    ap.add_argument('--all-compare', help='outputs.json of the run to set beside it (242c)'); ap.add_argument('--all-compare-commit'); ap.add_argument('--all-compare-gains', help='what that run calls its gains when its file holds no label (run 4 record: run 3 is fixed gains)')
    a = ap.parse_args()
    if a.all_compare and not a.all_outputs:
        ap.error('--all-compare needs --all-outputs')
    allo = allout(a.all_outputs, a.all_compare, a.all_commit, a.all_compare_commit, a.all_compare_gains) if a.all_outputs else None
    ST = None if a.no_studies else load_studies()
    study = ST.studies(lambda p: headline(p)) if ST else None
    if study:
        print('studies: every table cell equals its csv:', ST.verify(study), 'cells compared;', len(study['runs']), 'full runs listed')
    d = build(a.folder, a.commit, head=headline(a.headline, a.headline_commit) if a.headline else None, allo=allo, study=study); write(a.page, d)
    print(len(d['points']), 'points,', os.path.getsize(a.page) // 1024, 'KB', a.page)
