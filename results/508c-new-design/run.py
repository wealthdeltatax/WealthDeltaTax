"""508c S2: the new design rerun. ANALYSIS ONLY, no model change. Three arms on current main (control, new-area, new-endpoint) on 488c's cells; 489c's tail size on the six worst new-area scenarios; on the two centrals,
behaviour extremes, one lever at a time, tau_0 5.5%, declaration cells and two levy cells. Cells are 488c's, loaded through 505c's module; only the levers below differ.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/508c-new-design/run.py --block core|central|tails|time --groups N --group K --workers 1 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import csv
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s505', HERE.parent / '505c-area-rule' / 'run.py')
S = importlib.util.module_from_spec(spec)
sys.modules['s505'] = S
spec.loader.exec_module(S)
C, E = S.C, S.E

LOAN = dict(loan_gdp=5, loan_years=20, loan_rate_pct=1.75)                          # rate: debt_real_rate_pct (checked in setup)
HOLD = dict(bill_share=0.5, vesting_years=5, redeem_share=0.5, crash_share=0.5, crash_return_pct=-10)
NEW = dict(route_d_timing='reset', route_d_resets='soft5', death_waiver='any', settlement_floor='on', lien_refunds='on', estate_refund='on',
           refund_form='units', refund_unit_share=0.5, refund_start='low', refund_cap_shares='lower', fund_units=LOAN, unit_holders=HOLD)
TODAY = ('refund_form', 'refund_unit_share', 'refund_start', 'refund_cap_shares', 'fund_units', 'unit_holders')
ARMS = {'control': ('endpoint', {}), 'area': ('area', NEW), 'endpoint': ('endpoint', NEW)}
hold = lambda **k: dict(unit_holders=dict(HOLD, **k))
# central one-offs on new-area: name: (lever changes, levers dropped, other)
ONE = {
    'central': ({}, (), {}),
    # behaviour extremes
    'resets-death': (dict(route_d_resets='death'), (), {}), 'resets-fall': (dict(route_d_resets='fall'), (), {}), 'routeB-lien': (dict(route_b_payment='lien'), (), {}),
    'share0': (dict(refund_unit_share=0.0), (), {}), 'share1': (dict(refund_unit_share=1.0), (), {}), 'bills0': (hold(bill_share=0.0), (), {}), 'bills1': (hold(bill_share=1.0), (), {}),
    'vest0': (hold(vesting_years=0), (), {}), 'vest10': (hold(vesting_years=10), (), {}), 'redeem-none': (hold(redeem_share=0.0, crash_share=0.0), (), {}),
    'redeem-all': (hold(redeem_share=1.0, crash_share=1.0), (), {}), 'redeem-rush': (hold(redeem_share=0.1, crash_share=1.0), (), {}), 'forced-lien': (dict(forced_reset_lien='on'), (), {}),
    # one lever at a time
    'd-annual': (dict(route_d_timing='annual'), (), {}), 'waiver-none': (dict(death_waiver='none'), (), {}), 'floor-off': (dict(settlement_floor='off'), (), {}),
    'refunds-today': ({}, TODAY, {}), 'cap-received': (dict(refund_cap_shares='received'), (), {}), 'units-off': ({}, ('fund_units', 'unit_holders'), {}),
    'tau0-5p5': ({}, (), dict(sched=dict(tau_0=0.055))),
    **{f'decl{a:g}-h{h}'.replace('.', 'p'): (dict(route_d_auctions='on', declaration=dict(alpha=[a], share=[1.0])), (), dict(lam_d=h / 100)) for a in (0.5, 1.0, 2.0) for h in (5, 20)},
    'levy-coupled': ({}, (), dict(couple=True)), 'levy-quarter': ({}, (), dict(quarter=True)),
}
assert len(ONE) - 1 == 28, len(ONE)
TIME_CELLS = ('decl2-h20', 'decl1-h5', 'central', 'levy-coupled', 'levy-quarter')
ENGINE_LEVERS, ENGINE_SETUP, ENGINE_WORK = E.design_levers, E.setup, E.work


def one(c, arm, name, seeds):
    lever, drop, other = ONE[name]
    rule, base = ARMS[arm]
    lv = {**base, **lever}
    for k in drop:
        lv.pop(k)
    s = c['cell'].split('|')[1]
    out = dict(c, cell=f'{arm if name == "central" else name}|{c["cell"].split("|")[0]}|{s}', seeds=list(seeds), rule=rule, arm508=arm, one=name, new=lv, **{k: v for k, v in other.items() if k != 'sched'})
    if 'sched' in other:
        out['sched'] = other['sched']
    if 'declaration' in lv:
        out['block'] = False
    return out


def core_cells():
    return [one(c, arm, 'central', E.SEEDS) for arm in ARMS for c in C.cells()]


def central_cells():
    have = {c['cell']: c for c in C.cells()}
    return [one(have[f'{S.T.POLICY}|{s}'], 'area', n, E.SEEDS) for s in S.CENTRALS for n in ONE if n != 'central']


def chosen():
    """The six worst scenarios of the recommended policy in the new-area core rows, 489c's order."""
    by = {}
    for r in csv.DictReader(open(HERE / 'rows-core.csv')):
        arm, p, s = r['cell'].split('|')
        if arm == 'area' and p == S.T.POLICY:
            by.setdefault(s, []).append(r)
    assert len(by) == len(C.SCENARIOS) and all(len(v) == 3 for v in by.values())
    key = lambda s: tuple(sum(float(r[k]) for r in by[s]) / len(by[s]) for k in S.T.ORDER)
    return sorted(by, key=key, reverse=True)[:6]


