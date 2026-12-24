"""Build the results dashboard (brief 373c): python -I results/230c-dashboard/build.py [--page results/230c-dashboard/index.html]
One static page from committed files; no model, no network, the same input gives the same bytes. Every number on the page is a cell of one of these files, copied as the file holds it:
the pace map under the tranche levy (results/268c-council-scenario/pace_map_tranche.csv, 359c), the fund check (fund_check_tranche.csv, 359c) and the fund cap rows (results/361c-fund-cap-fix/fund_cap_fix.csv, 361c),
and, from run 8 (288c): the severity of each of the 32 cases (headline.json, `severity.shortfall`, copied), the share of paths completed by year, the shortfall fan and the one-at-a-time lever ribbons (slim copies of its csv in results/230c-dashboard/data/, made by slim.py), and the predictions table (run-record.md); and, from the 378c run, the current-system comparator (cells.csv rows of the nine taxes with no shock, and reach.csv);
and the assumptions (the rows of model-specs/assumptions-ledger.md, with the measured differences and the completion shares at the reference point of results/362c-ledger-sizes/sizes.json, 366c). The builder fails if a term the page uses has no glossary entry."""
import argparse, csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FILES = dict(map='results/268c-council-scenario/pace_map_tranche.csv', fund='results/268c-council-scenario/fund_check_tranche.csv', cap='results/361c-fund-cap-fix/fund_cap_fix.csv',
             comp='results/230c-dashboard/data/completion.csv', fan='results/230c-dashboard/data/shortfall_fan.csv', rib='results/230c-dashboard/data/ribbons.csv',
             sev='results/181c-final-run/2026-12-11-run8/headline.json', rec='results/181c-final-run/2026-12-11-run8/run-record.md',
             cmpc='results/308c-current-system-comparator/run-49003525254/cells.csv', cmpr='results/308c-current-system-comparator/run-49003525254/reach.csv',
             thr='results/385c-threshold-grid/cells.csv', assume='model-specs/assumptions-ledger.md', sizes='results/362c-ledger-sizes/sizes.json', sizes_report='results/362c-ledger-sizes/report.md')
START, END = '/*DATA:START*/', '/*DATA:END*/'
SIT = {'a': '1.1% growth, net financial and pension', 'b': '2.1% growth, all four classes'}
REF = dict(x=10, n=1)                                                       # the reference point of 359c and 288c's point
DETAIL = (('six median (P10-P90)', 'six, median years (p10-p90)'), ('six never %', 'six not complete by the horizon, % of paths'), ('nine median (P10-P90)', 'nine, median years (p10-p90)'),
          ('nine never %', 'nine not complete by the horizon, % of paths'), ('political fail %', 'political failure flag, % of paths (numerical diagnostic, 1e-9)'), ('fund fail %', 'fund failure flag, % of paths (numerical diagnostic, 1e-9)'), ('unpaid refund %', 'unpaid refund, % of paths'),
          ('gov draw: paths %', 'government draw, % of paths'), ('peak yr', 'peak claim, year'), ('peak claim % GDP', 'peak claim, % of GDP'), ('total, sum of yearly % GDP', 'total claim, sum of yearly % of GDP'),
          ('payer share y30 %', 'payer share at year 30, %'))
FUNDMAP = (('fund fail %', 'fund failure flag, % of paths (numerical diagnostic, 1e-9)'), ('unpaid refund %', 'unpaid refund, % of paths'), ('gov draw: paths %', 'government draw, % of paths'),
           ('peak yr', 'peak claim, year'), ('peak claim % GDP', 'peak claim, % of GDP'), ('total, sum of yearly % GDP', 'total claim, sum of yearly % of GDP'))
BANNER = ('A map of the space, not a forecast. It shows where and how the fund and the replacement fail under a council that never reacts, as shares of paths and, from run 8 (288c), as sizes. '
          'Behavioural effects are not estimated (all set to zero). No pace x or net levy N is chosen. Years past about 100 are a mechanical extrapolation.')
TERMS = ('breach', 'severity', 'persistence', 'runway', 'x', 'N', 'six', 'all nine', 'political failure', 'fund failure', 'unpaid refund', 'never finish', 'gov draw', 'median', 'p10', 'p90', 'L', 'numerical flag', 'cap', 'replace', 'replace_safe', 'rebate')


