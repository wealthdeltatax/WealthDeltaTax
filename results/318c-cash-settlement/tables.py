"""318c: tables of the cash settlement. Run from the repo root: python -I results/318c-cash-settlement/tables.py DIR
Reads run.py's output in DIR (meta.json, cell_<name>_<mode>.npz); writes tables.md. Medians over paths; pounds a household a year in base-year pounds; income is the decile's gross income of 305c's table,
liquid wealth the household's wealth x the liquid share of its line (the pack)."""
import sys, json, glob, os
import numpy as np

D = sys.argv[1]
M = json.load(open(f'{D}/meta.json'))
HH, YEARS, MODES = M['households'], M['years'], M['modes']
INC = {k: M['income_by_decile'][h['dec'] - 1] for k, h in HH.items()}
FILES = {}
for f in sorted(glob.glob(f'{D}/cell_*.npz')):
    b = os.path.basename(f)[5:-4]
    name, mode = b.rsplit('_', 1)
    FILES[name, mode] = np.load(f)
med = lambda a: float(np.median(a))
pc = lambda a, q: float(np.percentile(a, q))
money = lambda v: 'n/a' if v is None or not np.isfinite(v) else f'{v:,.0f}'
pct = lambda v: 'n/a' if v is None or not np.isfinite(v) else f'{v:.1f}'
LABEL = {'sale': 'sale (central)', 'lien': 'lien', 'income': f"income (cap {int(100 * M['income_cap'])}% of income)"}
cells = sorted(M['cells'], key=lambda n: (M['cells'][n]['sit'], M['cells'][n]['path'] or ''))
cl = lambda n: f"{M['cells'][n]['sit']}, {'fixed' if not M['cells'][n]['path'] else 'one descent'}"
md = ['# 318c: what "worse off" looks like in cash: a bill, a sale or a deferral', '',
      f"Study run: brief 318c, commit `{M['commit']}`, council cells of 305c, end threshold GBP {M['end']:,.0f} an adult, incidence `{M['incidence']}`, {M['paths']} paths, seed {M['seed']}, {M['horizon']} years, years read {YEARS}. "
      f"Pounds a household a year, base-year pounds, medians over paths. Failed cells: {M['failed'] or 'none'}. The income-mode cap ({int(100 * M['income_cap'])}% of income) is this study's assumption.", '',
      'Routes: **A** cash from savings (units of the line\'s financial wealth sold); **B** the asset (sold in `sale`, deferred on the lien in `lien`, paid from income up to the cap and the rest by sale in `income`); **C** in kind (shares transferred); '
      '**D** deferred (an accrued liability settled at a reset, death or the horizon). *Assessed* is the year\'s whole WDT by route; *paid in life* is the model\'s own in-life net (305c\'s reading: what is actually paid, a deferral not yet in it).', '']


def get(name, mode, key, h):
    return FILES[name, mode][f'{h}|{key}'] if (name, mode) in FILES else None


for name in cells:
    for h, hv in HH.items():
        pass
md += ['## 1. The WDT by route and mode', '', '| case | household | mode | year | assessed | A cash from savings | B asset | C in kind | D deferred | income paid | paid in life |', '|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|']
for name in cells:
    for h, hv in HH.items():
        for mode in MODES:
            if (name, mode) not in FILES:
                continue
            for y in YEARS:
                g = lambda k: get(name, mode, k, h)[y - 1]
                tot = g('A') + g('B') + g('C') + g('D')
                md.append(f"| {cl(name)} | {h} {hv['label']} | {LABEL[mode]} | {y} | {money(med(tot))} | {money(med(g('A')))} | {money(med(g('B')))} | {money(med(g('C')))} | {money(med(g('D')))} | {money(med(g('INC')))} | {money(med(g('paid')))} |")
md += ['', '## 2. The bill against income and liquid assets', '',
       'Percent of the household\'s income and of its liquid wealth (start of the year): the WDT assessed and the WDT paid in life; the share of the years 1 to the horizon in which the household pays by selling the asset (B or C above zero) and in which the cash paid exceeds its income and its liquid wealth (median over paths of the share of years).', '',
       '| case | household | mode | year | assessed / income % | paid / income % | assessed / liquid % | paid / liquid % | years paying by sale % | years paid > income % | years paid > liquid % |', '|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|']