def tail_cells():
    have = {c['cell']: c for c in C.cells()}
    return [one(have[f'{S.T.POLICY}|{s}'], arm, 'central', S.T.NEW_SEEDS) for arm in ('area', 'endpoint') for s in chosen()]


def time_cells():
    have = {c['cell']: c for c in C.cells()}
    c = have[f'{S.T.POLICY}|{S.CENTRALS[0]}']
    return [one(c, 'area', n, E.SEEDS[:1]) for n in TIME_CELLS] + [one(c, 'control', 'central', E.SEEDS[:1])]


def design_levers(c):
    lv = ENGINE_LEVERS(c)                                                            # 505c's: sets assessment_rule, window base, `_sched`
    lv.update(c['new'])
    if c.get('lam_d') is not None:
        lv['_lam_d'] = c['lam_d']
    if c.get('couple'):
        lv['_couple'] = True
    if c.get('quarter'):
        lv['_quarter'] = True
    return lv


def setup(*a, **k):
    R = ENGINE_SETUP(*a, **k)
    import json
    from model_v3.core import declare as dc, levy as lvm, units as un
    from model_v3.runner import runner as rn, switches as sw
    assert json.load(open('model/model_v3/levers.json'))['debt_real_rate_pct'] == LOAN['loan_rate_pct']
    inner, env_of, net, got_lv = R.hl.cs.ct.core, rn.env_of, lvm.net, lambda: E.ENV['NOW']['lv'] or {}

    def core(ctx, *x, **y):
        lv = got_lv()
        more = dict(settle={**(ctx.settle or {}), **(sw.settlement(lv) or {})} or None, funits=un.setting(lv) if lv.get('refund_form') == 'units' else None, declare=dc.setting(lv)) if lv.get('route_d_timing') else {}
        if lv.get('_couple'):
            assert isinstance(ctx.levy, dict), ctx.levy
            more['levy'] = {**{q: v for q, v in ctx.levy.items() if q != 'phase_years'}, 'couple': ('corporation_tax', 'business_rates')}
        return inner(replace(ctx, **more) if more else ctx, *x, **y)

    def env(*x, **kw):
        o = env_of(*x, **kw)
        if got_lv().get('_lam_d') is not None:
            o.lam.update(lam_D=got_lv()['_lam_d'])
        return o

    def levy_net(cfg, theta, g, gdp_g):
        if got_lv().get('_quarter'):
            assert cfg and cfg.get('kind') == 'tranche', cfg
            theta = {**theta, 'I-D7g': theta['I-D7g'] / 4.0}                            # tau_f and with it tau_h a quarter; the council's top-up steps and ceiling unchanged
        return net(cfg, theta, g, gdp_g)
    R.hl.cs.ct.core, rn.env_of, lvm.net = core, env, levy_net
    return R


