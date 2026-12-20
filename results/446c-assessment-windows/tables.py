"""446c: tables from `out/` (cells.csv, meta.json written by run.py; one stage per run). Usage: python -I results/446c-assessment-windows/tables.py out
Situations a and b, paces and the fund's return are never pooled: one block per group (situation, pace, paths, years, council, fund return), the mean over seeds.
1. THE ARMS against A0 (the arm `n1-sync-overlay` of the group): the refund cash (years 1 to 30, % of GDP, and its change), the peak of the 95th percentile of the yearly refund, the receipts (years 1 to 30, and the change), the accrued unpaid refund
   liability and the receipts delayed (% of GDP, years 10 and 100), the open balance at year 100 (billions), the premium paid (percent-of-GDP years to year 100), and the breach (`fail_pct`, any year of the horizon).
2. THE SEPARATING DIAGNOSTIC, apart from solvency: the PV of cash receipts less refunds, at the safe return 0, 1, 2 and at the fund's return 3.5 and 4.74, to year 100 and year 300, against A0's as a share of A0's, with the open balance at the
   year (discounted) added. A window that only moves cash in time has a gap that closes when the open balance is added and, at the safe rate it is charged, once the premium repays it.
3. THE ELECTION: `volatile` beside `even` (same mix, stagger, base), every measure of section 1 as a difference.
4. THE PREMIUM BREAK-EVEN (the premium stage): for each arm and levy, the deferral charge d at which the PV gap to year 300 at the fund's return 4.74 (the open balance added) is zero, by a straight line through the swept points
   (d = 0 is the arm of the arms stage), and the gap at the largest charge swept; "beyond" says the line crosses zero above the sweep."""
import csv, json, re, sys
from collections import defaultdict
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else 'out')
rows = [r for d in sys.argv[1:] or ['out'] for r in csv.DictReader(open(Path(d) / 'cells.csv'))]        # more than one out dir: the break-even joins the premium stage to the arms stage (its d = 0 cells); the tables are written to the first
meta = json.loads((OUT / 'meta.json').read_text())
num = lambda v: float(v) if v not in ('', None) else None
KEY = ('sit', 'x', 'paths', 'years', 'council', 'ret') + (('phases',) if rows and rows[0].get('phases') else ())       # the death-calendar stage (446c ruling 4) adds the count of death phases
grp = defaultdict(lambda: defaultdict(list))
for r in rows:
    grp[tuple(r[k] for k in KEY)][r['arm'].split('@r')[0] if '@r' in r['arm'] else r['arm']].append(r)
A0 = 'n1-sync-overlay'


def mean(rs, k):
    v = [num(r.get(k)) for r in rs if num(r.get(k)) is not None]
    return sum(v) / len(v) if v else None


def pct(a, b):
    return '' if a is None or not b else f'{100.0 * (a / b - 1.0):+.1f}%'


def f(v, d=3):
    return '' if v is None else f'{v:.{d}g}'


def base_of(arms):
    return next((v for a, v in arms.items() if a.split('@')[0] == A0), None)


def block(head, lines):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(l) + ' |' for l in lines]


def order(arms):
    return sorted(arms, key=lambda a: (a.split('@')[0] != A0, a))


def sec1(arms):
    base = base_of(arms)
    b = lambda k: mean(base, k) if base else None
    out = []
    for a in order(arms):
        m = lambda k: mean(arms[a], k)
        out.append([a, f(m('fail_pct')), f(m('ref_pct_y1_30')), pct(m('ref_pct_y1_30'), b('ref_pct_y1_30')), f(m('ref_peak_p95')), f(m('tax_pct_y1_30')), pct(m('tax_pct_y1_30'), b('tax_pct_y1_30')),
                    f(m('owed_pct_y10')), f(m('owed_pct_y100')), f(m('due_pct_y10')), f(m('due_pct_y100')), f(m('open_y100')), f((m('prem_in_100') or 0) + (m('prem_out_100') or 0))])
    return block(['arm', 'breach any yr %', 'ref y1-30 % GDP', 'vs A0', 'ref peak p95', 'tax y1-30 % GDP', 'vs A0', 'owed y10', 'owed y100', 'due y10', 'due y100', 'open y100 bn', 'premium y1-100'], out)


def sec2(arms):
    base = base_of(arms)
    cols = [(y, s) for y in (100, 300) for s in ('0', '2', '3.5', '4.74')]
    out = []
    for a in order(arms):
        line = [a]
        for y, s in cols:
            for k in (f'pv{y}_s{s}', f'pvo{y}_s{s}'):
                x, bb = mean(arms[a], k), (mean(base, k) if base else None)
                line.append(pct(x, bb) if x is not None else '')
        out.append(line)
    return block(['arm'] + [f'{k} y{y} s{s}' for y, s in cols for k in ('PV', 'PV+open')], out)