def read_csv(rel):
    with open(os.path.join(ROOT, rel), newline='', encoding='utf-8') as f:
        return [dict(r, _i=i) for i, r in enumerate(csv.DictReader(f))]


def sev_cells(rel):
    """The `severity.shortfall` block of every case of the run 8 headline, as the file holds it, keyed 'situation|x|levy'."""
    g = json.load(open(os.path.join(ROOT, rel), encoding='utf-8'))['grid']
    return {k: g[k]['severity']['shortfall'] for k in sorted(g)}


def axes_cells(rel):
    """388c: the `axes` block of every case of the headline file (the three failure axes of 382c, shares of paths), as the file holds it, keyed 'situation|x|levy'; None for a case that has none (a run before 342c)."""
    g = json.load(open(os.path.join(ROOT, rel), encoding='utf-8'))['grid']
    return {k: g[k].get('axes') for k in sorted(g)}


AXES_NOTE = ('No axes for this case: the committed headline run (run 8, 288c) was made before the axes (342c) and its file does not hold them. The old flags are not shown in their place. '
             'The run that follows this branch (392c) writes the axes, and this view then reads them from the same file.')


def predictions(rel):
    """The held-or-failed table of run-record.md: id, verdict, number (the file's text)."""
    out = []
    for line in open(os.path.join(ROOT, rel), encoding='utf-8').read().split('\n'):
        m = re.match(r'\| (P\d+) \| (.+?) \| (.+) \|$', line)
        if m:
            out.append(dict(id=m.group(1), verdict=re.sub(r'\*', '', m.group(2)), number=re.sub(r'\*', '', m.group(3)), _i=len(out)))
    return out


def rows_of(rel, cols):
    """Compact rows [*cols, _i] of a csv (the cells as text) for the chart data."""
    return [[r[c] for c in cols] + [r['_i']] for r in read_csv(rel)]


def assumptions(rel):
    """The rows of the ledger tables, as the file holds them: id, what, status, size (the ledger's own text)."""
    out = []
    for line in open(os.path.join(ROOT, rel), encoding='utf-8').read().split('\n'):
        if not re.match(r'\| N\d+ \|', line):
            continue
        c = [x.strip() for x in line.strip().strip('|').split(' | ')]
        if len(c) != 7:
            raise ValueError('a ledger row has %d cells: %s' % (len(c), line[:60]))
        out.append(dict(id=c[0], what=c[1], size=c[3], status=c[5]))
    return sorted(out, key=lambda q: int(q['id'][1:]))


THRCOLS = ('block', 'situation', 'x', 'levy', 'end_gbp', 'path', 'paths', 'breach_pct', 'sev_S4_20plus_pct', 'per_P4_100plus_pct', 'L100_pct_gdp_median', 'maj50_never_pct', 'six_median', 'nine_never_pct')
THRMEAS = (('breach_pct', 'paths with any shortfall year, %'), ('sev_S4_20plus_pct', 'largest annual gap 20% of GDP or more, % of paths'), ('per_P4_100plus_pct', '100 or more years in breach, % of paths'),
           ('L100_pct_gdp_median', 'long reserve L at year 100, median, % of GDP'), ('maj50_never_pct', 'households at half the benchmark never reached, % of paths'), ('six_median', 'six, median years'))
THRPATHS = (('fixed', 'fixed'), ('10m_20y_log_linear', '20 years'), ('10m_50y_log_linear', '50 years'), ('10m_100y_log_linear', '100 years'), ('10m_200y_log_linear', '200 years'))
MEAS = (('political_failure_share', 'political failure flag, pt (numerical diagnostic)', 100), ('borrowing_paths', 'paths with borrowing, pt', 100), ('payer_share_y30', 'payer share at year 30, pt', 100))
CELL = (('six', 'median', 'six median year'), ('nine', 'median', 'nine median year'), ('nine', 'never', 'nine not complete by the horizon, pt'))


def sizes(doc):
    """Switched off minus default for each ledger row of sizes.json, per situation (the file's cells); and the default's completion shares by year (the reference point)."""
    cells, diffs = doc['cells'], []
    for name in sorted({k.split('|')[1] for k in cells if not k.endswith('|default')}):
        row = dict(label=name, d={})
        for s in ('a', 'b'):
            o, d = cells[s + '|' + name], cells[s + '|default']
            vals = [[l, round((o[k] - d[k]) * m, 1)] for k, l, m in MEAS]
            for g, f, l in CELL:
                vals.append([l, round((o[g][f] - d[g][f]) * (100 if f == 'never' else 1), 1)])
            row['d'][s] = vals
        diffs.append(row)
    return diffs, {s: {g: doc['cells'][s + '|default'][g]['by_year'] for g in ('six', 'nine')} for s in ('a', 'b')}


