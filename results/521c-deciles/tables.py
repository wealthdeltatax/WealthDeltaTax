"""521c: the decile tables from run.py's out/dec/ files. Writes out/tables.md, out/deciles_period.csv and out/deciles_year.csv. No model run.
  python -I results/521c-deciles/tables.py out"""
import csv
import importlib.util
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('h434', HERE.parent / '434c-ldw-household' / 'run.py')
H = importlib.util.module_from_spec(spec)
spec.loader.exec_module(H)                                                            # 434c's joint weights (independent, and the ONS 15140 table)

PERIODS = ('years 1 to 10', 'years 11 to 30', 'years 31 to 100', 'after retirement')
DECILES = [f'D{i}' for i in range(1, 11)]
# the two incidence cases (an assumption, not a measurement): (relief of the retired taxes, who bears the levy)
CASES = {'A': ('etb', 'owners'), 'B': ('prop', 'passed on')}
YEARS = (1, 5, 10, 11, 20, 30, 31, 50, 75, 100, 150, 200, 300)


def load(out):
    """{(arm, situation): the seeds' files pooled on the path axis}."""
    runs = {}
    for f in sorted(Path(out, 'dec').glob('*.npz')):
        cell, seed = f.stem.rsplit('_', 1)
        arm, _, scen = cell.split('_', 2)
        runs.setdefault((arm, scen.split('-')[1]), []).append(dict(np.load(f)))
    assert runs, 'no files in dec/'
    return runs


def groups(labels):
    """The wealth decile (0 to 9) of each line: D10a, D10b and the Rich List tiers are D10."""
    return np.array([9 if x.startswith(('D10', 'RL')) else int(x[1:]) - 1 for x in (str(v) for v in labels)])


def levy_cells(d, levy, how):
    """(10, L, P) the levy a household bears, pounds a year: `owners` in proportion to its wealth line's wealth, `passed on` by income decile as corporation tax is."""
    L, P = len(d['labels']), levy.shape[-1]
    hh = d['households_k'] / d['households_k'].sum()
    if how == 'owners':
        w = d['wealth'] * d['adults_k'] / d['households_k']
        return np.broadcast_to((w / (w * hh).sum())[None, :, None] * levy[None, None, :], (10, L, P))
    return np.broadcast_to((10.0 * d['corporation_tax_shares'])[:, None, None] * levy[None, None, :], (10, L, P))


def wq(x, w, q):
    o = np.argsort(x)
    c = np.cumsum(w[o])
    return float(x[o][min(np.searchsorted(c, q * c[-1]), len(x) - 1)])


def med(x):
    x = x[~np.isnan(x)]
    return float(np.median(x)) if x.size else float('nan')


def period_rows(seeds, arm, sit):
    d = seeds[0]
    cat = {k: np.concatenate([s[k] for s in seeds], axis=-1) for k in d if k.endswith('_period') or k == 'retired_year'}
    hh = d['households_k'] / d['households_k'].sum()
    J = dict(ons=H.joint_table(hh), independent=H.joint_independent(hh))              # (10 income, L)
    g = groups(d['labels'])
    rows = []
    for n, period in enumerate(PERIODS):
        net, death, wo, xnew, accr = (cat[f'{k}_period'][n] for k in ('net', 'death', 'wo', 'xnew', 'accr'))      # (L, P)
        paid = net + xnew + accr - wo                                                # collected or still owed
        levy = cat['levy_period'][n]
        ok = ~np.isnan(levy)
        if not ok.any():
            continue
        paid, death, wo, xnew, levy = paid[:, ok], death[:, ok], wo[:, ok], xnew[:, ok], levy[ok]
        P = int(ok.sum())
        base = dict(arm=arm, situation=sit, period=period, paths_pct=round(100 * float(ok.mean()), 1))
        sav = dict(etb=cat['sav_etb_period'][n][:, ok], prop=cat['sav_prop_period'][n][:, ok])
        pos = {c: sav[r][:, None, :] - paid[None] - levy_cells(d, levy, who) for c, (r, who) in CASES.items()}
        pos['no levy'] = sav['etb'][:, None, :] - paid[None]
        for by in ('wealth', 'income'):
            for i, name in enumerate(DECILES):
                for joint, table in J.items():
                    w = table * (g == i)[None, :] if by == 'wealth' else table * (np.arange(10) == i)[:, None]
                    w = w / w.sum()                                                   # (10, L), this decile's households
                    mean = lambda x: med(np.einsum('dl,dlp->p', w, np.broadcast_to(x, (10,) + x.shape[-2:])))
                    r = dict(base, by=by, decile=name, joint=joint, paid=mean(paid), paid_at_death=mean(death), written_off=mean(wo), carried_as_lien=mean(xnew), relief=mean(sav['etb'][:, None, :]), relief_proportional=mean(sav['prop'][:, None, :]))
                    ww = np.repeat(w[..., None], P, axis=2).ravel() / P
                    for c, x in pos.items():
                        key = c.replace(' ', '_')
                        r[f'position_{key}'] = mean(x)
                        r[f'ahead_pct_{key}'] = round(100 * float(ww[x.ravel() > 0].sum()), 1)
                        r[f'position_p10_{key}'], r[f'position_p90_{key}'] = wq(x.ravel(), ww, 0.1), wq(x.ravel(), ww, 0.9)
                    rows.append(r)
    return rows


