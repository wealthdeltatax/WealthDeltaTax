"""258c: the data of the study tabs and the full-run slot. Read by build.py (`studies(root)`); nothing here runs the model.
Every table is a csv of results/<study>/ copied as it stands (numbers as numbers, text as text, empty and nan as null, no rounding, no new statistic): {src, cols, rows}.
`verify(data, root)` rereads each csv with the csv module and fails unless every stored cell equals the file's (the check the brief asks for: numbers on the page equal the csv).
The full-run slot (`runs`) lists every results/final-run/*/outputs.json found, with the record of the run (README row, validation.md) and the cells of the headline tab (build.headline)."""
import csv, glob, hashlib, json, math, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

# id: (csv under results/, the columns kept (None: all))
TABLES = {
    'hc_boundary': ('headline-corrected/boundary.csv', None),
    'hc_growth': ('headline-corrected/growth.csv', ('s', 'case', 'growth_median_pct', 'growth_mean_pct', 'growth_p10_pct', 'growth_p90_pct', 'target_pct')),
    'hc_by_x': ('headline-corrected/by_s_x.csv', None),
    'h247_boundary': ('headline-cases/boundary.csv', None),
    'h247_growth': ('headline-cases/growth.csv', ('s', 'growth_median_pct', 'growth_p10_pct', 'growth_p90_pct')),
    'h247_by_x': ('headline-cases/by_s_x.csv', ('s', 'x', 'success', 'success_lo', 'success_hi', 'fund_failure', 'fund_lo', 'fund_hi')),
    'wg': ('wealth-growth/boundary.csv', None),
    'ri': ('reinvest/summary.csv', None),
    'dc': ('double-count/mapping.csv', None),
    'gap': ('gap/summary.csv', None),
    'gap_shares': ('gap/gap_shares.csv', None),
    'gap_factors': ('gap/factor_gap_by_decade.csv', None),
    'ct': ('council-two/table_all.csv', ('case', 's', 'x', 'adverse', 'political_success', 'fund_failure', 'never_started', 'phi6_mean_y30', 'phi6_mean_y50', 'phi6_mean_y100', 'area_ratio_median',
                                           'years_to_complete_six_median', 'six_complete_share', 'deferral_years_median', 'deferral_size_median', 'reversals_per_path', 'reversal_share_paths',
                                           'L_over_Lstar_y50', 'L_over_Lstar_y100', 'L_zero_y100')),
    'cc': ('council-corrected/table_all.csv', ('case', 'code', 'reinvestment', 'x', 'scenario', 'paths', 'success', 'success_lo', 'success_hi', 'fund_failure', 'reversals_per_path', 'phi6_y30', 'phi6_y50', 'phi6_y100',
                                                'years_to_complete_six_med', 'growth_pct')),
    'cc_boundary': ('council-corrected/boundary.csv', None),
    'cr': ('council-rule/table_all.csv', ('case', 'x', 'political_success', 'fund_failure', 'T_six_0.9_p50', 'T_six_0.9_never', 'L_zero_year100', 'L_zero_ever')),
    'p2': ('phase-two/by_case_x.csv', ('case', 'label', 'x', 'political_success', 'fund_failure', 'unmet_share_pct_failing_med', 'T_six_0p5_med', 'T_six_0p5_never', 'T_six_0p9_med', 'T_six_0p9_never',
                                         'nine_replaced_end_pct', 'six_replaced_end_pct', 'phase_two_replaced_end_pct', 'L_zero_at_year100_share')),
    'p2_boundary': ('phase-two/boundary.csv', None),
    'p2_series': ('phase-two/series_by_case_x.csv', ('case', 'x', 'series', 'y10_med', 'y25_med', 'y50_med', 'y100_med')),
    'idx_boundary': ('index-sensitivity/boundary.csv', None),
    'idx_success': ('index-sensitivity/political_success.csv', None),
    'idx_fund': ('index-sensitivity/fund_by_decade.csv', None),
    'idx_rate': ('index-sensitivity/rate_distribution.csv', ('case', 'x', 'year', 'payers_m', 'head_mean_rate', 'wealth_wtd_rate')),
    'ld_L': ('l-diagnostics/L_series_x5.csv', None),
    'ld_cases': ('l-diagnostics/item1_cases.csv', None),
    'ld_bridge': ('l-diagnostics/item1_peak_to_zero_bridge.csv', None),
    'ld_return': ('l-diagnostics/item2_fund_return.csv', ('x', 'case', 'subset', 'political_failure', 'L_pct_gdp_median_y30', 'L_pct_gdp_median_y60')),
    'ld_target': ('l-diagnostics/item3_target_bridge.csv', ('x', 'n', 'paused_path_share', 'share_target_only', 'share_assets_only', 'share_either_alone', 'share_together_only', 'political_failure')),
}
# what a case letter or code means, from the reports of the study (a label, not a number)
IDX_CASES = {'a': 'GDP per head (the model)', 'b': 'mean wealth per adult', 'c': 'median wealth per adult', 'd': 'fixed real pounds (no indexation)', 'f': 'GDP per head times wealth drift (one-sided)'}
P2_CASES = {'a': 'as now', 'b': 'six taxes only', 'c': 'half pace (m 0.05)', 'd': 'gated', 'e': 'double pace (m 0.2)'}
README_ROW = re.compile(r'^\|\s*`results/final-run/([^`/]+)/`\s*\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|')


