"""507c, the acceptance comparison: all refunds in units and never redeemed against cash refunds, one seed, the first 60 years, line by line (mean over paths of the 60-year sum, % of that year's GDP). Cash is `today` (no units, no loan), `share0` and `share1` the units rule with A and B refunds
in cash and in units (fund_units, 5% loan, every A and B refund in units, `refund_start entry` as for cash). ANALYSIS ONLY.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/507c-fund-units/compare.py  (writes compare.md)"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('r507', HERE / 'run.py')
D = importlib.util.module_from_spec(spec)
sys.modules['r507'] = D
spec.loader.exec_module(D)
E = D.E
D.FORMS['cash'] = dict(lien_refunds='on')
D.FORMS['share1'] = dict(D.FORMS['share1'], refund_start='entry')           # the cash rule's start, so only the form differs
D.FORMS['share0'] = dict(D.FORMS['share1'], refund_unit_share=0.0)     # the units rule's cap and floor, A and B paid in cash
NAMES = ('cash', 'share0', 'share1')
DIR = Path('/tmp/cmp507-lines')            # the worker may be a child process: its lines come back as files
inner = E.work


def work(item):
    out = inner(item)
    assert not out[3], out[3]
    import numpy as np
    raw = E.ENV['got']['raw']
    run, f, gdp = raw.run, raw.r['fund'], np.asarray(raw.r['gdp'], float)
    T = len(gdp)
    tot = lambda x: float(np.mean(sum(100.0 * np.asarray(x, float)[t] / gdp[t] for t in range(T))))
    zero = np.zeros_like(np.asarray(run['tax'], float))
    lines = {'Tax paid in money': run['tax'], 'Refunds paid in cash (negative)': run['refund'], 'Units passed to holders': run.get('unit_issued', zero), 'Units paid back as tax': run.get('unit_paid', zero),
             'Price growth of the outside claim': f.get('units_growth', zero), 'Government loan payments': np.repeat(np.asarray(f.get('loan_cost', zero[:, 0]))[:, None], zero.shape[1], 1), 'Money receipts net of refunds (M1a)': None, 'Relief net of tax (M1)': None}
    vals = {k: tot(x) for k, x in lines.items() if x is not None}
    vals['Money receipts net of refunds (M1a)'] = float(np.mean(np.sum(raw.r['M1a'], axis=0)))
    vals['Relief net of tax (M1)'] = float(np.mean(np.sum(raw.r['M1'], axis=0)))
    vals['Death and heir flows (the rest of M1a)'] = vals['Money receipts net of refunds (M1a)'] - vals['Tax paid in money'] - vals['Refunds paid in cash (negative)']
    vals['Fund side of relief (M1 less M1a)'] = vals['Relief net of tax (M1)'] - vals['Money receipts net of refunds (M1a)']
    vals['Fund S + L, end of year 60 (% of GDP)'] = float(np.mean(100.0 * (f['S'][-1]) / gdp[-1]))
    vals['Of it, claimed by outside holders'] = float(np.mean(100.0 * f['units_value'][-1] / gdp[-1])) if 'units_value' in f else 0.0
    DIR.mkdir(exist_ok=True)
    (DIR / f"{item[1]['refunds']}.json").write_text(json.dumps(vals))
    return out


E.work = work

if __name__ == '__main__':
    E.design_levers, E.setup = D.design_levers, D.setup
    base = {c['cell']: c for c in D.cells()}['base|W0-a-r4.74-l1']
    cells = [dict(base, cell=f'{n}|W0-a-r4.74-l1', refunds=n, seeds=[E.SEEDS[0]]) for n in NAMES]
    D.C.M.selftest()
    E.main('507c', cells, E.args_parser().parse_args(['--horizon', '60', '--workers', '1', '--fresh', '--out', '/tmp/cmp507']), lambda j: 160.0)
    got = {n: json.loads((DIR / f'{n}.json').read_text()) for n in NAMES}
    out = ['# 507c: unit refunds against cash refunds', '', 'W0-a-r4.74-l1, one seed of 1,000 paths, years 1-60; mean over paths of the sum of yearly % of GDP (the fund rows are levels). From `compare.py`.',
           '`today`: cash refunds under the present rule. `units rule, A and B cash` and `all units` share 499c\'s cap, floor, start and the ledger, so the last column is the form alone (C and D refunds are units in both).', '',
           '| line | today | units rule, A and B cash | all units | form alone |', '|---|---|---|---|---|']
    out += [f"| {k} | {got['cash'][k]:.2f} | {got['share0'][k]:.2f} | {got['share1'][k]:.2f} | {got['share1'][k] - got['share0'][k]:+.2f} |" for k in got['cash']]
    (HERE / 'compare.md').write_text('\n'.join(out) + '\n')
