"""292c: the headline table builder (layout fixed here, numbers from stored runs only; the layout is in layout.md).
Run from the repo root: python -I results/292c-headline/tables.py INPUT... [--lines CSV] [--run ID] [--lines-run ID] [--out DIR] [--status CSV]
INPUT is a council run's merged output: a DIR holding council_a.json / council_b.json (what 268c-council-scenario/merge.py writes) or a council.json file (a stored final-run 6 or 7).
Writes into --out: page_<sit>.md (one page per situation) and rows_<sit>.csv (the same rows, one per line, with run id, brief, commit and status). Nothing is chosen here: a row needing a lever or a result that is not stored is a stub naming its dependency.
Status is `provisional` for a number and `open` for a stub until --status (a CSV of key,status) sets it. Dry run on the stored 268c output: see layout.md."""
import sys, os, csv, json, glob, argparse

ap = argparse.ArgumentParser()
ap.add_argument('inputs', nargs='+')
ap.add_argument('--lines', default='results/287c-replaced-revenue/lines.csv')
ap.add_argument('--run', default='47515711843', help='run id of the council run (default: 268c study run that made final-run 6 and 7)')
ap.add_argument('--lines-run', default='47547597082', help='run id of the lines file (default: 287c study run)')
ap.add_argument('--out')
ap.add_argument('--status')
A = ap.parse_args()
SIT = {'a': '1.1% growth, net financial and pension', 'b': '2.1% growth, all four classes'}
ADVS = ('none', 'A1', 'A2', 'A3', 'A4')
TIE = {'a': (13.2, 30.0, 27.3), 'b': (52.8, 39.1, 31.3)}                      # 287c, mean of years 91 to 100, % of GDP: M1a net WDT, R, M1d
ROWS = []


def load_runs():
    out = {}
    for p in A.inputs:
        for f in ([p] if os.path.isfile(p) else sorted(glob.glob(f'{p}/council_*.json'))):
            j = json.load(open(f))
            s = next(k for k, v in SIT.items() if v == j['label'])
            out[s] = j
    return out


def key_stats(j):
    return {(r['case'], r['scenario'], r['measure'], r['decade_end_year']): r for r in j['stats']}


def fmt(r, d=2, share=False):
    if r is None:
        return 'n/a'
    if 'p10' not in r and 'share' not in r:
        return f'not by the horizon ({100 * r["never_share"]:.0f}% of paths do not reach it)'
    if share or 'p10' not in r:
        return f'{100 * r["share"]:.1f}% ({100 * r["share_lo"]:.1f} to {100 * r["share_hi"]:.1f})'
    s = ' / '.join(f'{r[k]:,.{d}f}' for k in ('p10', 'median', 'mean', 'p90'))
    return s + (f' (not by the horizon {100 * r["never_share"]:.0f}%)' if r.get('never_share', 0) >= 0.005 else '')


def add(s, item, row, value, unit, run, brief, commit, dep=None):
    ROWS.append(dict(sit=s, item=item, row=row, value=value if dep is None else f'STUB: needs {dep}', unit=unit, run=run if dep is None else '', brief=brief if dep is None else '', commit=commit if dep is None else '', status='provisional' if dep is None else 'open'))


def lines_rows():
    rows = list(csv.DictReader(open(A.lines)))
    meta = json.load(open(os.path.join(os.path.dirname(A.lines), 'meta.json')))
    return {(r['sit'], r['scenario'], r['line'], r['kind'], int(r['year'])): r for r in rows}, meta


