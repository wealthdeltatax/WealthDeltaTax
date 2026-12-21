"""chart_build.py -- one figure from one spec (463c S1 prototype).

    python3 -I project/tools/chart_build.py SPEC.json [--scenario results/charts/scenarios/default.toml] [--out results/charts/out] [--commit SHA]

The spec (JSON) names the source table, filters, axes, bands, annotations and a caption template; the scenario (TOML) holds
the schedule, the cell filter and the export path. The renderer reads values from the table and computes nothing the table does
not hold (a percentile is read, not derived) except the exact schedule function (core/schedule.py `tau`, imported). Output: SVG
and PDF, same bytes for the same input. The interactive HTML is stage S3.
"""
import argparse, csv, gzip, json, math, subprocess, sys, tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# house style (S1 proposal): light only; Okabe-Ito colours, each also told apart by line style so greyscale keeps the order
PALETTE = ('#0072B2', '#D55E00', '#009E73', '#444444')
STYLES = ('-', '--', ':', '-.')
SIZES = dict(font=9, title=10, label=9, tick=8, caption=7.5, line=1.5, width_in=6.8)


def _mpl():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    matplotlib.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': SIZES['font'], 'axes.titlesize': SIZES['title'], 'axes.labelsize': SIZES['label'],
        'xtick.labelsize': SIZES['tick'], 'ytick.labelsize': SIZES['tick'], 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': '#dddddd',
        'grid.linewidth': 0.5, 'figure.facecolor': 'white', 'axes.facecolor': 'white', 'svg.hashsalt': 'wdt', 'svg.fonttype': 'path', 'pdf.fonttype': 42})
    return plt


