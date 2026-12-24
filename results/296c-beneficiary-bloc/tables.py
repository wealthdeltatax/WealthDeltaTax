"""296c: tables of the beneficiary bloc. Run from the repo root: python -I results/296c-beneficiary-bloc/tables.py DIR
Reads run.py's output in DIR; writes tables.md, bloc_by_year.csv and summary.csv. Paths of all the seeds in DIR are pooled. Shares are percent of households; cells are P10 / mean / P90 over paths."""
import sys, json, csv, glob
import numpy as np

D = sys.argv[1]
M = json.load(open(f'{D}/meta.json'))
SITS = {'a': '(a) 1.1% growth, net financial and pension', 'b': '(b) 2.1% growth, all four classes'}
ADVS = ('none', 'A1', 'A2', 'A3', 'A4')
YEARS = (5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 100)
SETS = ('six', 'nine')
MEAS = (('share', 'bloc: households with a position above zero'), ('half', 'half: households saving at least half their old tax bill'), ('phi', 'replaced: share of the taxes\' receipts replaced'))


def load(s, a):
    zs = [np.load(f) for f in sorted(glob.glob(f'{D}/bloc_{s}_{a}_*.npz'))]
    return {k: np.concatenate([z[k].astype(float) for z in zs], axis=0 if k.startswith('dec_') else -1) for k in zs[0].files}


def q(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return [float(np.percentile(v, 10)), float(v.mean()), float(np.percentile(v, 90))] if len(v) else [None] * 3


def cell(v, d=1):
    return ' / '.join('n/a' if x is None else f'{x:.{d}f}' for x in v)


def first(x, thr=0.5):
    ok = x > thr
    f = np.where(ok.any(0), ok.argmax(0) + 1, 0)
    tail = np.flip(np.logical_and.accumulate(np.flip(ok, 0), 0), 0)
    held = ok.any(0) & np.take_along_axis(tail, np.maximum(f - 1, 0)[None], 0)[0]
    return f, held, ok.any(0) & ~held


md, rows, summ = [], [], []
n_paths = None
md += ['# 296c: the beneficiary bloc', '', f"Study run: brief 296c, commit `{M['commit']}`, seeds {M['seeds']}, {M['paths']} paths a seed (pooled). Payer households: {100 * M['payer_household_share']:.3f}% of households (lines at or above the threshold at the start, W_min {M['w_min']:.4f} million pounds an adult). Shares are percent of households; cells are P10 / mean / P90 over paths. **Limit:** the pack has one mean saving per income decile and no joint income-by-wealth table: every non-payer in a decile has the same position, and wealth and income are taken as independent, so each income decile holds the same share of payers (the base's payer share, about half of households, every line from D6 up). The brief's payer share of about 1% does not hold for this base (author chose independence, 2026-12-06). The first run (47671173519) put the payers in decile 10 and is invalid.", '', '| year | paths with all six replaced | largest gap between the phi-weighted saving and the M4a saving (pounds a household a year) |', '|---|---|---|']
for y in ('y30', 'y50', 'y100'):
    for key, r in M['runs'].items():
        c = r['check'][y]
        md.append(f"| {y} ({key}) | {c['paths_all_six_replaced']} | {'n/a' if c['max_abs_diff_gbp'] is None else format(c['max_abs_diff_gbp'], '.6f')} |")
    break
md += ['', '(All runs are in `meta.json`; the first is shown.)', '']
for s in SITS:
    md += [f'## {SITS[s]}', '']
    for a in ADVS:
        d = load(s, a)
        n_paths = d['share_six'].shape[1]
        md += [f'### scenario {a} ({n_paths} paths)', '', '| year | ' + ' | '.join(f'{m[0]} {t}' for t in SETS for m in MEAS) + ' |', '|---|' + '---|' * (len(SETS) * len(MEAS))]
        for y in YEARS:
            cs_ = []
            for t in SETS:
                for m, _ in MEAS:
                    v = 100 * d[f'{m}_{t}'][y - 1]
                    cs_.append(cell(q(v)))
                    rows.append([s, a, t, m, y, *q(v)])
            md.append(f'| {y} | ' + ' | '.join(cs_) + ' |')
        md += ['', '| set | measure | first year above 50%: P10 / mean / P90 (paths that pass) | never % | holds to year 100 % | passes and falls back % |', '|---|---|---|---|---|---|']
        for t in SETS:
            for m, lab in MEAS[:2]:
                f, held, fell = first(d[f'{m}_{t}'])
                ps = f > 0
                md.append(f'| {t} | {m} | {cell(q(f[ps]))} | {100 * (~ps).mean():.1f} | {100 * held.mean():.1f} | {100 * fell.mean():.1f} |')
                summ.append([s, a, t, m, *q(f[ps]), 100 * (~ps).mean(), 100 * held.mean(), 100 * fell.mean()])
            tt = d[f'T50_{t}']
            md.append(f"| {t} | replaced at least 50% (the replacement timeline) | {cell(q(tt[tt > 0]))} | {100 * (tt == 0).mean():.1f} | | |")
            summ.append([s, a, t, 'replaced50', *q(tt[tt > 0]), 100 * (tt == 0).mean(), None, None])
        md += ['']
    d = load(s, 'none')
    md += ['### the bloc by income decile (scenario none, mean over paths, %), and households within 0.1% of income of zero', '', '| set, year | ' + ' | '.join(f'D{i}' for i in range(1, 11)) + ' | within 0.1% of zero |', '|---|' + '---|' * 11]
    for t in SETS:
        for y in (30, 50, 100):
            md.append(f'| {t} y{y} | ' + ' | '.join(f'{100 * v:.1f}' for v in d[f'dec_{t}_y{y}'].mean(0)) + f" | {100 * d[f'near0_{t}'][y - 1].mean():.2f} |")
    md += ['']
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
with open(f'{D}/bloc_by_year.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['situation', 'scenario', 'set', 'measure', 'year', 'p10', 'mean', 'p90'])
    w.writerows(rows)
with open(f'{D}/summary.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['situation', 'scenario', 'set', 'measure', 'first_p10', 'first_mean', 'first_p90', 'never_pct', 'held_pct', 'fell_back_pct'])
    w.writerows(summ)
print('tables ok')