def build(s, j, L, meta):
    c, F, bri, com = 'council', key_stats(j), '268c', j['commit'][0]
    run = A.run
    g = lambda case, adv, m, dec=None: F.get((case, adv, m, dec))
    # 1. Replaced
    for m, nm in (('replaced_six', 'six'), ('replaced_nine', 'nine')):
        for y in (30, 50, 100):
            add(s, '1 replaced', f'share of the {nm} replaced, year {y} (P10 / median / mean / P90)', fmt(g(c, 'none', m, y), 3), 'fraction of the receipts', run, bri, com)
        for y in (25, 50, 75, 100):
            add(s, '1 replaced', f'share of paths with the {nm} complete by year {y}', None, 'share of paths', None, None, None, 'the per-path years_six and years_nine (full_<sit>_*.npz of the run; council.json holds percentiles only)')
        r = g(c, 'none', f'years_{nm}')
        add(s, '1 replaced', f'share not complete by the horizon, the {nm}', f'{100 * r["never_share"]:.1f}%', 'share of paths not complete by the horizon (a completion share, not a failure verdict)', run, bri, com)
    # 2. Net effective rate
    for m, nm, u in (('median_payer', 'median payer: net WDT in life', '% of start-of-year wealth, decade ending'), ('M2', 'burden, revenue-weighted', '% of wealth, decade ending'), ('M2b', 'cash-flow burden', '% of income, decade ending'),
                     ('receipts_x_income_tax', 'WDT receipts', 'times today\'s income tax receipts, decade mean'), ('replaced_x_income_tax', 'revenue replaced (M1d)', 'times today\'s income tax receipts, decade mean')):
        for y in (30, 50, 100):
            add(s, '2 net effective rate', f'{nm}, year {y} (P10 / median / mean / P90)', fmt(g(c, 'none', m, y), 3), u, run, bri, com)
    add(s, '2 net effective rate', 'revenue as a wealth-tax equivalent, whole run', fmt(g(c, 'none', 'revenue_pct_wealth'), 3), 'receipts as % of payer wealth, mean of 100 years', run, bri, com)
    add(s, '2 net effective rate', 'net effective rate, mean and median taxpayer, at the ruled point', None, '% of wealth and of income', None, None, None, '286c (the rate frontier) and the author\'s ruling 3 in 288c')
    add(s, '2 net effective rate', 'the same by wealth band', None, '% of wealth and of income', None, None, None, 'a per-band output of the run (not in council.json); 288c names it')
    add(s, '2 net effective rate', 'default levy as credited against the shareholder', None, 'any row above', None, None, None, '285c and ruling 4 in 288c (the stored runs hold the 2.82% levy of GDP uncredited)')
    # 3. Completion time
    for m, nm in (('years_six', 'the six, years from the start'), ('years_nine', 'the nine, years from the start'), ('calendar_year_nine', 'the nine, calendar year of the run')):
        add(s, '3 completion time', f'{nm} (P10 / median / mean / P90; paths that reach it)', fmt(g(c, 'none', m), 1), 'years', run, bri, com)
    # 4. Derived: pounds, the person
    lrun, lcom = A.lines_run, meta['commit']
    for line, nm in (('M1a', 'net WDT (M1a)'), ('relief', 'R = M1a + M1b + M1c'), ('M1d', 'revenue replaced (M1d)')):
        for y in (30, 50, 100):
            r = L.get((s, 'none', line, 'decade', y))
            add(s, '4 derived', f'{nm}, years {y - 9} to {y}, £bn a year (P10 / median / mean / P90)', ' / '.join(f'{float(r[k]):,.1f}' for k in ('p10_bn', 'median_bn', 'mean_bn', 'p90_bn')), f'£bn at the model\'s base-year GDP £{meta["gdp0_bn"]:,.2f}bn', lrun, '287c', lcom)
    add(s, '4 derived', 'the same on a current GDP base', None, '£bn', None, None, None, 'ruling 6 in 288c (pack base £2,211.48bn or ONS 2025 £3,044.6bn)')
    for y in (30, 50, 100):
        for p in ('p25', 'p50', 'p75', 'p90'):
            add(s, '4 derived', f'non-payer saving from the six retired taxes, year {y}, reference worker, {p} (P10 / median / mean / P90)', fmt(g(c, 'none', f'M4c_y{y}_{p}'), 1), '£ a month, the six only; no incidence of income tax, NICs or VAT (287c)', run, bri, com)
    add(s, '4 derived', 'the average person\'s taxes once the nine are replaced', None, '£ a year', None, None, None, 'the nine retired (no path retires all nine by year 30, 287c) and a model of the incidence of income tax, NICs and VAT')
    # 5. Scenarios
    for adv in ADVS:
        pf = g(c, adv, 'political_failure')
        add(s, '5 scenarios', f'no political failure flag (numerical diagnostic, 1e-9 of GDP), scenario {adv}', fmt(dict(share=1 - pf['share'], share_lo=1 - pf['share_hi'], share_hi=1 - pf['share_lo'])), 'share of paths, Wilson 95%', run, bri, com)
        add(s, '5 scenarios', f'fund failure flag (numerical diagnostic, 1e-9 of GDP), scenario {adv}', fmt(g(c, adv, 'fund_failure'), share=True), 'share of paths, Wilson 95%', run, bri, com)
        add(s, '5 scenarios', f'the three failure axes (severity, persistence, lowest runway from year 50), scenario {adv}', None, 'share of paths in each band', None, None, None, 'a run that writes the axes (342c, 370c); the stored council runs hold the flags only (392c)')
        add(s, '5 scenarios', f'the nine complete, scenario {adv}: years (P10 / median / mean / P90)', fmt(g(c, adv, 'years_nine'), 1), 'years', run, bri, com)


