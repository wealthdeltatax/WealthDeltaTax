"""464c S2: the 3D explorer page, built from the 442c export (typed axes in manifest.json, cells.csv.gz).

    python3 -I results/464c-3d-explorer/explorer.py [--export DIR ...] [--out results/464c-3d-explorer/explorer.html]

One self-contained page (vanilla JS and SVG, no library, no network, light and dark by the page's own tokens). The lever and outcome lists come from the
manifest and the table's columns, so run 12's export loads with no code change. A point is a computed cell, its value on an outcome the mean of its seeds
(each seed is kept for the readout and the table). Nothing is estimated between cells and no surface is drawn. An arm is drawn only when every lever is a
column of the cells table and each cell-seed has its own key; the other arms are listed on the page with the reason (design.md, finding 1; guru ruling Q3).
The same input gives the same bytes.
"""
import argparse, csv, gzip, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LEVER_COLS = ('sit', 'pace_x', 'fund_return', 'levy', 'death_phases')       # the typed levers every drawn arm must carry as columns
WINDOWS = 'windows'


def lever_defs(manifest):
    """Levers are the manifest's ordered and category axes, minus the ones that name the arm itself (stage, arm, seed id)."""
    return [{'name': a['name'], 'label': a['label'], 'unit': a['unit'], 'kind': a['kind']} for a in manifest['axes'] if a['kind'] in ('ordered', 'category') and a['name'] not in ('stage', 'arm')]


def num(s):
    try: v = float(s)
    except ValueError: return None
    return v if v == v and abs(v) != float('inf') else None      # nan and inf are not numbers of the table


def build_data(export):
    export = Path(export)
    manifest = json.loads((export / 'manifest.json').read_text())
    with gzip.open(export / 'cells.csv.gz', 'rt', newline='') as fh: rows = list(csv.DictReader(fh))
    merge = manifest.get('merge_arms')
    if merge:                                                                   # 525c: the arms are one view, told apart by a lever (both assessment rules on one plot)
        manifest = dict(manifest, axes=manifest['axes'] + [{'name': merge['lever'], 'label': merge['label'], 'unit': '', 'kind': 'category'}], columns=manifest['columns'] + [merge['lever']])
        context = '; '.join(merge['values'][k] for k in sorted(merge['values']))
        rows = [dict(r, **{merge['lever']: merge['values'][r['arm']], 'arm': merge['name'], 'context': context}) for r in rows]
    levers = lever_defs(manifest); lnames = [l['name'] for l in levers]
    kinds = {l['name']: l['kind'] for l in levers}
    # group the rows by arm (the windows arms form one arm whose window_arm is a category lever) and by cell key
    arms = {}
    for r in rows: arms.setdefault(WINDOWS if r['window_arm'] else r['arm'], []).append(r)
    def key(r): return tuple(r[n] for n in lnames)
    drawn, not_drawn = {}, []
    for a, rs in sorted(arms.items()):
        by = {}
        for r in rs: by.setdefault(key(r), []).append(r)
        miss = [c for c in LEVER_COLS if any(r[c] == '' for r in rs)]
        rep = sum(1 for v in by.values() if len({r['seed'] for r in v}) != len(v))
        if miss: not_drawn.append({'arm': a, 'rows': len(rs), 'reason': 'lever column empty: ' + ', '.join(miss)})
        elif rep: not_drawn.append({'arm': a, 'rows': len(rs), 'reason': f'{rep} cells repeat one key (a lever is not a column of the cells table; run 12 adds it, 461c R12a)'})
        else: drawn[a] = by
    skip = set(lnames) | {'stage', 'arm', 'seed', 'context', 'paths', 'horizon', 'window_arm'}
    arm_cols = {a: [c for c in manifest['columns'] if c not in skip and all(num(r[c]) is not None for v in by.values() for r in v)] for a, by in drawn.items()}
    out_cols = [c for c in manifest['columns'] if any(c in cs for cs in arm_cols.values())]        # an arm offers only the columns it has for every cell
    head = set(manifest['outcome_columns']) | set(manifest.get('flags', {}))
    outcomes = [{'name': c, 'label': c.replace('_', ' '), 'unit': '%' if c.endswith('_pct') or '_pct_' in c else '', 'headline': c in head} for c in out_cols]
    outcomes.sort(key=lambda o: (not o['headline'], o['name']))
    meta = manifest.get('outcomes', {}) if merge else {}
    for o in outcomes:
        m = meta.get(o['name'])
        if m:
            o.update(label=m['label'] + (' [lower is better]' if o['name'].startswith('tier') else ''), unit=m['unit'])
    if merge and any(r[c] != '' and float(r[c]) >= 9999 for r in rows for c in ('six_p50', 'nine_p50') if c in r):
        raise SystemExit('a median year is 9999 (never): it must not be drawn as a year')
    cells = []
    for a, by in drawn.items():
        for k, v in sorted(by.items()):
            v.sort(key=lambda r: r['seed']); lv = {n: (num(x) if kinds[n] == 'ordered' else x) for n, x in zip(lnames, k)}
            lv = {n: x for n, x in lv.items() if not (a != WINDOWS and n == 'window_arm')}
            cid = a + '|' + '|'.join(f'{n}={x:g}' if isinstance(x, float) else f'{n}={x}' for n, x in lv.items())
            cells.append({'id': cid, 'arm': a, 'lv': lv, 'seeds': [r['seed'] for r in v], 'o': {c: [float(r[c]) for r in v] for c in arm_cols[a]}})
    ctx = {}
    for r in rows: ctx.setdefault(WINDOWS if r['window_arm'] else r['arm'], r['context'])
    arm_list = [{'name': a, 'label': ('arm ' + a if a != WINDOWS else 'windows arm') + ': ' + ctx[a], 'note': ''} for a in sorted(drawn, key=lambda a: (a == WINDOWS, a))]
    if merge:
        arm_list = [{'name': a, 'label': 'area, end-point and peak rules, and the control', 'note': ''} for a in sorted(drawn)]
    extra = {'note': 'The area, end-point and peak rules are shown beside the control. ' + manifest['arms_note'],
             'opening': {'axes': {'x': 'fund_return', 'y': 'sit', 'z': 'breach_any_year_pct', 'c': merge['lever']}, 'filters': {'variant': 'central', 'policy': 'fast-T2-band40-80'}}} if merge else {}
    return {**extra, 'brief': manifest['brief'], 'levers': levers, 'outcomes': outcomes, 'arms': arm_list, 'cells': cells, 'notDrawn': not_drawn}