def commit_of(arg):
    if arg: return arg
    try: return subprocess.run(['git', '-C', str(ROOT), 'rev-parse', '--short=8', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError): return 'unknown'


def num(s):
    try: return float(s)
    except (TypeError, ValueError): return math.nan


def parse_cell(cid): return dict(p.split('=', 1) for p in cid.split('|'))


def read_series(path, want):
    """Rows of series.csv.gz whose cell matches `want` (key -> list of allowed strings) and whose quantity is listed. Returns {(cell_id, quantity): [(year, p10, p50, p90, n)]}."""
    out, quantities = {}, set(want['quantities'])
    with gzip.open(ROOT / path, 'rt', newline='') as f:
        for r in csv.DictReader(f):
            if r['quantity'] not in quantities: continue
            c = parse_cell(r['cell_id'])
            if any(c.get(k) not in v for k, v in want['cell'].items()): continue
            if not any(all(c.get(k) == v for k, v in case['match'].items()) for case in want['cases']): continue
            out.setdefault((r['cell_id'], r['quantity']), []).append((int(r['year']), num(r['p10']), num(r['p50']), num(r['p90']), int(r['n_paths'])))
    for v in out.values(): v.sort()
    return out


def read_fan(path, metric):
    out = {}
    with open(ROOT / path, newline='') as f:
        for r in csv.DictReader(f):
            if r['metric'] == metric: out.setdefault(r['situation'], []).append((int(r['year']), num(r['p10']), num(r['p50']), num(r['p90']), r))
    for v in out.values(): v.sort(key=lambda t: t[0])
    return out


def schedule_curves(sc, grid):
    sys.path.insert(0, str(ROOT / 'model' / 'model_v3'))
    import importlib.util
    spec = importlib.util.spec_from_file_location('schedule', ROOT / 'model/model_v3/core/schedule.py')
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    import numpy as np
    m = np.exp(np.linspace(math.log(grid['from_multiple']), math.log(grid['to_multiple']), grid['points']))
    base = dict(k=sc['k_ln'], tau_0=sc['tau_0'], tau_m=sc['tau_m'])
    curves = [('scenario schedule', m, mod.tau(m, W_min=1.0, form=sc['form'], **base) )]   # W in multiples of W_min, so W_min = 1: the function reads the multiple
    for a in sc.get('alternatives', []):
        p = dict(base); p.update({'k': a.get('k_ln', base['k']), 'tau_m': a.get('tau_m', base['tau_m'])})
        mod.rate_function(p['k'], p['tau_0'], p['tau_m'], 1.0, sc['form'])            # the progressive check of the model
        curves.append((a['label'], m, mod.tau(m, W_min=1.0, form=sc['form'], **p)))
    return curves


def render(spec_path, scenario_path, out_dir, commit):
    spec = json.loads(Path(spec_path).read_text()); sc = tomllib.loads(Path(scenario_path).read_text())
    plt = _mpl(); src = spec['source']; ctx = dict(scenario_id=sc['id'], status=sc['source_status'], commit=commit, run_id='', src_commit='', n_paths='', cell_text='', schedule_text='')
    kind = src['kind']
    if kind == 'schedule':
        s = sc['schedule']; ctx['schedule_text'] = f"tau_0 {s['tau_0']}, ceiling {s['tau_m']}, k {s['k_ln']}, end threshold £{s['w_min_gbp']:,}"
        panels = [(None, schedule_curves(s, src['grid']))]
    elif kind == 'fan':
        fan = read_fan(sc['fan']['file'], src['filters']['metric']); panels = []
        for sit in sorted(fan): panels.append((sit, fan[sit]))
        row = fan[sorted(fan)[0]][0][4]; ctx['run_id'] = row['run'] + ' (' + row['brief'] + ')'; ctx['src_commit'] = row['commit']
    elif kind == 'series':
        c = sc['cell']; man = json.loads((ROOT / sc['export']['dir'] / 'manifest.json').read_text())['series']
        want = dict(quantities=src['quantities'], cell=dict(arm=[c['arm']], x=[c['x']], levy=[c['levy']]), cases=sc['cases'])
        data = read_series(sc['export']['dir'] + '/series.csv.gz', want)
        if not data: sys.exit(f'no cell of the export matches the scenario cell {c} (the grid has pace x 5 10 15 20 25 30 40 50 70 100)')
        ctx['run_id'] = man['run_id']; ctx['cell_text'] = f"arm {c['arm']}, pace x {c['x']}, fund return 4.74, levy {c['levy']}"
        ctx['n_paths'] = str(sorted({v[0][4] for v in data.values()})[-1]); panels = []
        for sit in c['situations']:
            panels.append((sit, {k: v for k, v in data.items() if parse_cell(k[0])['sit'] == sit}))
    else: sys.exit(f'unknown source kind {kind}')
    n = len(panels); fig, axes = plt.subplots(1, n, figsize=(SIZES['width_in'], 3.3), sharey=True, squeeze=False); axes = axes[0]
    for ax, (name, body) in zip(axes, panels):
        if kind == 'schedule':
            for i, (lab, xs, ys) in enumerate(body): ax.plot(xs, ys * spec['y'].get('scale', 1), STYLES[i % 4], color=PALETTE[i % 4], lw=SIZES['line'] if i == 0 else 1.1, label=lab)
        elif kind == 'fan':
            ys = body; yr = [t[0] for t in ys]; b = spec['bands']
            ax.fill_between(yr, [t[1] for t in ys], [t[3] for t in ys], color=PALETTE[0], alpha=0.18, lw=0, label=b['label']); ax.plot(yr, [t[2] for t in ys], color=PALETTE[0], lw=SIZES['line'], label='median'); ax.set_title(f'situation {name}')
        else:
            i = 0
            for q in src['quantities']:
                for (cid, qq), rows in sorted(body.items()):
                    if qq != q: continue
                    nph = parse_cell(cid)['nph']; case = next(k for k in sc['cases'] if all(parse_cell(cid).get(a) == b for a, b in k['match'].items())); lab = f"{'F' if q == 'fund' else 'F*'}, {case['label']}"
                    yr = [t[0] for t in rows]; col = PALETTE[0] if q == 'fund' else PALETTE[1]; st = '-' if case['style'] == 'base' else '--'
                    if q in spec['bands'].get('for', []) and case['style'] == 'base': ax.fill_between(yr, [t[1] for t in rows], [t[3] for t in rows], color=col, alpha=0.18, lw=0, label=spec['bands']['label'])
                    ax.plot(yr, [t[2] for t in rows], st, color=col, lw=SIZES['line'], label=lab)
            ax.set_title(f'situation {name}')
        ax.set_xlabel(spec['x']['label'])
        if spec['x'].get('scale') == 'log': ax.set_xscale('log'); ax.set_xticks(spec['x']['ticks']); ax.set_xticklabels([str(t) for t in spec['x']['ticks']])
        if 'range' in spec['x']: ax.set_xlim(*spec['x']['range'])
        if spec['y'].get('scale') == 'symlog': ax.set_yscale('symlog', linthresh=spec['y']['linthresh']); ax.set_yticks(spec['y']['ticks']); ax.set_yticklabels([f'{t:,}' for t in spec['y']['ticks']]); ax.set_ylim(0, spec['y']['ticks'][-1])
        if 'range' in spec['y']: ax.set_ylim(*spec['y']['range'])
        for an in spec.get('annotations', []):
            if an['kind'] == 'hline': ax.axhline(an['at'], color='#888888', lw=0.8, ls=(0, (1, 2))); ax.text(ax.get_xlim()[0], an['at'], ' ' + an['label'], va='bottom', fontsize=SIZES['tick'], color='#555555')
    axes[0].set_ylabel(spec['y']['label'] + (f" ({spec['y']['unit']})" if spec['y'].get('unit') else ''))
    h, l = axes[-1].get_legend_handles_labels(); axes[-1].legend(h, l, frameon=False, fontsize=SIZES['tick'], loc='best')
    fig.suptitle(spec['title'], x=0.01, ha='left', fontsize=SIZES['title'], fontweight='bold')
    cap = spec['caption'].format(**ctx) + f" Commit {commit}."
    import textwrap
    fig.text(0.01, 0.01, '\n'.join(textwrap.wrap(cap, 105)), ha='left', va='bottom', fontsize=SIZES['caption'], color='#444444')
    fig.tight_layout(rect=(0, 0.13, 1, 0.94)); out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    meta = {'svg': {'Date': None}, 'pdf': {'CreationDate': None, 'ModDate': None, 'Producer': 'matplotlib', 'Creator': 'chart_build'}}
    for ext in ('svg', 'pdf'): fig.savefig(out / f"{spec['id']}.{ext}", metadata=meta[ext])
    plt.close(fig); return [out / f"{spec['id']}.{e}" for e in ('svg', 'pdf')]


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('spec'); ap.add_argument('--scenario', default=str(ROOT / 'results/charts/scenarios/default.toml'))
    ap.add_argument('--out', default=str(ROOT / 'results/charts/out')); ap.add_argument('--commit', default='')
    a = ap.parse_args()
    for p in render(a.spec, a.scenario, a.out, commit_of(a.commit)): print(p)