def tie(runs, L, meta):
    """The early check: the stored lines reproduce 287c's figures, and the council run's own M1a agrees with the lines file."""
    bad = []
    for s, j in runs.items():
        got = tuple(round(float(L[(s, 'none', k, 'decade', 100)]['mean_pct']), 1) for k in ('M1a', 'relief', 'M1d'))
        if got != TIE[s]:
            bad.append(f'{s}: lines.csv gives {got}, 287c gives {TIE[s]}')
        m = key_stats(j)[('council', 'none', 'receipts_pct_gdp', 100)]['mean']
        if abs(m - float(L[(s, 'none', 'M1a', 'decade', 100)]['mean_pct'])) > 1e-3:
            bad.append(f'{s}: council M1a {m} against lines {L[(s, "none", "M1a", "decade", 100)]["mean_pct"]}')
    return bad


def main():
    runs, (L, meta) = load_runs(), lines_rows()
    out = A.out or (A.inputs[0] if os.path.isdir(A.inputs[0]) else 'results/292c-headline/dry-run')
    os.makedirs(out, exist_ok=True)
    bad = tie(runs, L, meta)
    print('early check (287c figures, years 91 to 100, mean % of GDP: net WDT, R, M1d):', 'FAILED' if bad else 'ok ' + str(TIE))
    for b in bad:
        print('  ', b)
    for s, j in sorted(runs.items()):
        ROWS.clear()
        build(s, j, L, meta)
        st = dict(csv.reader(open(A.status))) if A.status else {}
        for i, r in enumerate(ROWS):
            r['key'] = f'{s}|{r["item"]}|{r["row"]}'
            r['status'] = st.get(r['key'], r['status'])
        flds = ('key', 'sit', 'item', 'row', 'value', 'unit', 'run', 'brief', 'commit', 'status')
        with open(f'{out}/rows_{s}.csv', 'w', newline='') as f:
            w = csv.DictWriter(f, flds)
            w.writeheader()
            w.writerows(ROWS)
        L_ = [f'# Headline table, situation ({s}) {SIT[s]} (generated by results/292c-headline/tables.py; do not edit)', '',
              f'Council run {A.run} (brief 268c, commit {j["commit"][0]}, {j["paths"]} paths, x {j["x"]}, seed {j["seed"]}); lines from run {A.lines_run} (brief 287c, commit {meta["commit"]}). Cells are P10 / median / mean / P90 over paths unless said. '
              'Status: provisional until a reading sets it; open = a stub with its dependency. No lever is chosen here.', '']
        for item in dict.fromkeys(r['item'] for r in ROWS):
            L_ += [f'## {item}', '', '| row | value | unit | run | brief | commit | status |', '|---|---|---|---|---|---|---|']
            L_ += [f'| {r["row"]} | {r["value"]} | {r["unit"]} | {r["run"]} | {r["brief"]} | {r["commit"]} | {r["status"]} |' for r in ROWS if r['item'] == item]
            L_.append('')
        open(f'{out}/page_{s}.md', 'w').write('\n'.join(L_))
        print(f'({s}): {len(ROWS)} rows, {sum(r["status"] == "open" for r in ROWS)} stubs -> {out}/page_{s}.md')
    sys.exit(1 if bad else 0)


main()
