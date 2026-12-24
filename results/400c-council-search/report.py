"""400c: the tables and the front plot of results/400c-council-search/report.md, from the committed cells (data/*_cells.csv). Runs no model.
Every figure is per situation and the worse situation is taken (a and b are never pooled): breach = the worst of the 14 cells; years = the mean over a situation's 7 cells of the median first year the six are all replaced, from launch;
never nine, payers and the replaced share = the 7-cell means. Fresh = the mean of the two fresh seeds. The front: rules with breach at or under 5% not dominated on (years, never nine, more payers).
Also re-runs select.py and fails unless it reproduces data/fresh_rules.csv."""
import argparse, csv, os, subprocess, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ap = argparse.ArgumentParser()
ap.add_argument('--out', default='out')
OUT = ap.parse_args().out
os.makedirs(OUT, exist_ok=True)
D = 'results/400c-council-search/data/'
KEYS = ['council', 'x', 'end', 'k_ln', 'lag', 'path', 'tau_0', 'tau_m', 'family', 'cap', 'levels', 'bands', 'ewma', 'dwell', 'step', 'dead', 'rate_control']
WORDS = ('council', 'path', 'family', 'bands', 'rate_control')
LIMIT = 5.0

before = open(D + 'fresh_rules.csv').read()
subprocess.run([sys.executable, '-I', 'results/400c-council-search/select.py'], check=True)
if open(D + 'fresh_rules.csv').read() != before:
    sys.exit('select.py does not reproduce data/fresh_rules.csv')


def norm(k, v):
    return v if k in WORDS or v == 'off' else f'{float(v):g}'


def read(name, keep=lambda row: True, into=None):
    into = {} if into is None else into
    with open(D + name, newline='') as fh:
        for row in csv.DictReader(fh):
            if keep(row):
                into.setdefault(tuple(norm(k, row[k]) for k in KEYS), {}).setdefault((row['situation'], row['scenario']), {})[row.get('seed', '0')] = row
    return into


def mean(v):
    v = list(v)
    return sum(v) / len(v)


def figures(cells):
    """One rule's figures; `cells` is {(situation, scenario): {seed: row}}."""
    col = lambda key: {c: mean(float(r[key]) for r in by.values()) for c, by in cells.items() if key in next(iter(by.values()))}
    sits = lambda v: [[x for (s, _), x in v.items() if s == sit] for sit in 'ab']
    b, out = col('breach_pct'), {}
    out['breach'] = max(b.values())
    for name, key, worse in (('years', 'six_median', max), ('from_start', 'six_from_start_median', max), ('share', 'six_share_y100_pct', min), ('run5', 'run5_pct', max), ('changes', 'changes_mean', max),
                             ('never9', 'nine_never_pct', max), ('payers', 'payers_y100_pct', min), ('payers30', 'payers_y30_pct', min)):
        v = col(key)
        if v:
            out[name] = worse(mean(s) for s in sits(v))
            out[name + '_ab'] = [mean(s) for s in sits(v)]
    return out


search = read('design_cells.csv')
read('refine_cells.csv', into=search)
FULL = {k: figures(c) for k, c in search.items() if len(c) == 14}
S = {k: figures(c) for k, c in read('fresh_cells.csv', lambda r: r['seed'] == '20261118').items()}
F = {k: figures(c) for k, c in read('fresh_cells.csv', lambda r: r['seed'] != '20261118').items()}


def front(res):
    ok = {k: v for k, v in res.items() if v['breach'] <= LIMIT and k[0] == 'on'}
    p = {k: (v['years'], v['never9'], -v['payers']) for k, v in ok.items()}
    return [k for k in sorted(ok, key=lambda k: (p[k], k)) if not any(all(a <= b for a, b in zip(q, p[k])) and q != p[k] for q in p.values())]


FS, FF = front(S), front(F)
DEFAULTS = dict(end='150000', k_ln='1', lag='1', path='fixed', tau_0='0.04', tau_m='0.9', family='logistic_ln', cap='off', levels='5', bands='10-30', ewma='1', dwell='0', step='off', dead='0', rate_control='off')
is_base = lambda k: k[1] in ('10', '20', '34', '50', '70') and all(dict(zip(KEYS, k))[n] == v for n, v in DEFAULTS.items())


def name(k):
    r = dict(zip(KEYS, k))
    end = f"{float(r['end']) / 1000:.0f}k"
    return f"x {float(r['x']):g}, end {end}, k_ln {float(r['k_ln']):.2f}, lag {r['lag']}, {r['path']}, tau_0 {float(r['tau_0']):.3f}, cap {r['cap']}, bands {r['bands']}"


