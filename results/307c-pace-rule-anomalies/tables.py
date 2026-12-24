"""307c tables. Reads DIR (the four stages' outputs, whichever exist): python -I results/307c-pace-rule-anomalies/tables.py DIR. Writes DIR/tables.md and DIR/cells.csv. A section that raises says so and the rest runs."""
import sys, os, json, csv, collections, traceback
import numpy as np

D = sys.argv[1] if len(sys.argv) > 1 else 'out'
rd = lambda f: [json.loads(l) for l in open(f'{D}/{f}')] if os.path.exists(f'{D}/{f}') else []
pc = lambda v: '-' if v is None else f'{100 * v:.1f}%'
f1 = lambda v: '-' if v is None or v != v else f'{v:.1f}'
f2 = lambda v: '-' if v is None or v != v else f'{v:.2f}'
L, rows = ['# 307c: the pace-rule jump and two 298c anomalies', ''], []


def section(name, fn):
    try:
        fn()
    except Exception:
        L.extend([f'## {name}', '', 'This section failed:', '```', traceback.format_exc()[-1500:], '```', ''])


def jump():
    J = rd('jump.jsonl')
    if not J:
        return
    L.extend([f"Jump stage: commit {J[0]['commit']}, K 0, situation a, 268c council, scenario none, {len(set(r['seed'] for r in J))} seeds x {J[0]['n']} paths. Fund failure = `insolvent_year > 0`.", '',
              '## 1. Failure against the pace x', '', 'The cut-years of the six = the year the six are fully replaced minus the year of the first cut plus 1 (paths where both happen). "Fail year" is the first fund failure year.', '',
              '| x | paths | fund failure | political failure | six done (share) | six year, median | cut-years of the six (mode; share at the mode) | fail year P10 / P50 / P90 | failing in the six\'s last year | failing the year after |', '|---:|---:|---:|---:|---:|---:|---|---|---:|---:|'])
    by = collections.defaultdict(list)
    for r in J:
        by[r['x']].append(r)
    for x in sorted(by):
        rs = by[x]
        n = sum(r['n'] for r in rs)
        ff = sum(r['fund_failures'] for r in rs)
        pol = sum(r['political_failures'] for r in rs)
        six = np.concatenate([r['six_year'] for r in rs])
        cutv = np.concatenate([np.array(r['six_year']) - np.array(r['first_cut']) + 1 for r in rs])
        ok = (six > 0) & (np.concatenate([r['first_cut'] for r in rs]) > 0)
        mode = collections.Counter(cutv[ok].tolist()).most_common(1)
        fy = np.concatenate([r['first_year'] for r in rs]) if ff else np.array([0])
        off = np.concatenate([r['off_six'] for r in rs]) if ff else np.array([999])
        q = np.percentile(fy, [10, 50, 90]) if ff else [0, 0, 0]
        L.append(f"| {x:g} | {n} | {pc(ff / n)} | {pc(pol / n)} | {pc(ok.sum() / n)} | {f1(float(np.median(six[six > 0])) if (six > 0).any() else None)} | "
                 f"{mode[0][0] if mode else '-'} ({pc(mode[0][1] / max(ok.sum(), 1)) if mode else '-'}) | {q[0]:g} / {q[1]:g} / {q[2]:g} | {pc(float((off == 0).sum() / max(ff, 1)))} | {pc(float((off == 1).sum() / max(ff, 1)))} |")
        rows.append(dict(section='jump', x=x, paths=n, fund_failure=ff / n, political_failure=pol / n, six_year_median=float(np.median(six[six > 0])) if (six > 0).any() else None))
    L.append('')
    L.extend(['## 2. Which paths flip', '', 'Per seed, the paths that fail at the larger x and not at the smaller one (gained), and the reverse (lost), for neighbouring x.', '', '| from x | to x | failing at the lower x | gained | lost |', '|---:|---:|---:|---:|---:|'])
    xs = sorted(by)
    for a, b in zip(xs[:-1], xs[1:]):
        g = lo = fa = 0
        for sd in set(r['seed'] for r in J):
            ra = next(r for r in by[a] if r['seed'] == sd)
            rb = next(r for r in by[b] if r['seed'] == sd)
            sa, sb = set(ra['fail_idx']), set(rb['fail_idx'])
            fa, g, lo = fa + len(sa), g + len(sb - sa), lo + len(sa - sb)
        L.append(f'| {a:g} | {b:g} | {fa} | {g} | {lo} |')
    L.extend(['', '## 3. The failing path against the six and the first cut', '', 'For failing paths, failure year minus the six\'s full-replacement year (`off_six`) and minus the first cut year (`off_cut`); 999 = the six never complete.', '',
              '| x | off_six: <0 | 0 | 1 | 2 to 5 | >5 | never | L empty | L below | L at or above L* |', '|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|'])
    for x in xs:
        rs = by[x]
        off = np.concatenate([r['off_six'] for r in rs]) if any(r['fund_failures'] for r in rs) else np.array([])
        n = max(len(off), 1)
        c = lambda msk: pc(float(msk.sum() / n))
        L.append(f"| {x:g} | {c(off < 0)} | {c(off == 0)} | {c(off == 1)} | {c((off >= 2) & (off <= 5))} | {c((off > 5) & (off < 999))} | {c(off == 999)} | "
                 f"{pc(sum(r['L_empty'] for r in rs) / n)} | {pc(sum(r['L_below'] for r in rs) / n)} | {pc(sum(r['L_at_or_above'] for r in rs) / n)} |")
    L.append('')


