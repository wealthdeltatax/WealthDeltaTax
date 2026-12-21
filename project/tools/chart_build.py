"""chart_build.py -- figures from a spec and a data table (463c).

    NPY_DISABLE_CPU_FEATURES=X86_V4 python3 -I project/tools/chart_build.py SPEC.json [--scenario FILE] [--out DIR] [--commit SHA] [--y-mode symlog|clip]
    python3 -I project/tools/chart_build.py --all [--scenario FILE]          every spec in project/charts/specs, both axis modes where the spec asks for them

A spec (JSON) names the source table, filters, rows of lines, bands, annotations and a caption template; the scenario (TOML) holds the cell filter, the cases
(base and sensitivity), the schedule and the export folder. The renderer reads values from the table; it computes nothing the table does not hold (a percentile
is read, not derived) except the exact schedule function (core/schedule.py `tau`, imported). Output: SVG and PDF for papers (fixed house style) and an HTML
page of the same figure (S3). The same input gives the same bytes. Grammar and style: project/charts/README.md.
"""
import argparse, csv, gzip, importlib.util, json, math, subprocess, sys, textwrap, tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPECS = ROOT / 'project' / 'charts' / 'specs'
OUTDIR = ROOT / 'results' / '463c-charts' / 'out'
PALETTE = ('#0072B2', '#D55E00', '#009E73', '#CC79A7', '#E69F00', '#56B4E9', '#444444', '#999933', '#882255')   # Okabe-Ito and a few more; each is also told apart by line style
STYLES = ('-', '--', ':', '-.')
SIZES = dict(font=9, title=10, label=9, tick=8, caption=7.5, line=1.5, width_in=6.8, row_in=2.5)
FSTAR_NOTE = 'F* jumps where r minus g is small (the 436c identity floors the divisor at 0.01); read the band, not single years.'


def _mpl():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    matplotlib.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': SIZES['font'], 'axes.titlesize': SIZES['title'] - 1, 'axes.labelsize': SIZES['label'], 'xtick.labelsize': SIZES['tick'],
        'ytick.labelsize': SIZES['tick'], 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': '#dddddd', 'grid.linewidth': 0.5, 'figure.facecolor': 'white',
        'axes.facecolor': 'white', 'svg.hashsalt': 'wdt', 'svg.fonttype': 'path', 'pdf.fonttype': 42})
    return plt


LAST = {}


class Stop(SystemExit):
    pass


