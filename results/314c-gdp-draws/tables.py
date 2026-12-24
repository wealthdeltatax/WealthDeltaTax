"""314c tables. Run: python -I results/314c-gdp-draws/tables.py DIR. Reads what the stage wrote: check.json (stage check), base.jsonl (stage base), or rows/marks/checks.jsonl (stages cmp_*, which are 308c's own tables run on that leg's output).
base: per (situation, mode) pooled over the seeds: time to 100% of the six and of the nine (median, share never), fund failure (an insolvent year), political failure (a political event), and the refund promise: share of paths with unpaid refunds or costs, and the 310c severity over failing paths (median / max)."""
import sys, json, os, subprocess, traceback
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
MD = []
w = lambda s='': MD.append(s)


def check():
    d = json.load(open(f'{OUT}/check.json'))
    s = d['sample']
    w('# 314c check: the history draw against the sample and against constant')
    w()
    w(f"Commit {d['commit']}. Sample ({s['n']} years {s['years'][0]}-{s['years'][1]}): GDP growth mean {s['gdp_mean_pct']:.2f}%, SD {s['gdp_sd_pt']:.2f} points, lag-1 {s['gdp_lag1']:.2f}; return mean {s['return_mean_pct']:.2f}%; correlation of return and GDP growth {s['corr_return_gdp']:.3f} (se {s['corr_se']:.3f}). "
      f"The council's constant is {s['gdp_g_pct']:.3f}% (the sample mean less {s['anchor_removed_pct']:.2f} points: the re-anchoring). Draw constants: SD {s['draw_constants']['SD_pt']:.2f} points, lag-1 {s['draw_constants']['PHI']}, correlation {s['draw_constants']['RHO']}.")
    w()
    w('| seed | paths | constant: equals np.full | history mean % (se) | vs 1.57 | SD pt | lag-1 | corr (se) | min growth % | share <0 |')
    w('|---|---:|---|---:|---:|---:|---:|---:|---:|---:|')
    for r in d['rows']:
        h, c = r['history'], r['constant']
        w(f"| {r['seed']} | {r['paths']} | {c['all_equal_to_gdp_g']} | {h['mean_pct']:.3f} ({h['mean_pct_se']:.3f}) | {h['mean_pct'] - c['gdp_g_pct']:+.3f} | {h['sd_pt']:.2f} | {h['lag1']:.2f} | {h['corr']:.3f} ({h['corr_se']:.3f}) | {h['min_pct']:.1f} | {h['share_neg']:.3f} |")
    w()


def _q(a, p):
    a = np.asarray([x for x in a if x == x], float)
    return float(np.percentile(a, p)) if a.size else float('nan')


def base():
    rows = [json.loads(l) for l in open(f'{OUT}/base.jsonl')]
    w('# 314c study (i): the council base cell, constant against history')
    w()
    w(f"Seeds {sorted({r['seed'] for r in rows})}, 200 paths each, pooled; the same returns in both modes (GDP is the only change). Time = years from the start to 100% of the group (median over paths that get there); never = share of paths that do not.")
    w()
    w('| situation | GDP | x | six median | six never | nine median | nine never | fund fail | political fail | refund promise broken | severity median | severity max |')
    w('|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
    for sit in sorted({r['sit'] for r in rows}):
        for mode in ('constant', 'history'):
            rs = [r for r in rows if r['sit'] == sit and r['mode'] == mode]
            if not rs:
                continue
            cat = lambda k: [v for r in rs for v in r[k]]
            six, nine = cat('six'), cat('nine')
            fail = np.array([(a or 0) > 0 or (b or 0) > 0 for a, b in zip(cat('refund_unpaid'), cat('cost_unpaid'))])
            sevk = next(iter(rs[0]['sev']))
            sv = np.array([x for r in rs for x in r['sev'][sevk]], float)
            sv = sv[fail] if sv.shape == fail.shape else sv
            w(f"| {sit} | {mode} | {rs[0]['x']:.4g} | {_q(six, 50):.1f} | {100 * np.mean(np.isnan(six)):.0f}% | {_q(nine, 50):.1f} | {100 * np.mean(np.isnan(nine)):.0f}% | {100 * np.mean(cat('fund_fail')):.1f}% | "
              f"{100 * (1 - np.mean(cat('success'))):.1f}% | {100 * fail.mean():.1f}% | {_q(sv, 50):.2f} | {float(np.nanmax(sv)) if sv.size else float('nan'):.2f} |")
    w()
    w(f"Severity is `{sevk}` of out_revenue._severity (310c), over failing paths.")
    w()


def cmp_():
    m = json.load(open(f'{OUT}/meta_cmp.json'))
    w(f"# 314c study (ii): the 308c comparator, GDP mode `{m['mode']}` (commit {m['commit']})")
    w()
    w('The tables below are 308c\'s own (tables.py of results/308c-current-system-comparator) on this leg\'s output. The `constant` leg repeats 308c; the `history` leg gives both systems the GDP draw.')
    w()
    r = subprocess.run([sys.executable, '-I', 'results/308c-current-system-comparator/tables.py', OUT], capture_output=True, text=True)
    w(r.stdout[-200000:] if r.returncode == 0 else f'*308c tables failed: {r.stderr.strip().splitlines()[-1] if r.stderr.strip() else r.returncode}*')
    p = f'{OUT}/tables.md'
    if os.path.exists(p):
        w(open(p).read())


for name, f, need in (('check', check, 'check.json'), ('base', base, 'base.jsonl'), ('cmp', cmp_, 'meta_cmp.json')):
    if os.path.exists(f'{OUT}/{need}'):
        try:
            f()
        except Exception:
            w(f'*This section failed ({name}): {traceback.format_exc().splitlines()[-1]}*')
            w()
open(f'{OUT}/tables_314c.md', 'w').write('\n'.join(MD))
print('\n'.join(MD))