def trace():
    if not os.path.exists(f'{D}/trace.jsonl'):
        return
    meta, T = json.load(open(f'{D}/trace_meta.json')), rd('trace.jsonl')
    L.extend(['## 4. The traced path', '', f"Seed {meta['seed']}, the first {meta['n']} paths, K 0, situation a. Failing at x 16.6: {meta['fail_16_6']}; at 16.94: {meta['fail_16_94']}; at both: {meta['both']}; only at 16.94: {len(meta['only_at_16_94'])}; "
              f"only at 16.6: {len(meta['only_at_16_6'])}.", ''])
    pref = ['year', 'S', 'L', 'S_target', 'L_target', 'cash', 'unmet', 'political_n', 'planned', 'extra', 'surplus', 'phi_six', 'phi_all', 'paused', 'started', 'refund_unpaid_year', 'cost_unpaid_year']
    for kind in ('only_at_16_94', 'only_at_16_6'):
        for p in sorted({t['path'] for t in T if t['kind'] == kind})[:2]:
            for x in (16.6, 16.94):
                rs = [t for t in T if t['kind'] == kind and t['path'] == p and t['x'] == x]
                cols = [c for c in pref if c in rs[0]] + [c for c in rs[0] if c not in pref and c not in ('kind', 'path', 'x', 'gdp')][:8]
                L.extend([f'### {kind}, path {p}, x {x:g}', '', '| ' + ' | '.join(cols) + ' |', '|' + '---:|' * len(cols)])
                for t in rs:
                    L.append('| ' + ' | '.join((f'{t[c]:.4g}' if isinstance(t[c], float) else str(t[c])) for c in cols) + ' |')
                L.append('')


def payers():
    if not os.path.exists(f'{D}/payers.json'):
        return
    P = json.load(open(f'{D}/payers.json'))
    yrs = P['years']
    L.extend(['## 5. Why every line passes the threshold (fixed)', '', f"Commit {P['commit']}, situation a, x {P['x']:g}, {P['n']} paths, {P['phases']} phases. Wealth of each base line over the threshold (W0 / (w_min x idx)), median over paths and phases. "
              f"The index grows {100 * P['index_growth']:.2f}% a year on average; a line's wealth growth is its ratio's growth times that.", '',
              '| line | base W / w_min | households k | ' + ' | '.join(f'y{y}' for y in yrs) + ' | first year above, median | never above | growth of wealth a year |', '|---|---:|---:|' + '---:|' * len(yrs) + '---:|---:|---:|'])
    for i, lab in enumerate(P['labels']):
        fy = P['first_year'][i]
        L.append(f"| {lab} | {P['base_ratio'][i]:.2f} | {P['households_k'][i]:.0f} | " + ' | '.join(f"{P['ratio_median'][str(y)][i]:.2f}" for y in yrs) + f" | {f1(fy['median'])} | {pc(fy['never'])} | {pc(P['line_growth'][i])} |")
    L.append('')


def n60():
    R = rd('n60.jsonl')
    if not R:
        return
    d = {r['case']: r for r in R}
    A = R[0]['adults_k']
    L.extend(['## 6. N 60 above fixed', '', f"Commit {R[0]['commit']}, situation a, seed {R[0]['seed']}, {R[0]['n']} paths, medians over paths. Net WDT in £bn, wealth taxed `wbase` in £bn (start-of-year wealth of the lines taxed), eps = the mean marginal rate on it "
              '(`wtau / wbase`), payers percent of adults. Ratios are the case over fixed.', '', '| year | case | payers % | wealth taxed £bn | eps | net £bn | tax £bn | death flows £bn | ratio payers | ratio wealth | ratio eps | ratio net |', '|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|'])
    for y in (1, 10, 20, 30, 40, 50, 55, 59, 60, 61, 65, 70, 80, 90, 100):
        for nm in d:
            r, f = d[nm], d['fixed']
            i = y - 1
            rat = lambda k: (r[k][i] / f[k][i]) if f[k][i] else float('nan')
            L.append(f"| {y} | {nm} | {100 * r['payers'][i] / A:.2f} | {r['wbase'][i]:.0f} | {r['eps'][i]:.4f} | {r['net'][i]:.1f} | {r['tax'][i]:.1f} | {r['death'][i]:.1f} | {rat('payers'):.3f} | {rat('wbase'):.3f} | {rat('eps'):.3f} | {rat('net'):.3f} |")
            rows.append(dict(section='n60', year=y, case=nm, payers_pct=100 * r['payers'][i] / A, wealth_taxed=r['wbase'][i], eps=r['eps'][i], net=r['net'][i], tax=r['tax'][i]))
    for nm in d:
        if nm == 'fixed':
            continue
        s = np.array(d[nm]['net']) - np.array(d['fixed']['net'])
        pos = np.where(s > 0)[0]
        L.append('')
        L.append(f"**{nm}** net above fixed in {int((s > 0).sum())} of 100 years; first year above after year 20: {int(pos[pos >= 20][0]) + 1 if (pos >= 20).any() else '-'}; cumulative net minus fixed's, years 1 to 100: {s.sum():.0f} £bn; years 1 to 59: {s[:59].sum():.0f}; years 60 to 100: {s[59:].sum():.0f}.")
    L.append('')


for nm, fn in (('jump', jump), ('trace', trace), ('payers', payers), ('n60', n60)):
    section(nm, fn)
open(f'{D}/tables.md', 'w').write('\n'.join(L) + '\n')
if rows:
    names = list({k: 0 for r in rows for k in r})
    with open(f'{D}/cells.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=names, restval='')
        w.writeheader()
        w.writerows(rows)
print('\n'.join(L))