def work(item):
    i, row, ser, err = ENGINE_WORK(item)
    if err:
        return i, row, ser, err
    try:
        import numpy as np
        c, raw = item[1], E.ENV['got']['raw']
        run, r, f = raw.run, raw.r, raw.r['fund']
        gdp = np.asarray(r['gdp'], float)
        T = len(gdp)
        pct = lambda x: 100.0 * np.asarray(x, float)[:T] / gdp
        ledger = 'units_value' in f
        assert ledger == ('fund_units' in c['new']), 'the cell has the wrong ledger'
        row.update(arm508=c['arm508'], variant=c['one'], reserve_s=str(E.ENV['got']['c']['fund']['s']), receipts_pct_gdp_y1_30=round(float(np.mean(np.asarray(r['M1a'], float)[:30])), 5),
                   levy_pct_gdp_y1_30=round(float(np.mean(np.asarray(r['M1b'], float)[:30])), 5))
        if 'floor_wo' in run:
            row['floor_written_off_bn_p50'] = round(float(np.median(run['floor_wo'].sum(axis=0))), 3)
        if 'unit_issued' in run:
            # unit refunds issued, for the sales at (1 - d) of 509r: a holder who sells gets (1 - d) of this; the fund's books do not change
            iss = pct(run['unit_issued'])
            row.update(unit_issued_gdpyears_p50=round(float(np.median(iss.sum(axis=0))), 4), unit_issued_gdpyears_y1_30_p50=round(float(np.median(iss[:30].sum(axis=0))), 4),
                       unit_issued_bn_p50=round(float(np.median(run['unit_issued'].sum(axis=0))), 3), cash_refund_bn_p50=round(float(np.median(-run['refund'].sum(axis=0))), 3))
            for s in ser:
                y = s['year']
                s.update(unit_issued_pct_gdp_mean=round(float(iss[y - 1].mean()), 5), cash_refund_pct_gdp_mean=round(float(-pct(run['refund'])[y - 1].mean()), 5))
        if ledger:
            n = f['units_outside']
            peak = n.max(axis=0)
            row.update(state_share_low_p50=round(float(1 - np.median(peak)), 4), state_share_low_p95=round(float(1 - np.percentile(peak, 95)), 4), paths_out_of_units_pct=round(float(100 * (f['units_out_year'] > 0).mean()), 3),
                       paths_no_price_pct=round(float(100 * f['units_no_price'].any(axis=0).mean()), 3), paths_deferred_pct=round(float(100 * (f['units_redeem_deferred'] > 1e-9).any(axis=0).mean()), 3))
        if 'death_paid' in run:                                                      # declaration: one type a cell; the lines at or above the threshold at the start, by wealth and over death phases and paths
            base = raw.base
            pay = base.wealth >= base.w_min
            w = base.weights[pay]
            for key, a in (('decl_paid_to_death', run['death_paid']), ('decl_wealth_at_death', run['death_wealth'])):
                x = np.nanmean(a[0][:, :, pay], axis=(0, 1))
                row[key] = round(float((x * w).sum() / w.sum()), 6)
        return i, row, ser, None
    except Exception as e:
        import traceback
        return i, None, [], f'{item[1]["cell"]} seed {item[1]["seed"]} 508c: {type(e).__name__}: {e}\n{traceback.format_exc()[-2000:]}'


E.design_levers, E.setup, E.work = design_levers, setup, work
E.KEYS.update(arm508=('str', 'key', '-', '508c arm'), variant=('str', 'key', '-', '508c central variant'), reserve_s=('str', 'key', '-', 'short reserve multiple as the run record states it'))

if __name__ == '__main__':
    C.M.selftest()
    block = sys.argv[sys.argv.index('--block') + 1]
    a = E.args_parser().parse_args([x for n, x in enumerate(sys.argv[1:], 1) if x != '--block' and sys.argv[n - 1] != '--block'])
    cells = {'core': core_cells, 'central': central_cells, 'tails': tail_cells, 'time': time_cells}[block]()
    assert len({c['cell'] for c in cells}) == len(cells)
    if block == 'tails':
        print('508c tail scenarios:', ' '.join(chosen()), flush=True)
    E.main('508c', cells, a, lambda j: 870.0 if j['new'] else 141.0)
