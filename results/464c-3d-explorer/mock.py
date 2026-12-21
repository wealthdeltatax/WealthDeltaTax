"""464c S1: the static mock of the 3D explorer, on run 11's cell table (results/442c-run11/export/cells.csv.gz).

    NPY_DISABLE_CPU_FEATURES=X86_V4 python3 -I results/464c-3d-explorer/mock.py [--out results/464c-3d-explorer/mock.html]

Writes one self-contained page (no library, no network; light and dark by the page's own tokens). It shows three candidate axis sets, each as a fixed-angle
3D projection beside a flat 2D slice of the same cells, and the table of the cells drawn. Nothing is estimated: a point is a computed cell, its value is the
mean of its seeds' stored percentages (each seed ran the same number of paths, so the mean is the pooled share); the table gives each seed. No tier or
level is chosen by the mock as better: the outcome shown on an axis is named in the panel title, and the page says which three sets it draws and why.
The same input gives the same bytes. Only arm C (the reference context: proactive council lag 1, tranche levy N1, lien default) is drawn, because it is the
one arm whose lever columns are all in the table (see design.md, finding 1).
"""
import argparse, csv, gzip, html, math, statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CELLS = ROOT / 'results' / '442c-run11' / 'export' / 'cells.csv.gz'
SEEDS = ('20261118', '20261125', '20261201')
AZ, EL = math.radians(-55), math.radians(27)


def load():
    """Arm C cells with ten and fifteen death phases: {(sit, x, R, nph): {column: [value per seed]}}."""
    out = {}
    cols = ('breach_any_year_pct', 'breach_by_year_100_pct', 'never_six_pct', 'never_nine_pct', 'fund_pct_gdp_p50_y100', 'fund_pct_gdp_p50_y300')
    with gzip.open(CELLS, 'rt', newline='') as fh:
        for r in csv.DictReader(fh):
            if r['arm'] != 'C' or r['window_arm']: continue
            k = (r['sit'], float(r['pace_x']), float(r['fund_return']), int(r['death_phases']))
            d = out.setdefault(k, {c: {} for c in cols})
            for c in cols: d[c][r['seed']] = float(r[c])
    cells = {}
    for k, d in out.items():
        assert all(set(v) == set(SEEDS) for v in d.values()), k
        cells[k] = {c: [d[c][s] for s in SEEDS] for c in d}
    return cells


def mean(v): return sum(v) / len(v)


def project(u, v, w):
    """Orthographic projection of a point of the unit cube, centred: x right, y up."""
    u, v, w = u - .5, v - .5, w - .5
    x = u * math.cos(AZ) - v * math.sin(AZ)
    d = u * math.sin(AZ) + v * math.cos(AZ)
    y = w * math.cos(EL) + d * math.sin(EL)
    return x, y


class Axis:
    def __init__(self, label, lo, hi, ticks, scale='lin', fmt='{:g}'):
        self.label, self.lo, self.hi, self.ticks, self.scale, self.fmt = label, lo, hi, ticks, scale, fmt

    def t(self, x):
        f = (lambda a: math.log10(a)) if self.scale == 'log' else (lambda a: a)
        return (f(x) - f(self.lo)) / (f(self.hi) - f(self.lo))