ab = lambda v, f='.0f': ' / '.join(format(x, f) for x in v)
md = ['# 400c: report tables (written by report.py; do not edit)', '', f'Rules on the search seed with all 14 cells: {len(FULL)}; with breach at or under {LIMIT:g}% in every cell: {sum(v["breach"] <= LIMIT for k, v in FULL.items())};'
      f' of those with the six first replaced within 20 years: {sum(v["breach"] <= LIMIT and v["years"] <= 20 for v in FULL.values())}. Re-scored on the fresh seeds: {len(F)}.', '',
      '## The front on the fresh seeds (a / b)', '', '| rule | breach worst %, fresh (search) | years from launch, fresh (search) | years from start | never nine % | payers y100 % | payers y30 % | six still replaced y100 % | runway under 5 years % | level changes | on the search front |',
      '|---|---|---|---|---|---|---|---|---|---|---|']
for k in FF:
    f, s = F[k], S[k]
    md.append(f"| {name(k)} | {f['breach']:.1f} ({s['breach']:.1f}) | {ab(f['years_ab'], '.1f')} ({ab(s['years_ab'], '.1f')}) | {ab(f['from_start_ab'])} | {ab(f['never9_ab'], '.1f')} | {ab(f['payers_ab'])} | {ab(f['payers30_ab'])} | {ab(f['share_ab'])} | {ab(f['run5_ab'])} | {f['changes']:.0f} | {'yes' if k in FS else 'no'} |")
md += ['', f'Search-seed front: {len(FS)} rules, {len(set(FS) & set(FF))} of them also on the fresh front.', '', '## Baselines on the fresh seeds (run 8\'s other settings; a / b)', '',
       '| council | x | breach worst % | years from launch | never nine % | payers y100 % | six still replaced y100 % | runway under 5 years % |', '|---|---|---|---|---|---|---|---|']
for k in sorted((k for k in F if is_base(k)), key=lambda k: (k[0], float(k[1]))):
    f = F[k]
    md.append(f"| {'pace only' if k[0] == 'on' else 'unreactive'} | {k[1]} | {f['breach']:.1f} | {ab(f['years_ab'])} | {ab(f['never9_ab'], '.1f')} | {ab(f['payers_ab'])} | {ab(f['share_ab'])} | {ab(f['run5_ab'])} |")
md += ['', '## Within 20 years and 5%: the rules that keep the most (search seed, a / b)', '', '| rule | years | breach worst % | six still replaced y100 % | runway under 5 years % | level changes |', '|---|---|---|---|---|---|']
fast = [k for k, v in FULL.items() if v['breach'] <= LIMIT and v['years'] <= 20]
for k in sorted(fast, key=lambda k: (-FULL[k]['share'], k))[:6]:
    v = FULL[k]
    md.append(f"| {name(k)} | {ab(v['years_ab'], '.1f')} | {v['breach']:.1f} | {ab(v['share_ab'])} | {ab(v['run5_ab'])} | {v['changes']:.0f} |")
open(f'{OUT}/tables.md', 'w').write('\n'.join(md) + '\n')

fig, axes = plt.subplots(1, 3, figsize=(16, 5), constrained_layout=True)
lo, hi = min(v['payers'] for v in F.values()), max(v['payers'] for v in F.values())
for ax, res, fr, title in ((axes[0], S, FS, 'search seed'), (axes[1], F, FF, 'fresh seeds')):
    ok = [k for k, v in res.items() if v['breach'] <= LIMIT and k[0] == 'on']
    sc = ax.scatter([res[k]['years'] for k in ok], [res[k]['never9'] for k in ok], c=[res[k]['payers'] for k in ok], vmin=lo, vmax=hi, cmap='viridis', s=36, label='breach at or under 5%')
    ax.scatter([res[k]['years'] for k in fr], [res[k]['never9'] for k in fr], facecolors='none', edgecolors='black', s=130, label='front')
    for council, marker, lab in (('on', 's', 'pace only, x 10 to 70'), ('off', 'X', 'unreactive (breaches)')):
        base = sorted((k for k in res if is_base(k) and k[0] == council), key=lambda k: float(k[1]))
        ax.plot([res[k]['years'] for k in base], [res[k]['never9'] for k in base], marker=marker, linestyle='--' if council == 'on' else ':', color='tab:red' if council == 'off' else 'grey', label=lab)
    ax.set(title=title, xlabel='years until the six are first replaced (worse of a, b)', ylabel='paths never replacing the nine, %', xscale='log')
    ax.legend(fontsize=8)
fig.colorbar(sc, ax=axes[1], label='payers at year 100, % of households')
ax = axes[2]
for ok, colour, lab in ((False, 'lightgrey', 'breach over 5%'), (True, 'tab:blue', 'breach at or under 5%')):
    q = [v for v in FULL.values() if (v['breach'] <= LIMIT) == ok]
    ax.scatter([v['years'] for v in q], [v['share'] for v in q], color=colour, s=12, label=lab)
ax.axvline(20, color='black', linewidth=0.8, linestyle=':')
ax.set(title='all rules, search seed', xlabel='years until the six are first replaced', ylabel="share of the six's revenue still replaced at year 100, %", xscale='log')
ax.legend(fontsize=8)
for ax in axes:
    ax.set_xticks([10, 20, 30, 50, 100], ['10', '20', '30', '50', '100'])
    ax.minorticks_off()
fig.savefig(f'{OUT}/front.png', dpi=130)
print('\n'.join(md))