def sec3(arms):
    out = []
    for a in sorted(arms):
        if not a.endswith('-volatile'):
            continue
        e = arms.get(a[:-len('-volatile')])
        if e is None:
            continue
        m, n = (lambda k: mean(arms[a], k)), (lambda k: mean(e, k))
        d = lambda k: f(None if m(k) is None or n(k) is None else m(k) - n(k))
        out.append([a, d('fail_pct'), d('ref_pct_y1_30'), d('ref_peak_p95'), d('tax_pct_y1_30'), d('owed_pct_y100'), d('due_pct_y100'), d('open_y100'), pct(m('pv300_s0'), n('pv300_s0'))])
    return block(['volatile minus even', 'breach', 'ref y1-30', 'ref peak p95', 'tax y1-30', 'owed y100', 'due y100', 'open y100', 'PV300 s0'], out) if out else []


md = ['# 446c assessment windows: tables', '', f"stage {meta.get('stage')}, cells {meta['cells']}, dry {meta['dry']}, wall {meta['wall_s']} s, failed {len(meta['failed'])}, equivalence unit {meta['equivalence_ok']}, full-size seconds {meta['full_size_seconds']}", '']
if rows and rows[0].get('adv'):                                                  # the stress stages (446c rulings 6, 8, 9): arms against the crash, per situation, fund return and crash shift
    SC = {'none': 'no crash', 'A1': 'A1 growth 0, years 30-49', 'A2': 'A2 30% fall, year 40', 'A3': 'A3 growth 0.5%, years 20-59', 'A4': 'A4 20% fall, years 30 and 60'}
    md += ['Every crash moves the fund\'s return with the wealth: A1 and A3 set the fund\'s asset return to 0 and 0.5% in the crash years, A2 and A4 cut it by 30% and 20% in the crash year (`mix_return` in `council_two.py` and `stall.py`), as they cut every class\'s gain. Refunds up, receipts down and the reserve down therefore come together in these runs: the joint downside is **tested in the four shapes**, not for other joint shapes (a longer or deeper fall of the return alone is untested; ruling 8, `project/negative-impact-register.md` row 2). The crash year is shifted by the crash shift in the group title; "none" is the cell without a crash.', '']
    MEASURES = [('breach any yr %', 'fail_pct'), ('breach by yr 100 %', 'fail100_pct'), ('ref peak p95 (% GDP)', 'ref_peak_p95'), ('owed y100 (% GDP)', 'owed_pct_y100'), ('fund L y100 (% GDP)', 'L_y100'), ('PV300 (s 0) vs n1, same crash', 'pvo300_s0')]
    advs = [a for a in SC if any(r['adv'] == a for r in rows)]
    for ph in sorted({r['phases'] for r in rows}, key=int):
        for ks in sorted({r['crash_shift'] for r in rows}):
            for sit in sorted({r['sit'] for r in rows}):
                for ret in sorted({r['ret'] for r in rows}, reverse=True):
                    sub = [r for r in rows if r['phases'] == ph and r['crash_shift'] == ks and r['sit'] == sit and r['ret'] == ret]
                    if not sub:
                        continue
                    n3 = ' (10 phases carry the calendar lump in n3 sync; labelled comparison)' if ph == '10' else ''
                    md += [f"## Situation {sit}, fund return {ret}, {ph} death phases{n3}, " + ('crash as in the scenario code' if ks == '' else f'crash shifted {ks} years') + f", seeds {len({r['seed'] for r in sub})}, paths {sorted({r['paths'] for r in sub})}", '']
                    for title, col in MEASURES:
                        out = []
                        for a in sorted({r['arm'].split('#')[0] for r in sub}, key=lambda a: (a != A0, a)):
                            line = [a]
                            for adv in advs:
                                c = [r for r in sub if r['arm'].split('#')[0] == a and r['adv'] == adv]
                                if col == 'pvo300_s0':
                                    z = [r for r in sub if r['arm'].split('#')[0] == A0 and r['adv'] == adv]
                                    line.append(pct(mean(c, col), mean(z, col)) if c and z else '')
                                else:
                                    v = mean(c, col)
                                    line.append(f(v) if v is not None else '')
                            out.append(line)
                        md += ['**' + title + '**', ''] + block(['arm'] + [SC[a] for a in advs], out) + ['']
    (OUT / 'tables.md').write_text('\n'.join(md), encoding='utf-8')
    print(f'wrote {OUT / "tables.md"}: stress tables')
    sys.exit(0)
for key in sorted(grp):
    arms = grp[key]
    md += ['## Situation %s, pace x %s, %s paths, %s years, council %s, fund return %s' % key[:6] + (f', {key[6]} death phases' if len(key) > 6 else ''), '', '### 1. The arms against A0', ''] + sec1(arms) + ['', '### 2. The separating diagnostic: PV of cash receipts less refunds against A0 (PV: cash only; PV+open: with the open balance, discounted)', ''] + sec2(arms) + ['']
    s3 = sec3(arms)
    md += (['### 3. The election: volatile minus even', ''] + s3 + ['']) if s3 else []