for name in cells:
    for h, hv in HH.items():
        liq = hv['liq_share']
        for mode in MODES:
            if (name, mode) not in FILES:
                continue
            A_, B_, C_, D_, P_, W_ = (get(name, mode, k, h) for k in ('A', 'B', 'C', 'D', 'paid', 'w0'))
            tot, lw = A_ + B_ + C_ + D_, None if liq is None else liq * W_
            sale = ((B_ + C_) > 1e-9).mean(0)
            over_inc = (P_ > INC[h]).mean(0)
            over_liq = None if lw is None else (P_ > lw).mean(0)
            for y in YEARS:
                i = y - 1
                md.append(f"| {cl(name)} | {h} {hv['label']} | {LABEL[mode]} | {y} | {pct(100 * med(tot[i]) / INC[h])} | {pct(100 * med(P_[i]) / INC[h])} | "
                          f"{pct(None if lw is None else 100 * med(tot[i]) / max(med(lw[i]), 1e-9))} | {pct(None if lw is None else 100 * med(P_[i]) / max(med(lw[i]), 1e-9))} | "
                          f"{pct(100 * med(sale))} | {pct(100 * med(over_inc))} | {pct(None if over_liq is None else 100 * med(over_liq))} |")
md += ['', '## 3. The deferral: the lien against the asset (limited recourse)', '',
       'The deferred balance as a percent of the household\'s wealth at the start of the year (median and P90 over paths): the Route B lien LB (`lien` mode), the Route D liability A_D (every mode), and the pension-secured lien PL (the pensioner\'s limit; every mode); the share of years in which the LB grows.', '',
       '| case | household | mode | year | LB / wealth % (median, P90) | A_D / wealth % (median, P90) | PL / wealth % (median, P90) | years LB grows % |', '|---|---|---|---:|---|---|---|---:|']
for name in cells:
    for h, hv in HH.items():
        for mode in MODES:
            if (name, mode) not in FILES:
                continue
            W_ = get(name, mode, 'w0', h)
            rr = lambda k, i: (100 * get(name, mode, k, h)[i] / np.maximum(W_[i], 1e-9))
            grow = (np.diff(get(name, mode, 'LB', h), axis=0) > 1e-9).mean(0)
            for y in YEARS:
                i = y - 1
                md.append(f"| {cl(name)} | {h} {hv['label']} | {LABEL[mode]} | {y} | {pct(med(rr('LB', i)))}, {pct(pc(rr('LB', i), 90))} | {pct(med(rr('AD', i)))}, {pct(pc(rr('AD', i), 90))} | "
                          f"{pct(med(rr('PL', i)))}, {pct(pc(rr('PL', i), 90))} | {pct(100 * med(grow))} |")
md += ['', '## 4. The net position by mode', '',
       'The saving the household gets from the retired taxes (the six first) less the WDT it pays in life (305c\'s reading), pounds a household a year, median over paths, and the share of paths worse off (below zero). A deferral raises it now and is settled later (section 3).', '',
       '| case | household | mode | year | net position | worse off % of paths | change from sale |', '|---|---|---|---:|---:|---:|---:|']
for name in cells:
    for h, hv in HH.items():
        for mode in MODES:
            if (name, mode) not in FILES:
                continue
            for y in YEARS:
                net = get(name, mode, 'saving', h)[y - 1] - get(name, mode, 'paid', h)[y - 1]
                base = None if (name, 'sale') not in FILES else med(get(name, 'sale', 'saving', h)[y - 1] - get(name, 'sale', 'paid', h)[y - 1])
                md.append(f"| {cl(name)} | {h} {hv['label']} | {LABEL[mode]} | {y} | {money(med(net))} | {pct(100 * float((net < -1e-3 * INC[h]).mean()))} | {'n/a' if base is None else money(med(net) - base)} |")
md += ['', f"Households: {', '.join(f'{k} = {v['label']} (decile {v['dec']}, wealth GBP {v['wealth']:,.0f}, line {v['line_label']}, liquid share of the line {v['liq_share']})' for k, v in HH.items())}.", '']
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))
