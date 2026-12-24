"""315c tables: reads OUT/meta.json and OUT/cell_*.npz from `run.py`; writes OUT/tables.md. Run: python -I results/315c-decile-incidence/tables.py DIR
Every cell is read under `proportional` (today's rule) and `etb` (income tax, NICs and VAT by the ONS decile shares). Households are 305c's five (joint reading, median over paths, pounds a household a year, base-year pounds; `same` is within
0.1% of the decile's gross income of zero). The bloc, `half` (= `maj50`, see below), `gross` and the burden are means over paths of shares of households (M16, M16b, M17); six = the first six taxes retired, nine = all. A section that raises prints 'This section failed' with the last traceback line."""
import sys, os, json, traceback
import numpy as np

D = sys.argv[1] if len(sys.argv) > 1 else 'out'
M = json.load(open(f'{D}/meta.json'))
CELLS = M['cells']
Z = {k: np.load(f'{D}/cell_{k}.npz') for k in CELLS if os.path.exists(f'{D}/cell_{k}.npz')}
T = M['today']
HH = T['households']
KEYS = ('i', 'ii', 'iii', 'iv', 'v')
METH = ('proportional', 'etb')
f0 = lambda v: 'n/a' if v is None or v != v else f'{v:,.0f}'
f1 = lambda v: 'n/a' if v is None or v != v else f'{v:,.1f}'
pc = lambda v: 'n/a' if v is None or v != v else f'{100 * v:.0f}%'
tol = lambda k: 1e-3 * T['income'][HH[k]['dec'] - 1]
verdict = lambda v, k: 'better' if v > tol(k) else 'worse' if v < -tol(k) else 'same'
MD = []
w = lambda s='': MD.append(s)
sel = lambda sit, path, end: next((k for k, c in CELLS.items() if c['sit'] == sit and c['path'] == path and c['end'] == end and k in Z), None)
MID = next((c['path'] for c in CELLS.values() if c['path'] and c['path'] not in ('w10m_n100_log_linear', 'w1m_n20_log_linear')), None)
PATHS = [(None, 'fixed'), (MID, 'descent: 5m start, 40 years'), ('w10m_n100_log_linear', 'descent: 10m start, 100 years'), ('w1m_n20_log_linear', 'descent: 1m start, 20 years')]
SITS = sorted({c['sit'] for c in CELLS.values()})
MAIN = 150_000.0


def section(name, fn):
    try:
        fn()
    except Exception:
        w(f'*This section failed ({name}): {traceback.format_exc().splitlines()[-1]}*')
        w()


def pos(z, m, k, s, mode, st='med'):
    return z[f'{m}|{k}|joint|{s}|{mode}|{st}']


def record():
    w('# 315c: decile-specific incidence of income tax, NICs and VAT, and the visible majority')
    w()
    w(f"Study run: brief 315c, commit `{M['commit']}`, seed {M['seed']}, {M['paths']} paths, horizon {M['horizon']} years, {len(Z)} of {len(CELLS)} cells run; failed: {M['failed'] or 'none'}. Pace x {M['x_base']}. Each cell is read "
      "under `incidence: proportional` (today's rule: income tax, NICs and VAT in proportion to gross income) and `incidence: etb` (the ONS decile shares, register rows I-H9a to I-H11j). Totals across deciles are unchanged by construction.")
    w()
    ch = [v for c in M['checks'].values() for v in c.values()]
    g = lambda key: max(abs(x[key]) for c in M['checks'].values() for x in c.values() if isinstance(x, dict) and key in x)
    w('## Checks')
    w()
    w(f"- Sum test: the largest absolute difference between a tax's pounds over the deciles under `etb` and under `proportional`, over all cells: {max(c['etb']['inc_sum_vs_proportional'] for c in M['checks'].values()):.2e} pounds a household a year.")
    w(f"- `proportional` equals the call with no method: {max(c[m]['inc_default_equals_method'] for c in M['checks'].values() for m in METH):.1e}.")
    w(f"- `maj50` equals the stored `half` of M16 (largest absolute difference, any year, path, cell, method): {max(c[m][t]['maj50_minus_half'] for c in M['checks'].values() for m in METH for t in ('six', 'nine')):.1e} (see the note at the maj50 table).")
    w(f"- `maj50` implies the bloc (largest excess of maj50 over the bloc share): {max(c[m][t]['maj50_above_bloc'] for c in M['checks'].values() for m in METH for t in ('six', 'nine')):.1e}.")
    w(f"- The net reading against the gross one: the largest excess of `maj50` over `gross`, any year, path, cell and method: {max(c[m][t]['gross_below_maj50'] for c in M['checks'].values() for m in METH for t in ('six', 'nine')):.2e} (positive where a payer's WDT net of refunds is negative, a refund year, so the net position exceeds the saving; the two agree when no WDT is paid).")
    w(f"- 305c's own check, the independent reading's mean position against the model's M16 `net_gbp`: largest difference {max(float(Z[k][f'{m}|check_bloc_net_max_abs_diff']) for k in Z for m in METH):.3g} pounds.")
    w()