def cell(v):
    """A csv cell as the page keeps it: a number as a float, empty and nan as null, anything else as text."""
    if v is None or v.strip() == '' or v.strip().lower() == 'nan':
        return None
    try:
        f = float(v)
    except ValueError:
        return v
    return f if math.isfinite(f) else None


def table(rel, cols=None, root=ROOT):
    with open(os.path.join(root, 'results', rel), encoding='utf-8', newline='') as fh:
        rd = csv.reader(fh)
        head = next(rd)
        keep = [h for h in head if cols is None or h in cols]
        if cols is not None and set(cols) - set(head):
            raise ValueError(f'{rel}: no column {sorted(set(cols) - set(head))}')
        ix = [head.index(h) for h in keep]
        rows = [[cell(r[i]) for i in ix] for r in rd if r]
    return dict(src='results/' + rel, cols=keep, rows=rows)


def readme_rows(root=ROOT):
    """The README table of results/final-run: folder -> (brief, run id, sha, status). A folder the README does not list gets no row."""
    out = {}
    p = os.path.join(root, 'results', 'final-run', 'README.md')
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            m = README_ROW.match(line)
            if m:
                out[m.group(1)] = tuple(re.sub(r'[*`]', '', g).strip() for g in m.groups()[1:])
    return out


def run_record(folder, root=ROOT):
    """validation.md and run-record.md of one run folder: the validator result, and the sha256 the record states (the page also computes the file's own)."""
    d = os.path.join(root, 'results', 'final-run', folder)
    val = open(os.path.join(d, 'validation.md'), encoding='utf-8').read() if os.path.exists(os.path.join(d, 'validation.md')) else ''
    rec = open(os.path.join(d, 'run-record.md'), encoding='utf-8').read() if os.path.exists(os.path.join(d, 'run-record.md')) else ''
    m = re.search(r'\b(PASS|FAIL)\b[^.\n]*?(\d+) errors?(?:, (\d+) warnings?)?', val)
    sha = re.search(r'sha256[`:\s]*`?([0-9a-f]{64})', val) or re.search(r'sha256[`:\s]*`?([0-9a-f]{64})', rec)
    title = rec.splitlines()[0].lstrip('# ').strip() if rec else ''
    return dict(validator=(m.group(0) if m else None), errors=(int(m.group(2)) if m else None), warnings=(int(m.group(3)) if m and m.group(3) else None),
                sha_stated=(sha.group(1) if sha else None), has_validation=bool(val.strip()), title=title)


def runs(headline, root=ROOT):
    """Every results/final-run/*/outputs.json: record, README status, the five points and the headline cells. `headline` is build.headline (path, commit) -> dict."""
    rd, out = readme_rows(root), []
    for f in sorted(glob.glob(os.path.join(root, 'results', 'final-run', '*', 'outputs.json'))):
        folder = os.path.basename(os.path.dirname(f))
        raw = open(f, 'rb').read()
        doc = json.loads(raw.decode('utf-8')); arm = doc['run'].get('arm') or {}
        h = headline(f)
        brief, run_id, sha, status = rd.get(folder, (None, None, None, None))
        low = (status or '').lower()
        baseline = 'no' if ('not a baseline' in low or 'superseded' in low) else 'reproduces' if 'reproduces' in low else 'yes' if 'current' in low else 'unlisted'
        pts = [dict(point=t['point'], status=t.get('status'), shortfalls=sorted((t.get('shortfalls') or {}).keys())) for t in (arm.get('targets') or [])]
        out.append(dict(folder=folder, file=os.path.relpath(f, root).replace(os.sep, '/'), sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw), brief=brief, run_id=run_id, commit=sha, readme_status=status, baseline=baseline,
                        size=arm.get('size'), seed=doc['run'].get('seed'), paths=doc['run'].get('paths'), draws=doc['run'].get('level2_draws'), run_date=doc['run'].get('run_date'), status=doc['run'].get('status'),
                        gains=arm.get('gains'), met=arm.get('met'), failed=list(arm.get('failed') or []), points_in_file=arm.get('points') or [], targets=pts, record=run_record(folder, root),
                        cells=h['cells'], missing=h['missing'], schedules=h['schedules'], horizons=h['horizons'], bands=h['bands']))
    return out