def year_rows(seeds, arm, sit):
    """Mean over paths, by year: by wealth decile the tax side, by income decile the relief."""
    d = seeds[0]
    avg = {k: np.mean([s[k] for s in seeds], axis=0) for k in d if k.endswith('_year') and k != 'retired_year'}
    g, hh = groups(d['labels']), d['households_k']
    rows = []
    for t in range(avg['net_year'].shape[0]):
        for i, name in enumerate(DECILES):
            m = g == i
            line = lambda k: float((avg[f'{k}_year'][t][m] * hh[m]).sum() / hh[m].sum())
            rows.append(dict(arm=arm, situation=sit, year=t + 1, decile=name, tax_by_wealth_decile=line('net') + line('xnew') + line('accr') - line('wo'), at_death=line('death'), written_off=line('wo'),
                             relief_by_income_decile=float(avg['sav_etb_year'][t][i]), relief_proportional=float(avg['sav_prop_year'][t][i]), levy_all_households=float(avg['levy_year'][t])))
    return rows


def save(path, rows):
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows([{k: round(v, 2) if isinstance(v, float) else v for k, v in r.items()} for r in rows])


def markdown(rows, years, runs):
    gbp = lambda v: f'{v:,.0f}'
    out = ['# 521c: tax paid and relieved by decile', '',
           'Pounds a household a year, base-year money, median over paths of the decile mean. Tax paid: assessed net of refunds, including tax carried as a lien and its interest, less liens written off (so collected or still owed). Relief: the share of each of the nine taxes retired that year times the decile\'s pounds of it.',
           'Position: relief less tax paid less the levy borne. Case A: relief by the published decile shares, levy borne by owners in proportion to wealth. Case B: relief in proportion to income, levy passed on as corporation tax is. Both are assumptions.',
           'Wealth and income are joined by the ONS 15140 table (deciles_period.csv has independence too). Ahead: share of the decile\'s households and paths with a position above zero; p10 to p90 is the spread inside the decile (other decile and paths; the model has one household a wealth line).',
           'Not covered: defined-benefit pensions, annuities and the State Pension.', '']
    for (arm, sit), seeds in sorted(runs.items()):
        ret = np.concatenate([s['retired_year'] for s in seeds])
        out += [f'## {arm}, situation {sit}', '', f'All nine retired on {100 * (ret > 0).mean():.1f}% of paths; median year {np.median(ret[ret > 0]) if (ret > 0).any() else float("nan"):.0f}.', '']
        for by in ('wealth', 'income'):
            for period in PERIODS:
                sel = [r for r in rows if (r['arm'], r['situation'], r['period'], r['by'], r['joint']) == (arm, sit, period, by, 'ons')]
                if not sel:
                    continue
                out += [f'### By {by} decile, {period} ({sel[0]["paths_pct"]}% of paths)', '',
                        '| decile | tax paid | of which at death | written off | relief | position A | ahead A % | p10 to p90 A | position B | ahead B % | position, no levy |', '|' + '---|' * 11]
                out += [f"| {r['decile']} | {gbp(r['paid'])} | {gbp(r['paid_at_death'])} | {gbp(r['written_off'])} | {gbp(r['relief'])} | {gbp(r['position_A'])} | {r['ahead_pct_A']} | "
                        f"{gbp(r['position_p10_A'])} to {gbp(r['position_p90_A'])} | {gbp(r['position_B'])} | {r['ahead_pct_B']} | {gbp(r['position_no_levy'])} |" for r in sel]
                out.append('')
        sel = [r for r in years if (r['arm'], r['situation']) == (arm, sit) and r['year'] in YEARS]
        out += ['### Year by year (mean over paths; all years in deciles_year.csv)', '', '| year | ' + ' | '.join(f'{x} tax / relief' for x in ('D1', 'D5', 'D9', 'D10')) + ' |', '|' + '---|' * 5]
        for y in sorted({r['year'] for r in sel}):
            c = {r['decile']: r for r in sel if r['year'] == y}
            out.append(f'| {y} | ' + ' | '.join(f"{gbp(c[x]['tax_by_wealth_decile'])} / {gbp(c[x]['relief_by_income_decile'])}" for x in ('D1', 'D5', 'D9', 'D10')) + ' |')
        out.append('')
    return '\n'.join(out) + '\n'


def main(out):
    runs = load(out)
    rows = [r for (arm, sit), seeds in sorted(runs.items()) for r in period_rows(seeds, arm, sit)]
    years = [r for (arm, sit), seeds in sorted(runs.items()) for r in year_rows(seeds, arm, sit)]
    save(Path(out, 'deciles_period.csv'), rows)
    save(Path(out, 'deciles_year.csv'), years)
    Path(out, 'tables.md').write_text(markdown(rows, years, runs))


if __name__ == '__main__':
    main(sys.argv[1])