# the premium break-even: the premium stage joined to the arms stage's d = 0 cells of the same group
def interp(pts):
    n, sx, sy = len(pts), sum(p[0] for p in pts), sum(p[1] for p in pts)
    sxx, sxy = sum(p[0] ** 2 for p in pts), sum(p[0] * p[1] for p in pts)
    den = n * sxx - sx ** 2
    if n < 2 or den == 0:
        return None
    b = (n * sxy - sx * sy) / den
    return (sy - b * sx) / n, b                                              # intercept, slope


DV, FV = re.compile(r'-d(\d[\d.]*)(?=-|$|@)'), re.compile(r'-f(\d[\d.]*)(?=-|$|@)')       # the deferral and the levy in an arm label (`-delta` is the base, not a charge)
sweep = [r for r in rows if DV.search(r['arm']) or FV.search(r['arm'])]
if sweep:
    md += ['### 4. The premium break-even (pace 34, fund return 4.74): the deferral charge d (percent a year) at which the PV gap to year 300 at 4.74, open balance added, is zero', '']
    out = []
    for sit in sorted({r['sit'] for r in sweep}):
        fam = defaultdict(list)
        for r in rows:
            if r['sit'] == sit and r['x'] == '34' and r['ret'] == '4.74' and r['council'] == 'pro' and r['paths'] == '1000':
                fv = FV.search(r['arm'])
                fam[(FV.sub('', DV.sub('', r['arm'])), fv.group(1) if fv else '0')].append(r)
        a0 = [r for r in rows if r['sit'] == sit and r['x'] == '34' and r['ret'] == '4.74' and r['arm'] == A0 and r['paths'] == '1000']
        b = mean(a0, 'pvo300_s4.74')
        if not b:
            continue                                                         # the premium job alone has no A0: the joined run (several out dirs) writes this table
        for (a, lev) in sorted(fam):
            pts = defaultdict(list)
            for r in fam[(a, lev)]:
                d = float(DV.search(r['arm']).group(1)) if DV.search(r['arm']) else 0.0
                if num(r.get('pvo300_s4.74')) is not None:
                    pts[d].append(num(r['pvo300_s4.74']))
            if len(pts) < 3 or lev == '0' and 0.0 not in pts:
                continue
            xy = [(d, 100.0 * (sum(v) / len(v) / b - 1.0)) for d, v in sorted(pts.items())]
            fit = interp(xy)
            if fit is None:
                continue
            c, sl = fit
            star = 'no crossing' if sl == 0 else (f'{-c / sl:.3g}' if 0 <= -c / sl <= 4.74 else ('beyond 4.74' if -c / sl > 4.74 else 'below 0'))
            out.append([sit, a, 'phi1 ' + lev, f'{xy[0][1]:+.1f}% at d {xy[0][0]:g}', f'{xy[-1][1]:+.1f}% at d {xy[-1][0]:g}', star])
    md += (block(['situation', 'arm', 'levy phi1 (%)', 'gap at the lowest d swept', 'gap at the highest d swept', 'break-even d (%)'], out) if out else ['(needs the arms stage: run tables.py on both out dirs)']) + ['']
md += ['The PV gap is the PV of cash receipts less refunds against A0, as a share of A0. `+open` adds the balance still open at the year (receipts delayed less refunds owed), discounted. A synchronised mix has no settlement before its first window ends.', '']
if len(KEY) > 6:
    md += ['### 5. The death calendar (446c ruling 4): the same arms at 10, 15 and 30 death phases; the mean over seeds, breach any year in percent of paths', '']
    ph = sorted({r['phases'] for r in rows}, key=int)
    out = []
    for sit in sorted({r['sit'] for r in rows}):
        for ret in sorted({r['ret'] for r in rows}):
            for a in sorted({r['arm'] for r in rows}):
                cells = [[r for r in rows if r['sit'] == sit and r['ret'] == ret and r['arm'] == a and r['phases'] == p] for p in ph]
                a0 = [[r for r in rows if r['sit'] == sit and r['ret'] == ret and r['arm'] == A0 and r['phases'] == p] for p in ph]
                if all(cells):
                    out.append([sit, ret, a] + [f"{f(mean(c, 'fail_pct'))} / {f(mean(c, 'fail100_pct'))} / {f(mean(c, 'ref_pct_y31_100'))} / {pct(mean(c, 'pvo300_s0'), mean(z, 'pvo300_s0'))}" for c, z in zip(cells, a0)])
    md += (block(['sit', 'fund return', 'arm'] + [f'{p} phases: breach any yr / by yr 100 / ref y31-100 % GDP / PV300 vs n1' for p in ph], out) if out else ['(a job holds one phase count: the table needs the three jobs read together)']) + ['']
(OUT / 'tables.md').write_text('\n'.join(md), encoding='utf-8')
print(f'wrote {OUT / "tables.md"}: {len(grp)} groups')