COUNCIL_CASES = ('council', 'P0', 'G1', 'P0par')
COUNCIL_FIELDS = ('p10', 'median', 'mean', 'p90', 'never_share')


def council(root=ROOT):
    """268c: every results/final-run/*/council.json (a council-scenario record, not a model outputs file). Cells are the record's own numbers: success and fund failure shares for every case and scenario;
    p10, median, mean, p90 and never share of every measure for the four cases in the base scenario and for the council in the adverse ones."""
    rd, out = readme_rows(root), []
    for f in sorted(glob.glob(os.path.join(root, 'results', 'final-run', '*', 'council.json'))):
        folder = os.path.basename(os.path.dirname(f))
        raw = open(f, 'rb').read()
        doc = json.loads(raw.decode('utf-8'))
        brief, run_id, sha, status = rd.get(folder, (None, None, None, None))
        shares, rows = [], {}
        for r in doc['stats']:
            if r['measure'] in ('political_failure', 'fund_failure'):
                shares.append([r['case'], r['scenario'], r['measure'], r['share'], r['share_lo'], r['share_hi']])
            elif r['measure'] != 'started' and (r['scenario'] == 'none' or r['case'] == 'council'):
                rows.setdefault(r['case'] + '|' + r['scenario'], []).append([r['measure'], r['decade_end_year']] + [r.get(k) for k in COUNCIL_FIELDS])
        out.append(dict(folder=folder, file=os.path.relpath(f, root).replace(os.sep, '/'), sha256=hashlib.sha256(raw).hexdigest(), brief=brief, run_id=run_id, commit=sha, readme_status=status,
                        label=doc['label'], paths=doc['paths'], x=doc['x'], seed=doc['seed'], shares=shares, rows=rows))
    return out


def studies(headline, root=ROOT):
    t = {k: table(rel, cols, root) for k, (rel, cols) in TABLES.items()}
    return dict(tables=t, idx_cases=IDX_CASES, p2_cases=P2_CASES, runs=runs(headline, root), council=council(root))


def verify(data, root=ROOT):
    """Fail unless every stored table cell equals the csv's (an independent reread), every stored table has all its rows, and every run's stored sha256 is the file's. Returns the number of cells compared."""
    n = 0
    for k, tb in data['tables'].items():
        with open(os.path.join(root, tb['src']), encoding='utf-8', newline='') as fh:
            rows = list(csv.reader(fh))
        head, body = rows[0], [r for r in rows[1:] if r]
        if len(body) != len(tb['rows']):
            raise ValueError(f'{k}: {len(tb["rows"])} rows stored, {len(body)} in {tb["src"]}')
        for i, (a, b) in enumerate(zip(tb['rows'], body)):
            for c, v in zip(tb['cols'], a):
                want = cell(b[head.index(c)])
                if want != v:
                    raise ValueError(f'{k} row {i} column {c}: stored {v!r}, csv {b[head.index(c)]!r}')
                n += 1
    for r in data.get('council', ()):
        raw = open(os.path.join(root, r['file']), 'rb').read()
        if hashlib.sha256(raw).hexdigest() != r['sha256']:
            raise ValueError(f'{r["folder"]}: sha256 differs from the file')
        got = {(q['case'], q['scenario'], q['measure'], q['decade_end_year']): q for q in json.loads(raw.decode('utf-8'))['stats']}
        for case, adv, m, *v in r['shares']:
            if v != [got[case, adv, m, None][k] for k in ('share', 'share_lo', 'share_hi')]:
                raise ValueError(f'{r["folder"]} {case} {adv} {m}: share differs from the file')
            n += 3
        for key, rows in r['rows'].items():
            case, adv = key.split('|')
            for m, dec, *v in rows:
                if v != [got[case, adv, m, dec].get(k) for k in COUNCIL_FIELDS]:
                    raise ValueError(f'{r["folder"]} {key} {m} {dec}: differs from the file')
                n += len(v)
    for r in data['runs']:
        if hashlib.sha256(open(os.path.join(root, r['file']), 'rb').read()).hexdigest() != r['sha256']:
            raise ValueError(f'{r["folder"]}: sha256 differs from the file')
    return n