def svg3d(cells, ax, ay, az, get, colour, W=460, H=350):
    """One 3D panel: the cube's back edges, three axes with ticks, then the points in back-to-front order."""
    cx, cy, s = W / 2 - 14, H / 2 + 8, 178
    P = lambda u, v, w: (lambda p: (cx + p[0] * s, cy - p[1] * s))(project(u, v, w))
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="3D projection: x {html.escape(ax.label)}, y {html.escape(ay.label)}, z {html.escape(az.label)}">']
    for a, b in (((0, 0, 0), (1, 0, 0)), ((0, 0, 0), (0, 1, 0)), ((0, 0, 0), (0, 0, 1)), ((1, 0, 0), (1, 1, 0)), ((0, 1, 0), (1, 1, 0)), ((0, 1, 0), (0, 1, 1)), ((0, 0, 1), (0, 1, 1)), ((0, 0, 1), (1, 0, 1)), ((1, 0, 0), (1, 0, 1))):
        (x1, y1), (x2, y2) = P(*a), P(*b); o.append(f'<line class="g" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    for t in ax.ticks:
        x, y = P(ax.t(t), 0, 0); o.append(f'<text class="k" x="{x:.1f}" y="{y + 11:.1f}" text-anchor="middle">{ax.fmt.format(t)}</text>')
    for t in ay.ticks:
        x, y = P(1, ay.t(t), 0); o.append(f'<text class="k" x="{x + 5:.1f}" y="{y + 9:.1f}">{ay.fmt.format(t)}</text>')
    for t in az.ticks:
        x, y = P(0, 0, az.t(t)); o.append(f'<text class="k" x="{x - 5:.1f}" y="{y + 3:.1f}" text-anchor="end">{az.fmt.format(t)}</text>')
    for lab, p, anc, dx, dy in ((ax.label, P(.5, 0, 0), 'middle', -8, 34), (ay.label, P(1, .5, 0), 'start', 26, 18), (az.label, P(0, 0, 1), 'start', -4, -10)):
        o.append(f'<text class="l" x="{p[0] + dx:.1f}" y="{p[1] + dy:.1f}" text-anchor="{anc}">{html.escape(lab)}</text>')
    pts = []
    for k, c in cells.items():
        u, v, w = ax.t(get['x'](k, c)), ay.t(get['y'](k, c)), az.t(get['z'](k, c))
        d = u * math.sin(AZ) + v * math.cos(AZ)
        px, py = P(u, v, w); fx, fy = P(u, v, 0)
        pts.append((d, px, py, fx, fy, k, c))
    for d, px, py, fx, fy, k, c in sorted(pts, key=lambda t: t[0]):
        o.append(f'<line class="f" x1="{px:.1f}" y1="{py:.1f}" x2="{fx:.1f}" y2="{fy:.1f}"/>')
    for d, px, py, fx, fy, k, c in sorted(pts, key=lambda t: t[0]):
        o.append(marker(px, py, k, colour(k, c), f'situation {k[0]}, x {k[1]:g}, R {k[2]:g}, {k[3]} phases'))
    o.append('</svg>')
    return ''.join(o)


def marker(x, y, k, cls, tip):
    """Situation a is a circle, b a square: the shape carries the situation so the colour is free for the outcome and a greyscale print still tells them apart."""
    t = f'<title>{html.escape(tip)}</title>'
    return (f'<circle class="p {cls}" cx="{x:.1f}" cy="{y:.1f}" r="4.2">{t}</circle>' if k[0] == 'a'
            else f'<rect class="p {cls}" x="{x - 3.8:.1f}" y="{y - 3.8:.1f}" width="7.6" height="7.6">{t}</rect>')


def svg2d(cells, ax, ay, get, colour, W=460, H=350, line_by=None):
    """The flat slice: the same cells on two axes; the third axis is the line each point belongs to (joined in order of x)."""
    l, r, t, b = 46, W - 14, 16, H - 44
    X = lambda u: l + u * (r - l); Y = lambda v: b - v * (b - t)
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="2D slice: x {html.escape(ax.label)}, y {html.escape(ay.label)}">']
    for tk in ay.ticks:
        y = Y(ay.t(tk)); o.append(f'<line class="g" x1="{l}" y1="{y:.1f}" x2="{r}" y2="{y:.1f}"/><text class="k" x="{l - 4}" y="{y + 3:.1f}" text-anchor="end">{ay.fmt.format(tk)}</text>')
    for tk in ax.ticks:
        x = X(ax.t(tk)); o.append(f'<line class="g" x1="{x:.1f}" y1="{t}" x2="{x:.1f}" y2="{b}"/><text class="k" x="{x:.1f}" y="{b + 12}" text-anchor="middle">{ax.fmt.format(tk)}</text>')
    o.append(f'<text class="l" x="{(l + r) / 2:.1f}" y="{H - 8}" text-anchor="middle">{html.escape(ax.label)}</text><text class="l" x="12" y="{(t + b) / 2:.1f}" text-anchor="middle" transform="rotate(-90 12 {(t + b) / 2:.1f})">{html.escape(ay.label)}</text>')
    groups = {}
    for k, c in cells.items(): groups.setdefault(line_by(k), []).append((get['x'](k, c), get['z'](k, c), k, c))
    for g, pts in sorted(groups.items(), key=lambda kv: str(kv[0])):
        pts.sort(key=lambda p: p[0]); o.append('<polyline class="ln" points="' + ' '.join(f'{X(ax.t(p[0])):.1f},{Y(ay.t(p[1])):.1f}' for p in pts) + '"/>')
    for g, pts in sorted(groups.items(), key=lambda kv: str(kv[0])):
        for xv, yv, k, c in pts: o.append(marker(X(ax.t(xv)), Y(ay.t(yv)), k, colour(k, c), f'situation {k[0]}, x {k[1]:g}, R {k[2]:g}, {k[3]} phases'))
    o.append('</svg>')
    return ''.join(o)


def table(cells, cols, names):
    h = '<table><thead><tr><th>situation</th><th>x</th><th>R</th><th>phases</th>' + ''.join(f'<th>{n}</th>' for n in names) + '</tr></thead><tbody>'
    for k in sorted(cells, key=lambda k: (k[0], k[2], k[1])):
        c = cells[k]
        h += f'<tr><td>{k[0]}</td><td>{k[1]:g}</td><td>{k[2]:g}</td><td>{k[3]}</td>' + ''.join('<td>' + '; '.join(f'{v:g}' for v in c[col]) + f' (mean {mean(c[col]):.3g})</td>' for col in cols) + '</tr>'
    return h + '</tbody></table>'


PAGE = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>464c S1: 3D explorer mock</title><style>
:root{--bg:#fff;--fg:#1b1f23;--mut:#59636e;--grid:#d0d7de;--line:#8c959f;--a:#0072B2;--b:#D55E00;--c0:#c6dbef;--c1:#6baed6;--c2:#2171b5;--c3:#08306b;--c4:#000}
@media (prefers-color-scheme:dark){:root{--bg:#0d1117;--fg:#e6edf3;--mut:#9da7b3;--grid:#30363d;--line:#6e7681;--a:#56B4E9;--b:#E69F00;--c0:#16314d;--c1:#2c5f93;--c2:#5aa0de;--c3:#a8d0f5;--c4:#fff}}
body{background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,sans-serif;margin:0 auto;max-width:1040px;padding:16px}
h1{font-size:1.3rem}h2{font-size:1.05rem;margin:28px 0 4px}p,li{max-width:70ch}.mut{color:var(--mut)}
.row{display:flex;flex-wrap:wrap;gap:12px}.row>div{flex:1 1 380px;min-width:0}svg{width:100%;height:auto;display:block}
.g{stroke:var(--grid);stroke-width:1;fill:none}.k{fill:var(--mut);font-size:9.5px}.l{fill:var(--fg);font-size:10.5px}.f{stroke:var(--grid);stroke-width:.7;stroke-dasharray:2 2}.ln{stroke:var(--line);stroke-width:1;fill:none;opacity:.6}
.p{stroke:var(--bg);stroke-width:.8}.s0{fill:var(--c0);stroke:var(--line)}.s1{fill:var(--c1)}.s2{fill:var(--c2)}.s3{fill:var(--c3)}.s4{fill:var(--c4)}.sa{fill:var(--a)}.sb{fill:var(--b)}
.leg{font-size:13px;color:var(--mut)}.leg i{display:inline-block;width:11px;height:11px;margin:0 4px 0 12px;vertical-align:-1px;border:1px solid var(--line)}
table{border-collapse:collapse;font-size:12px;width:100%}th,td{border:1px solid var(--grid);padding:2px 5px;text-align:left}.tw{overflow-x:auto;max-height:260px}
</style></head><body>
<h1>464c S1: the 3D explorer, a mock on run 11</h1>
<p class="mut">Provisional data (run 11, `results/442c-run11/export/cells.csv.gz`, arm C: proactive council lag 1, tranche levy N1). Every point is a computed cell; nothing is estimated between cells and no surface is drawn. Circle is situation a, square is situation b (never pooled). The three sets below are candidates for the author to choose from, not a choice: the axes are interchangeable in the page that S2 builds. Hover a point for its cell. The flat slice beside each 3D view shows the same cells on two axes, one line per value of the third.</p>
%BODY%
</body></html>'''


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default=str(ROOT / 'results' / '464c-3d-explorer' / 'mock.html')); a = ap.parse_args()
    cells = load()
    nph10 = {k: c for k, c in cells.items() if k[3] == 10}
    ax = Axis('pace x (% a year, log)', 5, 100, [5, 10, 20, 50, 100], 'log'); ay = Axis("fund return R (% a year)", 3.5, 5.5, [3.5, 4.74, 5.5], 'lin')
    bins = lambda v, edges: sum(v >= e for e in edges)           # display bins, stated in the legend; the stored value is in the table
    panels = []
    # Set A: pace, fund return, breach in any year; colour is the situation's own (a blue, b vermillion): no outcome tier is picked out
    azb = Axis('breach, any year (% of paths)', 0, 8, [0, 2, 4, 6, 8])
    getA = dict(x=lambda k, c: k[1], y=lambda k, c: k[2], z=lambda k, c: mean(c['breach_any_year_pct']))
    colS = lambda k, c: 'sa' if k[0] == 'a' else 'sb'
    panels.append(('A. Where the promise breaks: pace x, fund return, breach in any year', 'Set A reads the breach on the vertical axis against the pace and the fund return: the lines (3.5, 4.74, 5.5) of the flat slice are the fund returns. Colour is the situation, which is a lever, so no tier of the outcome is singled out. Breach is unmet replacement above 0.01% of GDP in some year.',
                   svg3d(nph10, ax, ay, azb, getA, colS), svg2d(nph10, ax, azb, getA, colS, line_by=lambda k: (k[0], k[2])), table(nph10, ['breach_any_year_pct', 'breach_by_year_100_pct'], ['breach any year (%, seeds)', 'breach by year 100 (%, seeds)']),
                   '<span class="leg">colour <i style="background:var(--a)"></i>situation a (circle)<i style="background:var(--b)"></i>situation b (square)</span>'))
    # Set B: the same two levers, the nine: share of paths that never finish replacing the nine, coloured by breach in 5 stated bins
    azn = Axis('never nine (% of paths)', 0, 100, [0, 25, 50, 75, 100])
    getB = dict(x=lambda k, c: k[1], y=lambda k, c: k[2], z=lambda k, c: mean(c['never_nine_pct']))
    edges = (0.5, 2, 4, 6)
    colB = lambda k, c: f's{bins(mean(c["breach_any_year_pct"]), edges)}'
    panels.append(('B. How far the design reaches: pace x, fund return, the nine never completed, colour breach', 'Set B puts the completion on the vertical axis and the breach in the colour, in five stated bins (under 0.5, 0.5 to under 2, 2 to under 4, 4 to under 6, 6% of paths and over). It shows the two outcomes of one cell together, which a 2D slice cannot without a third panel.',
                   svg3d(nph10, ax, ay, azn, getB, colB), svg2d(nph10, ax, azn, getB, colB, line_by=lambda k: (k[0], k[2])), table(nph10, ['never_nine_pct', 'never_six_pct', 'breach_any_year_pct'], ['never nine (%, seeds)', 'never six (%, seeds)', 'breach any year (%, seeds)']),
                   '<span class="leg">colour = breach any year <i class="s0" style="background:var(--c0)"></i>&lt; 0.5<i style="background:var(--c1)"></i>0.5 to &lt; 2<i style="background:var(--c2)"></i>2 to &lt; 4<i style="background:var(--c3)"></i>4 to &lt; 6<i style="background:var(--c4)"></i>6 and over</span>'))
    # Set C: the death calendar as an axis: 10 and 15 phases, at one fund return per slice; z is breach
    c15 = {k: c for k, c in cells.items() if k[2] == 3.5}
    ayc = Axis('death phases (count)', 10, 15, [10, 15]); getC = dict(x=lambda k, c: k[1], y=lambda k, c: k[3], z=lambda k, c: mean(c['breach_any_year_pct']))
    azc = Axis('breach, any year (% of paths)', 0, 8, [0, 2, 4, 6, 8])
    panels.append(('C. A sensitivity as an axis: pace x, death calendar (10 or 15 phases), breach, at fund return 3.5', 'Set C shows what the 15-phase calendar does to the breach at the lower fund return (the 442c report: it moves the breach only there). A two-valued axis is a poor 3D axis; the flat slice (one line per situation and calendar) reads it better. It is here to show how the swap behaves on a category-like axis.',
                   svg3d(c15, ax, ayc, azc, getC, colS), svg2d(c15, ax, azc, getC, colS, line_by=lambda k: (k[0], k[3])), table(c15, ['breach_any_year_pct'], ['breach any year (%, seeds)']), colS and '<span class="leg">colour <i style="background:var(--a)"></i>situation a (circle)<i style="background:var(--b)"></i>situation b (square)</span>'))
    body = ''
    for title, text, s3, s2, tb, leg in panels:
        body += f'<h2>{html.escape(title)}</h2><p>{text}</p>{leg}<div class="row"><div>{s3}</div><div>{s2}</div></div><div class="tw">{tb}</div>'
    Path(a.out).write_text(PAGE.replace('%BODY%', body))
    print(f'{len(cells)} cells of arm C (10 and 15 phases), {len(nph10)} at ten phases -> {a.out}')


if __name__ == '__main__':
    main()