def terms_used(page_text):
    """The glossary terms a page source refers to: G('term') calls and data-g="term" attributes."""
    return sorted(k for k in set(re.findall(r"\bG\('((?:[^'\\]|\\.)*)'", page_text)) | set(re.findall(r'data-g="([^"]+)"', page_text)) if '$' not in k)   # a key built at run time is checked in the headless run


def check_glossary(glossary, page_text):
    need = set(TERMS) | set(terms_used(page_text))
    bad = sorted(t for t in need if not (isinstance(glossary.get(t), dict) and all(glossary[t].get(k) for k in ('name', 'definition', 'ref'))))
    if bad:
        raise ValueError('glossary entry missing or incomplete for: ' + ', '.join(bad))


def build(glossary=None):
    m, f, c = read_csv(FILES['map']), read_csv(FILES['fund']), read_csv(FILES['cap'])
    gl = glossary if glossary is not None else json.load(open(os.path.join(HERE, 'glossary.json'), encoding='utf-8'))
    sizes_doc = json.load(open(os.path.join(ROOT, FILES['sizes']))); diffs, _ = sizes(sizes_doc)
    run = re.search(r'[Rr]un (\d{9,})', open(os.path.join(ROOT, FILES['sizes_report']), encoding='utf-8').read())
    f = [r for r in f if r['cap'] == 'off']
    ex = dict(cmpc=[r for r in read_csv(FILES['cmpc']) if r['unit'] == 'nine' and r['scen'] == 'none'], cmpr=read_csv(FILES['cmpr']), sev=sev_cells(FILES['sev']), axes=axes_cells(FILES['sev']), axes_note=AXES_NOTE, pred=predictions(FILES['rec']), rib=read_csv(FILES['rib']),
              comp=rows_of(FILES['comp'], ('situation', 'x', 'levy', 'year', 'six_done_share', 'nine_done_share')),
              fan=rows_of(FILES['fan'], ('situation', 'x', 'levy', 'year', 'p10', 'p25', 'p50', 'p75', 'p90', 'p95')))
    ex['thr'] = [{k: r[k] for k in THRCOLS + ('_i',)} for r in read_csv(FILES['thr']) if r['block'] in ('A', 'D')]
    return dict(**ex, thrmeas=THRMEAS, thrpaths=THRPATHS, map=m, fund=f, cap=c, assume=assumptions(FILES['assume']), glossary={k: gl[k] for k in sorted(gl) if k in set(TERMS) | set(gl)}, sit=SIT, ref=REF, banner=BANNER,
                xs=sorted({int(r['x']) for r in m}), ns=sorted({int(r['N']) for r in m}), fundns=sorted({int(r['net']) for r in f}), detail=DETAIL, fundmap=FUNDMAP, horizon=sizes_doc['horizon'], diffs=diffs, tol='1e-9',
                lyears=['year 25', 'year 100', 'last year'], ledger=dict(run=run.group(1) if run else '', commit=sizes_doc['commit']),
                src=dict(files=[FILES[k] for k in ('map', 'fund', 'cap', 'assume', 'sizes', 'sev', 'comp', 'fan', 'rib', 'rec', 'thr')], assume=FILES['assume'], fund=FILES['fund']))


def write(page, data):
    s = open(page, encoding='utf-8').read()
    a, b = s.index(START), s.index(END)
    check_glossary(data['glossary'], s[:a] + s[b:])
    open(page, 'w', encoding='utf-8', newline='\n').write(s[:a + len(START)] + '\nwindow.DATA=' + json.dumps(data, sort_keys=True, separators=(',', ':'), allow_nan=False) + ';\n' + s[b:])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--page', default=os.path.join(HERE, 'index.html')); a = ap.parse_args()
    d = build(); write(a.page, d)
    print(len(d['map']), 'map rows,', len(d['fund']), 'fund rows,', len(d['cap']), 'cap rows,', len(d['assume']), 'assumption rows,', os.path.getsize(a.page) // 1024, 'KB', a.page)