def wrap(t, n=34): return '\n'.join(textwrap.wrap(t, n))
def stop(msg): raise Stop('chart_build: ' + msg)
def commit_of(arg):
    if arg: return arg
    try: return subprocess.run(['git', '-C', str(ROOT), 'rev-parse', '--short=8', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError): return 'unknown'
def num(s):
    try: return float(s)
    except (TypeError, ValueError): return math.nan
def parse_cell(cid): return dict(p.split('=', 1) for p in cid.split('|'))
def case_of(sc, cid):
    c = parse_cell(cid)
    return next((k for k in sc['cases'] if all(c.get(a) == b for a, b in k['match'].items())), None)


def read_series(path, quantities, sc):
    """{(cell_id, quantity): [(year, p10, p50, p90, n)]} for the scenario's cell (arm, x, levy) and its cases."""
    cell, out, want = sc['cell'], {}, set(quantities)
    with gzip.open(ROOT / path, 'rt', newline='') as f:
        for r in csv.DictReader(f):
            if r['quantity'] not in want: continue
            c = parse_cell(r['cell_id'])
            if c.get('arm') != cell['arm'] or c.get('x') != cell['x'] or c.get('levy') != cell['levy'] or case_of(sc, r['cell_id']) is None: continue
            out.setdefault((r['cell_id'], r['quantity']), []).append((int(r['year']), num(r['p10']), num(r['p50']), num(r['p90']), int(r['n_paths'])))
    for v in out.values(): v.sort()
    return out


def read_csv(path, keep=lambda r: True):
    with (gzip.open(ROOT / path, 'rt', newline='') if str(path).endswith('.gz') else open(ROOT / path, newline='')) as f:
        return [r for r in csv.DictReader(f) if keep(r)]


def tau_curves(sc, grid):
    spec = importlib.util.spec_from_file_location('schedule', ROOT / 'model/model_v3/core/schedule.py'); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    import numpy as np
    s = sc['schedule']; m = np.exp(np.linspace(math.log(grid['from_multiple']), math.log(grid['to_multiple']), grid['points']))
    base = dict(k=s['k_ln'], tau_0=s['tau_0'], tau_m=s['tau_m']); curves = []
    for lab, p in [('scenario schedule', base)] + [(a['label'], {**base, 'k': a.get('k_ln', base['k']), 'tau_m': a.get('tau_m', base['tau_m'])}) for a in s.get('alternatives', [])]:
        mod.rate_function(p['k'], p['tau_0'], p['tau_m'], 1.0, s['form'])           # the model's progressive check
        curves.append((lab, m, mod.tau(m, W_min=1.0, form=s['form'], **p)))          # W in multiples of W_min, so W_min = 1
    return curves


def ticks_for(top):
    t = [0, 10, 100, 1000, 10000, 100000, 1000000, 10000000]
    return [v for v in t if v <= top * 10][:max(3, sum(1 for v in t if v <= top) + 1)]


def setup_y(ax, y, mode, vals):
    """The axis choice is a spec key, not code: linear (default), symlog (marked in the label) or clip (linear, clipped at a stated value)."""
    top = max([v for v in vals if v == v] or [1.0]); note = ''
    if y.get('unbounded') and mode == 'symlog' and top > 300:
        lt = y.get('linthresh', 100); ax.set_yscale('symlog', linthresh=lt); tk = ticks_for(top); ax.set_yticks(tk); ax.set_yticklabels([f'{v:,}' for v in tk]); ax.set_ylim(0, tk[-1]); note = ', symmetric log axis'
    elif y.get('unbounded') and mode == 'clip':
        c = y['clip']; ax.set_ylim(0, c); note = f', axis clipped at {c:,}'
        if top > c: ax.annotate(f'▲ band continues to {top:,.0f}', xy=(0.99, 0.98), xycoords='axes fraction', ha='right', va='top', fontsize=SIZES['tick'], color='#555555')
    elif 'range' in y: ax.set_ylim(*y['range'])
    return note


def render(spec_path, scenario_path, out_dir, commit, mode_arg=None):
    spec = json.loads(Path(spec_path).read_text()); sc = tomllib.loads(Path(scenario_path).read_text()); plt = _mpl()
    kind = spec['source']['kind']; sits = sc['cell']['situations']; mode = mode_arg or spec.get('y_mode', 'symlog')
    ctx = dict(scenario_id=sc['id'], status=sc['source_status'], commit=commit, run_id='', src_commit='', n_paths='', cell_text='', schedule_text='', cell_x=''); ctx['cell_x'] = sc.get('cell', {}).get('x', '')
    rows = spec.get('rows') or [dict(y=spec.get('y', {}), lines=[])]
    ex = sc.get('export', {}).get('dir', ''); man = {}
    if ex and (ROOT / ex / 'manifest.json').exists(): man = json.loads((ROOT / ex / 'manifest.json').read_text())
    ctx['run_id'] = (man.get('series') or {}).get('run_id') or man.get('run_id', '')
    ctx['cell_text'] = f"arm {sc['cell']['arm']}, pace x {sc['cell']['x']}, fund return 4.74, levy {sc['cell']['levy']}" if 'cell' in sc else ''
    ncols = {'schedule': 1}.get(kind, len(sits)) if kind not in ('cells_grid', 'r1', 'windows') else None
    notes = []
    # ------------------------------------------------------------------ build the panels: a list of rows, each a list of axes drawers
    if kind == 'schedule':
        s = sc['schedule']; ctx['schedule_text'] = f"tau_0 {s['tau_0']}, ceiling {s['tau_m']}, k {s['k_ln']}, end threshold £{s['w_min_gbp']:,}"; curves = tau_curves(sc, spec['source']['grid'])
        nr, nc = 1, 1
    elif kind == 'fan':
        fan = {}
        for r in read_csv(sc['fan']['file'], lambda r: r['metric'] == spec['source']['filters']['metric']): fan.setdefault(r['situation'], []).append((int(r['year']), num(r['p10']), num(r['p50']), num(r['p90']), r))
        for v in fan.values(): v.sort(key=lambda t: t[0])
        first = fan[sorted(fan)[0]][0][4]; ctx['run_id'] = first['run'] + ' (' + first['brief'] + ')'; ctx['src_commit'] = first['commit']; sits = sorted(fan); nr, nc = 1, len(sits)
    elif kind in ('series', 'completion'):
        qs = sorted({ln['quantity'] for r in rows for ln in r['lines']})
        data = read_series(ex + '/series.csv.gz', qs, sc) if ex else {}
        missing = [q for q in qs if not any(k[1] == q for k in data)]
        if missing and kind == 'series': stop(f"the scenario cell has no series for {missing}: the export carries them only on part of the grid (block_share: arms U, C at pace 10, 30, 100); use a grid cell that has them (the scenario job does not extract the block)")
        nr, nc = len(rows), len(sits); ctx['n_paths'] = str(max((v[0][4] for v in data.values()), default=''))
    elif kind == 'cells_grid':
        cells = read_csv(ex + '/cells.csv.gz', lambda r: r['arm'] == sc['cell']['arm'] and r['death_phases'] == str(spec['source'].get('death_phases', 10)) and r['window_arm'] == '' and r['levy'] == sc['cell']['levy'])
        nr, nc = len(spec['source']['outcomes']), len(sits)
    elif kind == 'r1':
        r1 = read_csv(ex + '/r1.csv.gz', lambda r: r['arm'] == sc['cell']['arm'] and float(r['x']) == float(sc['cell']['x']) and r['filter'] == spec['source']['filter'] and r['group'] in spec['source']['groups'])
        nr, nc = len(spec['source']['stats']), len(sits)
    elif kind == 'windows':
        cells = read_csv(ex + '/cells.csv.gz', lambda r: float(r['pace_x']) == spec['source']['pace_x'] and r['fund_return'] == spec['source']['fund_return'] and (r['stage'] == 'windows' or (r['stage'] == 'ph15' and r['arm'] == 'C')))
        for r in cells: r['window_arm'] = 'no window (15 phases)' if r['stage'] == 'ph15' else r['arm'].replace('-overlay', '')
        nr, nc = 1, len(sits)
    else: stop(f'unknown source kind {kind}')
    fig, axes = plt.subplots(nr, nc, figsize=(SIZES['width_in'], 0.9 + SIZES['row_in'] * nr), squeeze=False, sharex=(kind in ('series', 'completion')))
    # ------------------------------------------------------------------ draw
    for ri in range(nr):
        for ci in range(nc):
            ax = axes[ri][ci]; vals = []
            if kind == 'schedule':
                for i, (lab, xs, ys) in enumerate(curves): ax.plot(xs, ys * spec['y']['scale'], STYLES[i % 4], color=PALETTE[i % 9], lw=SIZES['line'] if i == 0 else 1.1, label=lab)
                ax.set_xscale('log'); ax.set_xticks(spec['x']['ticks']); ax.set_xticklabels([str(t) for t in spec['x']['ticks']]); ax.set_ylim(*spec['y']['range'])
                for an in spec.get('annotations', []): ax.axhline(an['at'], color='#888888', lw=0.8, ls=(0, (1, 2))); ax.text(1, an['at'], ' ' + an['label'], va='bottom', fontsize=SIZES['tick'], color='#555555')
                ax.set_xlabel(spec['x']['label']); ax.set_ylabel(wrap(spec['y']['label'] + ' (%)'))
            elif kind == 'fan':
                ys = fan[sits[ci]]; yr = [t[0] for t in ys]; ax.fill_between(yr, [t[1] for t in ys], [t[3] for t in ys], color=PALETTE[0], alpha=0.18, lw=0, label=spec['bands']['label']); ax.plot(yr, [t[2] for t in ys], color=PALETTE[0], lw=SIZES['line'], label='median'); vals += [t[3] for t in ys]
                ax.set_title(f'situation {sits[ci]}'); ax.set_xlabel(spec['x']['label']); ax.set_xlim(0, 300); ax.set_ylabel(wrap(spec['y']['label'] + setup_y(ax, spec['y'], mode, vals) + ' (%)'))
            elif kind in ('series', 'completion'):
                row = rows[ri]; sit = sits[ci]; li = 0
                for ln in row['lines']:
                    q = ln['quantity']; col = PALETTE[ln.get('color', li) % 9]; li += 1
                    got = [(k, v) for k, v in sorted(data.items()) if k[1] == q and parse_cell(k[0])['sit'] == sit]
                    for (cid, _), pts in got:
                        case = case_of(sc, cid); base = case['style'] == 'base'
                        if not base and spec.get('cases') == 'base': continue
                        yr = [t[0] for t in pts]; is_share = q.endswith('_cum') or q == 'breach_cumulative'
                        mid = [t[2] for t in pts]; vals += mid
                        if ln.get('band') and base and not is_share: ax.fill_between(yr, [t[1] for t in pts], [t[3] for t in pts], color=col, alpha=0.18, lw=0); vals += [t[3] for t in pts]
                        ax.plot(yr, mid, '-' if base else '--', color=col, lw=SIZES['line'] if base else 1.2, label=ln['label'] + ('' if spec.get('cases') == 'base' else f", {case['label']}"))
                    if not got and kind == 'completion':
                        cr = read_csv(ex + '/cells.csv.gz', lambda r: r['arm'] == sc['cell']['arm'] and r['sit'] == sit and float(r['pace_x']) == float(sc['cell']['x']) and r['death_phases'] == '10' and r['window_arm'] == '' and r['fund_return'] == '4.74' and r['levy'] == sc['cell']['levy'])
                        pts = [(float(cr[0][f'{t}_p{p}']), p) for t in (ln['quantity'].split('_')[0],) for p in (10, 50, 90) if cr and cr[0].get(f'{t}_p{p}', '') not in ('', 'nan')]
                        if pts: ax.plot([a for a, b in pts], [b for a, b in pts], 'o', color=col, label=ln['label'] + ' (three points, not a curve)'); notes.append('Completion curves need the scenario job; the dots are P10, P50 and P90 of the completion time read from cells.csv.gz: three points, not a curve.') if kind == 'completion' else None
                ax.set_xlim(0, 300)
                if ri == nr - 1: ax.set_xlabel(spec['x']['label'])
                if ri == 0: ax.set_title(f'situation {sit}')
                if ci == 0: ax.set_ylabel(wrap(row['y']['label'] + setup_y(ax, row['y'], mode, vals) + (f" ({row['y']['unit']})" if row['y'].get('unit') else '')))
                else: setup_y(ax, row['y'], mode, vals)
                if row.get('note') == 'fstar': notes.append(FSTAR_NOTE)
            elif kind == 'cells_grid':
                oc = spec['source']['outcomes'][ri]; sit = sits[ci]; ss = [r for r in cells if r['sit'] == sit and r.get(oc['column'], '') != '']
                for k, ret in enumerate(sorted({r['fund_return'] for r in ss}, key=float)):
                    pts = [(float(r['pace_x']), float(r[oc['column']])) for r in ss if r['fund_return'] == ret]
                    ax.plot([p[0] for p in pts], [p[1] for p in pts], 'o', color=PALETTE[k % 9], ms=3.5, alpha=0.75, label=f'fund return {ret}%')
                ax.set_xscale('log'); ax.set_xticks([5, 10, 20, 50, 100]); ax.set_xticklabels(['5', '10', '20', '50', '100'])
                if ri == 0: ax.set_title(f'situation {sit}')
                if ri == nr - 1: ax.set_xlabel('Pace x, % of the nine retired a year')
                if ci == 0: ax.set_ylabel(wrap(oc['label'] + ' (% of paths)'))
                ax.set_ylim(-2, 102)
            elif kind == 'r1':
                st = spec['source']['stats'][ri]; sit = sits[ci]; gs = spec['source']['groups']
                for si, seed in enumerate(sorted({r['seed'] for r in r1 if r['sit'] == sit})):
                    for gi, g in enumerate(gs):
                        r = next((r for r in r1 if r['sit'] == sit and r['seed'] == seed and r['group'] == g and r['stat'] == st['stat']), None)
                        if not r: continue
                        x = gi + (si - 1) * 0.18; lo, mid, hi = num(r['p10']), num(r['p50']), num(r['p90'])
                        ax.plot([x, x], [lo, hi], '-', color=PALETTE[si % 9], lw=1.4); ax.plot([x], [mid], 'o', color=PALETTE[si % 9], ms=3.5, label=f'seed {seed}' if gi == 0 else None)
                ax.set_xticks(range(len(gs))); ax.set_xticklabels(gs, fontsize=SIZES['tick'] - 0.5)
                if ri == 0: ax.set_title(f'situation {sit}')
                if ci == 0: ax.set_ylabel(wrap(st['label']))
                if ri == nr - 1: ax.set_xlabel(spec['x']['label'])
            elif kind == 'windows':
                sit = sits[ci]; ss = [r for r in cells if r['sit'] == sit]; arms = sorted({r['window_arm'] for r in ss}); oc = spec['source']['outcome']
                for ai, a in enumerate(arms):
                    v = [float(r[oc]) for r in ss if r['window_arm'] == a]; ax.plot([ai] * len(v), v, 'o', color=PALETTE[0], ms=3.5, alpha=0.8)
                ax.set_xticks(range(len(arms))); ax.set_xticklabels(arms, rotation=60, ha='right', fontsize=SIZES['tick'] - 1); ax.set_title(f'situation {sit}'); ax.set_ylabel(spec['y']['label'])
            if ci == nc - 1 or kind in ('cells_grid', 'r1'):
                h, l = ax.get_legend_handles_labels()
                if h and ri == 0: ax.legend(h, l, frameon=False, fontsize=SIZES['tick'] - 0.5, loc='upper left' if mode == 'clip' else 'best')
    fig.suptitle(spec['title'], x=0.01, ha='left', fontsize=SIZES['title'], fontweight='bold')
    cap = spec['caption'].format(**ctx) + (' ' + ' '.join(dict.fromkeys(notes)) if notes else '') + (f" Axis: {mode}." if spec.get('y_modes') else '') + f' Commit {commit}.'
    nl = len(textwrap.wrap(cap, 105)); fig.text(0.01, 0.01, '\n'.join(textwrap.wrap(cap, 105)), ha='left', va='bottom', fontsize=SIZES['caption'], color='#444444')
    fig.tight_layout(rect=(0, 0.045 + 0.028 * nl, 1, 0.95)); out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    meta = {'svg': {'Date': None}, 'pdf': {'CreationDate': None, 'ModDate': None, 'Producer': 'matplotlib', 'Creator': 'chart_build'}}
    plotted = []
    for pi, ax in enumerate(fig.axes):
        for li, ln in enumerate(ax.lines):
            lab = ln.get_label(); gid = f'p{pi}l{li}'; ln.set_gid(gid)
            plotted.append(dict(panel=pi, gid=gid, label='' if lab.startswith('_') else lab, x=[float(v) for v in ln.get_xdata()], y=[float(v) for v in ln.get_ydata()]))
    stem = spec['id'] + ('-clip' if mode == 'clip' else '')
    for e in ('svg', 'pdf'): fig.savefig(out / f'{stem}.{e}', metadata=meta[e])
    plt.close(fig); LAST['plotted'] = plotted; LAST['caption'] = cap; LAST['title'] = spec['title']; return [out / f'{stem}.{e}' for e in ('svg', 'pdf')]


def write_html(out, stem, title, modes):
    """One standalone page per spec: the figure's own SVG inline (a tab per axis mode), a checkbox per drawn series, and the plotted numbers in a table. No network, no library."""
    import html as H, re
    tabs, body = [], []
    for i, (mode, svg, plotted, cap) in enumerate(modes):
        svg = re.sub(r'<\?xml.*?\?>|<!DOCTYPE.*?>', '', svg, flags=re.S)
        labs = sorted({(p['label']) for p in plotted if p['label']}); tg = {l: [p['gid'] for p in plotted if p['label'] == l] for l in labs}
        ctl = ''.join(f'<label><input type=checkbox checked data-gids="{" ".join(g)}" data-m="{i}"> {H.escape(l)}</label> ' for l, g in tg.items())
        rows = ''.join(f'<tr><td>{p["panel"]}</td><td>{H.escape(p["label"])}</td><td>{x:g}</td><td>{y:g}</td></tr>' for p in plotted if p['label'] for x, y in zip(p['x'], p['y']))
        tabs.append(f'<button data-t="{i}" aria-pressed="{str(i == 0).lower()}">{mode or "default"}</button>')
        body.append(f'<section data-s="{i}" {"" if i == 0 else "hidden"}><div class=ctl>{ctl}</div><div class=fig>{svg}</div><p class=cap>{H.escape(cap)}</p><details><summary>The plotted numbers</summary><table><tr><th>panel</th><th>series</th><th>x</th><th>y</th></tr>{rows}</table></details></section>')
    js = "document.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{document.querySelectorAll('[data-s]').forEach(s=>s.hidden=s.dataset.s!==b.dataset.t);document.querySelectorAll('[data-t]').forEach(x=>x.setAttribute('aria-pressed',x===b))});document.querySelectorAll('input[data-gids]').forEach(c=>c.onchange=()=>{const sec=document.querySelector('[data-s=\"'+c.dataset.m+'\"]');c.dataset.gids.split(' ').forEach(g=>{const e=sec.querySelector('[id=\"'+g+'\"]');if(e)e.style.display=c.checked?'':'none'})})"
    page = f'<!doctype html><meta charset=utf-8><title>{H.escape(title)}</title><style>body{{font:14px sans-serif;margin:12px;color:#111;background:#fff}}.fig svg{{max-width:100%;height:auto}}.cap{{color:#444;font-size:12px}}button{{margin-right:6px}}button[aria-pressed=true]{{font-weight:bold}}table{{border-collapse:collapse;font-size:12px}}td,th{{border:1px solid #ccc;padding:2px 6px}}.ctl label{{margin-right:10px}}details{{max-height:260px;overflow:auto}}</style><h3>{H.escape(title)}</h3><div>{"".join(tabs) if len(modes) > 1 else ""}</div>{"".join(body)}<script>{js}</script>'
    Path(out, f'{stem}.html').write_text(page, encoding='utf-8')


def render_all(spec_path, scenario, out, commit, y_mode=''):
    spec = json.loads(Path(spec_path).read_text()); modes = [y_mode] if y_mode else (spec.get('y_modes') or [None]); outs, pages = [], []
    for m in modes:
        outs += render(spec_path, scenario, out, commit, m); svg = outs[-2].read_text(encoding='utf-8'); pages.append((m, svg, LAST['plotted'], LAST['caption']))
    write_html(out, spec['id'], LAST['title'], pages); return outs + [Path(out) / (spec['id'] + '.html')]


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('spec', nargs='?'); ap.add_argument('--all', action='store_true'); ap.add_argument('--scenario', default=str(ROOT / 'project/charts/scenarios/default.toml'))
    ap.add_argument('--out', default=str(OUTDIR)); ap.add_argument('--commit', default=''); ap.add_argument('--y-mode', default='')
    a = ap.parse_args(); c = commit_of(a.commit)
    specs = sorted(SPECS.glob('*.json')) if a.all else [Path(a.spec)]
    done = []
    for s in specs:
        done.append(json.loads(s.read_text())['id'])
        for p in render_all(s, a.scenario, a.out, c, a.y_mode): print(p)
    if a.all:
        import html as H
        outp = Path(a.out); titles = {i: json.loads((SPECS / f'{i}.json').read_text())['title'] for i in done}
        page = ('<!doctype html><meta charset=utf-8><title>Charts</title><style>body{font:14px sans-serif;margin:8px}nav button{margin:2px}nav button[aria-pressed=true]{font-weight:bold}iframe{width:100%;height:88vh;border:1px solid #ccc}</style>'
                '<nav>' + ''.join(f'<button data-f="{i}">{H.escape(t)}</button>' for i, t in titles.items()) + '</nav><iframe id=f title=chart></iframe>'
                f'<script>const o="{outp.name}/";const f=document.getElementById("f");document.querySelectorAll("[data-f]").forEach(b=>b.onclick=()=>{{f.src=o+b.dataset.f+".html";document.querySelectorAll("[data-f]").forEach(x=>x.setAttribute("aria-pressed",x===b))}});document.querySelector("[data-f]").click()</script>')
        (outp.parent / 'charts.html').write_text(page, encoding='utf-8'); print(outp.parent / 'charts.html')