def incidence():
    k0 = next(iter(Z))
    nm = M['names9']
    w('## What moves: the nine taxes by income decile (pounds a household a year) and the saving at the limit')
    w()
    for m in METH:
        inc = np.array(Z[k0][f'{m}|r|inc'])
        w(f'### `{m}`')
        w()
        w('| tax | ' + ' | '.join(f'D{d}' for d in range(1, 11)) + ' |')
        w('|---|' + '---:|' * 10)
        for i, n in enumerate(nm):
            w(f'| {i + 1}. {n} | ' + ' | '.join(f0(v) for v in inc[i]) + ' |')
        w()
    a, b = (np.array(Z[k0][f'{m}|r|inc']) for m in METH)
    bill, income = np.array(T['bill']), np.array(T['income'])
    w('| decile | old total tax | saving six, proportional | six, etb | saving nine, proportional | nine, etb | nine etb as % of old tax | nine proportional as % of old tax |')
    w('|---:|---:|---:|---:|---:|---:|---:|---:|')
    for d in range(10):
        w(f"| {d + 1} | {f0(bill[d])} | {f0(a[:6, d].sum())} | {f0(b[:6, d].sum())} | {f0(a[:, d].sum())} | {f0(b[:, d].sum())} | {f1(100 * b[:, d].sum() / bill[d])} | {f1(100 * a[:, d].sum() / bill[d])} |")
    w()
    w('A saving above 100% of a decile\'s old total tax bill (the nine, proportional, in the low deciles) is the 305c finding: gross-income incidence gives the low deciles more of the retired taxes than they pay. Under `etb` the figure falls where it exceeded the bill.')
    w()


def households():
    w('## The five households under both incidences (joint reading, median over paths; pounds a household a year, and the verdict)')
    w()
    YR = (30, 60, 100, 200)
    for sit in SITS:
        for path, lab in PATHS[:2]:
            k0 = sel(sit, path, MAIN)
            if not k0:
                continue
            z = Z[k0]
            for s in ('nine', 'six'):
                for mode in ('limit', 'run'):
                    w(f"### Situation {sit}, {lab}, end threshold 150,000, {s} {'all replaced' if mode == 'limit' else 'at the run\'s replaced share'}")
                    w()
                    w('| household | ' + ' | '.join(f'y{y}: proportional / etb' for y in YR) + ' |')
                    w('|---|' + '---|' * len(YR))
                    for k in KEYS:
                        cs_ = []
                        for y in YR:
                            v = [float(pos(z, m, k, s, mode)[y - 1]) for m in METH]
                            vd = [verdict(x, k) for x in v]
                            cs_.append(f"{f0(v[0])} ({vd[0]}) / {f0(v[1])} ({vd[1]})" + (' **changed**' if vd[0] != vd[1] else ''))
                        w(f"| {k}: {HH[k]['label']} | " + ' | '.join(cs_) + ' |')
                    w()


def changed():
    w('## Every changed verdict: household x cell x year, joint reading, median over paths')
    w()
    w('A verdict changes when the median position is better / same / worse under `etb` than under `proportional`. Years 30, 60, 100 and 200; the nine and the six, all replaced (limit) and at the run\'s replaced share.')
    w()
    w('| situation | path | end | household | set | mode | year | proportional | etb |')
    w('|---|---|---:|---|---|---|---:|---|---|')
    n = 0
    for k, c in CELLS.items():
        if k not in Z:
            continue
        for h in KEYS:
            for s in ('nine', 'six'):
                for mode in ('limit', 'run'):
                    for y in (30, 60, 100, 200):
                        v = [float(pos(Z[k], m, h, s, mode)[y - 1]) for m in METH]
                        vd = [verdict(x, h) for x in v]
                        if vd[0] != vd[1]:
                            n += 1
                            w(f"| {c['sit']} | {c['path'] or 'fixed'} | {c['end']:,.0f} | {h}: {HH[h]['label']} | {s} | {mode} | {y} | {f0(v[0])} ({vd[0]}) | {f0(v[1])} ({vd[1]}) |")
    w()
    w(f'{n} changed verdicts.')
    w()