PAGE = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The 3D explorer: the extent of the WDT</title><style>
:root{--bg:#fff;--fg:#1b1f23;--mut:#59636e;--grid:#d0d7de;--line:#8c959f;--c0:#d6e6f4;--c4:#08306b;--k0:#0072B2;--k1:#D55E00;--k2:#009E73;--k3:#CC79A7;--k4:#E69F00;--k5:#56B4E9;--k6:#F0E442;--k7:#000;--hi:#fff3b0}
@media (prefers-color-scheme:dark){:root{--bg:#0d1117;--fg:#e6edf3;--mut:#9da7b3;--grid:#30363d;--line:#6e7681;--c0:#16314d;--c4:#d6ecff;--k0:#56B4E9;--k1:#E69F00;--k2:#44c9a0;--k3:#e59ac3;--k4:#f0c050;--k5:#8fd0f5;--k6:#F0E442;--k7:#fff;--hi:#4a4000}}
body{background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,sans-serif;margin:0 auto;max-width:1040px;padding:16px}
h1{font-size:1.3rem;margin:0 0 6px}h2{font-size:1rem;margin:16px 0 4px}p,li{max-width:75ch}.mut{color:var(--mut)}
.ctl{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin:8px 0}.ctl label{font-size:13px;display:flex;gap:4px;align-items:center;min-width:0;max-width:100%}.ctl select{min-width:0;max-width:100%;text-overflow:ellipsis}
select,button{font:inherit;font-size:13px;color:var(--fg);background:var(--bg);border:1px solid var(--line);border-radius:4px;padding:2px 4px;max-width:100%}button{cursor:pointer;padding:3px 8px}
.row{display:flex;flex-wrap:wrap;gap:12px}.row>div{flex:1 1 380px;min-width:0}svg{width:100%;height:auto;display:block;touch-action:none}svg:focus{outline:2px solid var(--k0);outline-offset:2px}
.g{stroke:var(--grid);stroke-width:1;fill:none}.ax{stroke:var(--line);stroke-width:1.4}.k{fill:var(--mut);font-size:9.5px}.l{fill:var(--fg);font-size:10.5px}.f{stroke:var(--grid);stroke-width:.7;stroke-dasharray:2 2}
.p{stroke:var(--bg);stroke-width:.8;cursor:pointer}.p.pick{stroke:var(--fg);stroke-width:2}
#legend{font-size:13px;color:var(--mut)}#legend i{display:inline-block;width:11px;height:11px;margin:0 4px 0 10px;vertical-align:-1px;border:1px solid var(--line)}#legend i.ramp{width:60px;background:linear-gradient(90deg,var(--c0),var(--c4));margin:0 4px}
table{border-collapse:collapse;font-size:12px;width:100%}th,td{border:1px solid var(--grid);padding:2px 5px;text-align:left}tr.pick{background:var(--hi)}.tw{overflow-x:auto;max-height:300px}
</style></head><body>
<h1>The 3D explorer: the extent of the WDT</h1>
<p class="mut">Provisional data. Every point is a computed cell; nothing is estimated between cells and no surface is drawn. Any three levers or outcomes go on x, y and z, and a fourth in colour; swap them with the buttons or the keys below. No outcome or level is marked as the one that counts: each study opens on a starting view, and every axis, filter and scale is yours to change.</p>
<div class="ctl" id="studyctl"><label>study <select id="study"></select></label></div>
<p id="note"></p>
<div class="ctl"><label>arm <select id="arm"></select></label> <span id="arminfo" class="mut"></span></div>
<div class="ctl" id="axes"></div>
<div class="ctl"><b>Swap</b> <button id="sw-xy">x with y</button><button id="sw-xz">x with z</button><button id="sw-yz">y with z</button><button id="reset">reset view</button></div>
<div class="ctl" id="filters"></div>
<h2 id="title"></h2>
<div id="legend"></div>
<div class="row"><div><svg id="s3" viewBox="0 0 460 350" tabindex="0" role="img"></svg>
<p class="mut">Keys on the 3D view: arrows rotate, Home resets, 1 swaps x and y, 2 swaps x and z, 3 swaps y and z. Drag to rotate.</p></div>
<div><div class="ctl" id="slicectl"></div><svg id="s2" viewBox="0 0 460 350" role="img"></svg><p class="mut" id="s2note"></p></div></div>
<p id="readout" aria-live="polite" class="mut">Click a point or a table row for its cell.</p>
<h2>The selected cells <span id="count" class="mut"></span></h2>
<div class="tw"><table id="tbl"></table></div>
<h2>Not drawn</h2><p class="mut">An arm is drawn only when every lever is a column of the cells table and each cell-seed has its own key.</p><ul id="notdrawn"></ul>
<script id="data" type="application/json">%DATA%</script>
<script>%CORE%
%PAGE%</script></body></html>'''


def render(exports):
    exports = [exports] if isinstance(exports, (str, Path)) else list(exports)
    d = {'studies': [dict(build_data(e), label=json.loads((Path(e) / 'manifest.json').read_text()).get('label', Path(e).parent.name)) for e in exports]}
    core = (HERE / 'explorer_core.js').read_text().replace("if (typeof module !== 'undefined')", "if (false)")
    return (PAGE.replace('%DATA%', json.dumps(d, sort_keys=True, separators=(',', ':'), allow_nan=False).replace('</', '<\\/'))
            .replace('%CORE%', core).replace('%PAGE%', (HERE / 'explorer_page.js').read_text()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--export', action='append', help='repeatable; the first opens. Default: 442c and 560c')
    ap.add_argument('--out', default=str(HERE / 'explorer.html'))
    a = ap.parse_args()
    exports = [Path(e) for e in a.export or (ROOT / 'results' / '442c-run11' / 'export', ROOT / 'results' / '508c-new-design' / 'export')]
    Path(a.out).write_text(render(exports))
    for e in exports:
        d = build_data(e)
        print(f'{len(d["cells"])} cells, {len(d["levers"])} levers, {len(d["outcomes"])} outcome columns, arms drawn: {[x["name"] for x in d["arms"]]}, not drawn: {[x["arm"] for x in d["notDrawn"]]} -> {a.out}')


if __name__ == '__main__':
    main()
