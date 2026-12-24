"""409c S3 tables: the cells.csv of the sweep parts (400c's cell rows) to tables.md, held-out seeds only (20261125, 20261201), each two-phase rule beside the single-phase rule at the same fast pace x.
Usage: python -I results/409c-limits-of-the-nine/report.py OUT_DIR PART_DIR [PART_DIR ...]
`qualifies vs x 34` is the same test against the single-phase rule at x 34. A rule QUALIFIES when, in the no-shock cell of both situations, its nine median is under the single-phase rule's at the same x and its breach is at most 5 %. `worst14` is the largest breach over the 14 cells."""
import csv, sys, statistics as st

HELD = ('20261125', '20261201')
KEY = ('p2_f', 'p2_year', 'p2_cover')
M = ('breach_pct', 'nine_median', 'nine_never_pct', 'six_from_start_median', 'payers_y100_pct')


def main(out, parts):
    rows = [r for p in parts for r in csv.DictReader(open(f'{p}/cells.csv')) if r['seed'] in HELD and r['status'] == 'ok']
    rules = {}
    for r in rows:
        rules.setdefault(r['rule'], []).append(r)
    info = {}
    for rid, rs in rules.items():
        cell = lambda sit, scen, k: st.mean(float(r[k]) for r in rs if r['situation'] == sit and r['scenario'] == scen)           # the mean of the two held-out seeds
        d = dict(x=float(rs[0]['x']), p2='|'.join(f'{k}={rs[0][k]}' for k in KEY if rs[0][k] != 'off') or 'single', cells=len({(r['situation'], r['scenario']) for r in rs}))
        for sit in ('a', 'b'):
            for k in M:
                d[f'{k}_{sit}'] = cell(sit, 'none', k)
        d['worst14'] = max(st.mean(float(r['breach_pct']) for r in rs if (r['situation'], r['scenario']) == c) for c in {(r['situation'], r['scenario']) for r in rs})
        info[rid] = d
    single = {d['x']: d for d in info.values() if d['p2'] == 'single'}
    for d in info.values():
        s = single.get(d['x'])
        d['qualifies'] = bool(s and d['p2'] != 'single' and all(d[f'nine_median_{x}'] < s[f'nine_median_{x}'] and d[f'breach_pct_{x}'] <= 5.0 for x in ('a', 'b')))
        ref = single.get(34.0)                                                       # the council as it stands (400c's reference pace): a faster fast phase may beat it though it cannot beat its own pace
        d['qualifies_ref'] = bool(ref and d['p2'] != 'single' and all(d[f'nine_median_{x}'] < ref[f'nine_median_{x}'] and d[f'breach_pct_{x}'] <= 5.0 for x in ('a', 'b')))
    f = lambda v: f'{v:.1f}'
    o = ['# 409c S3: the two-phase council against the single-phase council (held-out seeds, no-shock cell; the nine median counts a never as the horizon + 1)', '',
         '| x | rule | nine a | nine b | never a % | never b % | breach a % | breach b % | six from start a | six from start b | payers y100 a % | payers y100 b % | worst14 breach % | qualifies | qualifies vs x 34 |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for d in sorted(info.values(), key=lambda d: (d['x'], d['p2'] != 'single', d['p2'])):
        o.append(f"| {d['x']:g} | {d['p2']} | {f(d['nine_median_a'])} | {f(d['nine_median_b'])} | {f(d['nine_never_pct_a'])} | {f(d['nine_never_pct_b'])} | {f(d['breach_pct_a'])} | {f(d['breach_pct_b'])} | "
                 f"{f(d['six_from_start_median_a'])} | {f(d['six_from_start_median_b'])} | {f(d['payers_y100_pct_a'])} | {f(d['payers_y100_pct_b'])} | {f(d['worst14'])} | {'yes' if d['qualifies'] else ''} | {'yes' if d['qualifies_ref'] else ''} |")
    o += ['', f"Rules read: {len(info)}; qualifying: {sum(d['qualifies'] for d in info.values())} (against the single-phase x 34: {sum(d['qualifies_ref'] for d in info.values())}); cells a rule is missing: {sum(d['cells'] != 14 for d in info.values())}."]
    open(f'{out}/tables.md', 'w').write('\n'.join(o) + '\n')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