def bloc():
    w('## The beneficiary bloc and the burden under both incidences (M16, M17; mean over paths)')
    w()
    YR = (10, 30, 60, 100)
    for sit in SITS:
        for path, lab in PATHS:
            k0 = sel(sit, path, MAIN)
            if not k0:
                continue
            z = Z[k0]
            w(f'### Situation {sit}, {lab}, end threshold 150,000')
            w()
            w('| set | incidence | bloc ' + ' | bloc '.join(f'y{y}' for y in YR) + ' | first year bloc >50% (never) | held / fell | burden share y10 / y30 | peak burden mean D1 / D5 / D10 (GBP) | rebate-sized, % of GDP, summed over deciles |')
            w('|---|---|' + '---:|' * len(YR) + '---|---|---|---|---|')
            for s in ('six', 'nine'):
                for m in METH:
                    r = lambda q: z[f'{m}|r|{s}|{q}']
                    first = r('share|first')
                    fy = first[first > 0]
                    w(f"| {s} | {m} | " + ' | '.join(pc(float(r('share|mean')[y - 1])) for y in YR) + f" | {f1(float(np.median(fy))) if len(fy) else 'n/a'} ({100 * (first == 0).mean():.0f}%) | {100 * float(r('share|held').mean()):.0f}% / {100 * float(r('share|fell').mean()):.0f}% | "
                      f"{pc(float(r('burden_share')[9]))} / {pc(float(r('burden_share')[29]))} | {f0(float(r('burden_peak')[0]))} / {f0(float(r('burden_peak')[4]))} / {f0(float(r('burden_peak')[9]))} | {f1(float(r('rebate').sum()))} |")
            w()


def maj50():
    w('## The three readings by decade: bloc, `half` (net of the WDT) and the visible majority `maj50` (M16b)')
    w()
    w('Households. **`maj50` equals the stored M16 `half` array for array**: the code has always compared a payer\'s position net of its WDT with half the old bill, although the M16 text said "saving". The gross reading (`gross`: the saving alone at least half the old bill, ignoring the WDT) is the row the brief called "half" and is shown beside. The pack holds no adults by decile, so no adult-weighted share is given. Mean over paths of the share of households.')
    w()
    DEC = (10, 20, 30, 40, 50, 60, 70, 80, 90, 100)
    for sit in SITS:
        for path, lab in PATHS:
            k0 = sel(sit, path, MAIN)
            if not k0:
                continue
            z = Z[k0]
            for s in ('nine', 'six'):
                w(f'### Situation {sit}, {lab}, {s} taxes')
                w()
                w('| year | bloc: proportional / etb | gross: proportional / etb | maj50: proportional / etb |')
                w('|---:|---|---|---|')
                for y in DEC:
                    w(f'| {y} | ' + ' | '.join(' / '.join(pc(float(z[f"{m}|r|{s}|{q}|mean"][y - 1])) for m in METH) for q in ('share', 'half_gross', 'maj50')) + ' |')
                w()
    w('### First year each reading passes 50% of households, whether it holds to the horizon or falls back (nine taxes; median first year, share of paths never / held / fell)')
    w()
    w('| situation | path | incidence | bloc | gross | maj50 |')
    w('|---|---|---|---|---|---|')
    for sit in SITS:
        for path, lab in PATHS:
            k0 = sel(sit, path, MAIN)
            if not k0:
                continue
            for m in METH:
                cs_ = []
                for q in ('share', 'half_gross', 'maj50'):
                    r = lambda x: Z[k0][f'{m}|r|nine|{q}|{x}']
                    first = r('first')
                    fy = first[first > 0]
                    cs_.append(f"{f0(float(np.median(fy))) if len(fy) else 'n/a'}; {100 * (first == 0).mean():.0f}% / {100 * r('held').mean():.0f}% / {100 * r('fell').mean():.0f}%")
                w(f'| {sit} | {lab} | {m} | ' + ' | '.join(cs_) + ' |')
    w()
    w('Same for the six taxes:')
    w()
    w('| situation | path | incidence | bloc | gross | maj50 |')
    w('|---|---|---|---|---|---|')
    for sit in SITS:
        for path, lab in PATHS:
            k0 = sel(sit, path, MAIN)
            if not k0:
                continue
            for m in METH:
                cs_ = []
                for q in ('share', 'half_gross', 'maj50'):
                    r = lambda x: Z[k0][f'{m}|r|six|{q}|{x}']
                    first = r('first')
                    fy = first[first > 0]
                    cs_.append(f"{f0(float(np.median(fy))) if len(fy) else 'n/a'}; {100 * (first == 0).mean():.0f}% / {100 * r('held').mean():.0f}% / {100 * r('fell').mean():.0f}%")
                w(f'| {sit} | {lab} | {m} | ' + ' | '.join(cs_) + ' |')
    w()


for nm, fn in (('record', record), ('incidence', incidence), ('households', households), ('changed', changed), ('bloc', bloc), ('maj50', maj50)):
    section(nm, fn)
open(f'{D}/tables.md', 'w').write('\n'.join(MD) + '\n')
print('\n'.join(MD))
