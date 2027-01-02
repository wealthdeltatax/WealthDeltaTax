"""508c S2: the new design rerun. ANALYSIS ONLY, no model change. Three arms on current main (control, new-area, new-endpoint) on 488c's cells; 489c's tail size on the union of the worst six scenarios of each new arm; on the two centrals,
behaviour extremes, one lever at a time, tau_0 5.5%, declaration cells (auction_fall on: a worst case, the auction picks at random; area and end-point) and two levy cells. Cells are 488c's, loaded through 505c's module; only the levers below differ.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/508c-new-design/run.py --block core|central|tails|time --groups N --group K --workers 2 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import csv
import importlib.util
import json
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
           refund_form='units', refund_unit_share=0.5, refund_start='low', refund_cap_shares='lower', fund_units=LOAN, unit_holders=HOLD,
           lien_refunds_routes='on', units_in_base='on')                            # 534c, folded in (author, 2026-12-30)
# 566c: 508c ran when every lever's default was its first value. levers.json has since switched them, so the old design is named lever by lever (as 560c does).
DEFAULTS = {k: v for k, v in json.loads((HERE.parents[1] / 'model' / 'model_v3' / 'levers.json').read_text()).items() if not k.endswith('_note')}
OLD = dict(route_d_timing='annual', route_d_resets='death', death_waiver='none', settlement_floor='off', lien_refunds='off', lien_refunds_routes='off', estate_refund='off', refund_form='today',
           refund_start='entry', refund_cap_shares='received', lien_falls_pension='off', lien_rate_fund='off')
ARMS = {'control': ('endpoint', dict(OLD)), 'area': ('area', NEW), 'endpoint': ('endpoint', NEW)}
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
    'refunds-today': (dict(refund_form='today', refund_start='entry', refund_cap_shares='received', refund_unit_share=0.5), ('fund_units', 'unit_holders'), {}), 'cap-received': (dict(refund_cap_shares='received'), (), {}), 'units-off': ({}, ('fund_units', 'unit_holders'), {}),
    'tau0-5p5': ({}, (), dict(sched=dict(tau_0=0.055))),
    **{f'decl{a:g}-h{h}'.replace('.', 'p'): (dict(route_d_auctions='on', auction_fall='on', declaration=dict(alpha=[a], share=[1.0])), (), dict(lam_d=h / 100)) for a in (0.5, 1.0, 2.0) for h in (5, 20)},
    'levy-coupled': ({}, (), dict(couple=True)), 'levy-quarter': ({}, (), dict(quarter=True)),
}
assert len(ONE) - 1 == 28, len(ONE)
DECL = tuple(n for n in ONE if n.startswith('decl'))
TIME_CELLS = ('decl2-h20', 'decl1-h5', 'central', 'levy-coupled', 'levy-quarter')
ENGINE_LEVERS, ENGINE_SETUP, ENGINE_WORK = E.design_levers, E.setup, E.work


def one(c, arm, name, seeds):
    lever, drop, other = ONE[name]
    rule, base = ARMS[arm]
    lv = {**base, **lever}
    for k in drop:
        lv.pop(k)
    s = c['cell'].split('|')[1]
    tag = arm if name == 'central' else name + ('@endpoint' if arm == 'endpoint' else '')       # the end-point declaration cells beside the area ones
    out = dict(c, cell=f'{tag}|{c["cell"].split("|")[0]}|{s}', seeds=list(seeds), rule=rule, arm508=arm, one=name, new=lv, **{k: v for k, v in other.items() if k != 'sched'})
    if 'sched' in other:
        out['sched'] = other['sched']
    if 'declaration' in lv:
        out['block'] = False
    return out


def core_cells():
    return [one(c, arm, 'central', E.SEEDS) for arm in ARMS for c in C.cells()]


def central_cells():
    have = {c['cell']: c for c in C.cells()}
    return ([one(have[f'{S.T.POLICY}|{s}'], 'area', n, E.SEEDS) for s in S.CENTRALS for n in ONE if n != 'central']
            + [one(have[f'{S.T.POLICY}|{s}'], 'endpoint', n, E.SEEDS) for s in S.CENTRALS for n in DECL])


def chosen():
    """The union of the six worst scenarios of the recommended policy in each new arm's core rows, 489c's order (538c's ruling, 508c S3.4): the area arm's six, then any the end-point arm adds."""
    by = {}
    for r in csv.DictReader(open(HERE / 'rows-core.csv')):
        arm, p, s = r['cell'].split('|')
        if arm != 'control' and p == S.T.POLICY:
            by.setdefault((arm, s), []).append(r)
    assert len(by) == 2 * len(C.SCENARIOS) and all(len(v) == 3 for v in by.values())
    key = lambda arm: lambda s: tuple(sum(float(r[k]) for r in by[arm, s]) / len(by[arm, s]) for k in S.T.ORDER)
    six = [s for arm in ('area', 'endpoint') for s in sorted([s for a, s in by if a == arm], key=key(arm), reverse=True)[:6]]
    return list(dict.fromkeys(six))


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


SEEN = {}                                                                             # what run 10's job row and the block extraction return and the engine drops; read in `work`
BREACH, SEV, PER, RUNWAY = 0.01, (5.0, 10.0, 20.0), (10, 50, 100), (30.0, 20.0, 10.0, 5.0)     # 385c's: a shortfall over 0.01% of GDP; severity (% of GDP); years in breach; runway from year 50 (years)
SEV_NAMES, PER_NAMES = ('S1_under5', 'S2_5to10', 'S3_10to20', 'S4_20plus'), ('P1_1to9', 'P2_10to49', 'P3_50to99', 'P4_100plus')
RUN_NAMES = ('R0_30plus', 'R1_20to30', 'R2_10to20', 'R3_5to10', 'R4_under5')


def settle_of(lv):
    """566c: the book keywords a cell with the levers `lv` runs under: the cell's levers over levers.json, so a value set back to a lever's first value counts."""
    from model_v3.runner import switches as sw
    return sw.settlement({**DEFAULTS, **lv})


def changes(ctx, lv):
    """The context fields a cell with the levers `lv` replaces (none when it names no route_d_timing). The context's settlement is rebuilt, never merged onto."""
    from model_v3.core import declare as dc, units as un
    if not lv.get('route_d_timing'):
        return {}
    return dict(settle=settle_of(lv), funits=un.setting(lv) if lv.get('refund_form') == 'units' else None, declare=dc.setting(lv))


def check_cells(cells):
    """Refuses (566c) a one-lever area cell that runs under the same settings as the area arm's central case. Forced lien is a settlement key, so it counts."""
    from model_v3.core import units as un
    effect = lambda c: (settle_of(c['new']), un.setting({**DEFAULTS, **c['new']}), c.get('sched'), c.get('lam_d'), c.get('couple'), c.get('quarter'), c['new'].get('route_b_payment'))
    central = effect(dict(new=ARMS['area'][1]))
    same = sorted({c['one'] for c in cells if c['arm508'] == 'area' and c['one'] != 'central' and effect(c) == central})
    if same:
        raise SystemExit(f'508c: these cells run as the central case: {same}')


def setup(*a, **k):
    R = ENGINE_SETUP(*a, **k)
    run_job, extract = R.run_job, R.hl.extract

    def keep_job(j):
        SEEN['job'] = run_job(j)
        return SEEN['job']

    def keep_extract(*x, **y):
        SEEN['extract'] = extract(*x, **y)
        return SEEN['extract']
    R.run_job, R.hl.extract = keep_job, keep_extract
    watch_kernel()
    import json
    from model_v3.core import levy as lvm
    from model_v3.runner import runner as rn
    assert json.load(open('model/model_v3/levers.json'))['debt_real_rate_pct'] == LOAN['loan_rate_pct']
    inner, env_of, net, got_lv = R.hl.cs.ct.core, rn.env_of, lvm.net, lambda: E.ENV['NOW']['lv'] or {}

    def core(ctx, *x, **y):
        lv = got_lv()
        more = changes(ctx, lv)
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


# 534c's two figures and 550c's unpaid Route D balance: read by wrapping the kernel, nothing walked differently. A line's figure is GBP m an adult, so GBP bn is it times the line's thousands of adults; every death phase walks the whole population, so phases are summed and divided by their number.
REC = {'now': None}
FLOWS = ('corr_up', 'corr_tax', 'corr_down', 'unpaid_D')                              # bn: basis an auction raises; the tax assessed on that rise (before the floor write-off and caps); basis it lowers with no refund; Route D bills the units could not cover


def watch_kernel():
    import numpy as np
    from model_v3.core import kernel as K, revenue as rv
    if getattr(K, 'c508', False):
        return
    K.c508 = True
    walk, declare, assess = rv.run_lines, K.declare, K.assess

    def add(book, key, x):
        rec = REC['now']
        if rec is None:
            return
        P, T = rec['P'], rec['T']
        v = (np.broadcast_to(x, book.n).reshape(-1, P, len(rec['adults_k'])) * rec['adults_k']).sum(axis=(0, 2))
        if np.any(v):
            rec.setdefault(key, np.zeros((T, P)))[int(book.t) - 1] += v / rec['phases']

    def run_lines(base, rate_fn, g, *a, **k):
        REC['now'] = rec = dict(T=np.shape(g)[0], P=np.shape(g)[1], adults_k=np.asarray(base.adults_k, float), phases=k.get('n_phase', 6))
        out = walk(base, rate_fn, g, *a, **k)
        (out[0] if isinstance(out, tuple) else out)['c508'] = rec                      # filled as the stepped walk goes
        return out

    def declared(book, alpha_C, alpha_D, lam_D=0.0, reset_D=False):
        book.c508_up = None
        if book.auctions and book.d_timing == 'reset' and 'D' in book.R:
            x = book.R['D']                                                            # the correction as `declare` makes it, after the year's reset
            bp = np.where(K._reset_mask(book, x), K._arr(alpha_D, book.n) * x['V'], x['bp'])
            up = lam_D * np.maximum(x['V'] - bp, 0.0)
            fall = lam_D * np.maximum(bp + up - x['V'], 0.0) if book.auction_fall else 0.0 * up
            book.c508_up = x['f'] * up
            add(book, 'corr_up', book.c508_up)
            add(book, 'corr_down', x['f'] * fall)
        return declare(book, alpha_C, alpha_D, lam_D, reset_D)

    def assessed(book, rate_fn, idx, Wn=None, Wp=None):
        fl = assess(book, rate_fn, idx, Wn, Wp)
        up = getattr(book, 'c508_up', None)
        if up is not None:                                                             # the first assessment after the auction carries the rise
            book.c508_up = None
            tax = lambda w, d: K.area_tax(rate_fn, idx, w, w - d) if getattr(rate_fn, 'area', None) is not None else np.asarray(rate_fn(w / idx), float) * d
            add(book, 'corr_tax', tax(fl.W_new, fl.delta) - tax(fl.W_new - up, fl.delta - up))
        return fl

    def unpaid(fn):
        def run(book, *a, **k):
            was = book.unpaid_D
            fl = fn(book, *a, **k)
            add(book, 'unpaid_D', book.unpaid_D - was)
            return fl
        return run
    rv.run_lines, K.declare, K.assess = run_lines, declared, assessed
    K.settle_D, K.settle_forced = unpaid(K.settle_D), unpaid(K.settle_forced)


def chart_columns(c, raw):
    """524c's missing columns, read from the finished walk: 385c's definitions for the line chart, 442c's for the 3D explorer. Nothing is walked again and no existing number is touched."""
    import numpy as np
    R, got, (row10, _) = E.ENV['R'], E.ENV['got'], SEEN['job']
    res = SEEN.get('extract')
    if res is None:                                                                  # the declaration cells skip the engine's block extraction: run it here, the same short form
        held = raw.thr
        object.__setattr__(raw, 'thr', held if held and 'k' in held else None)
        try:
            res = R.hl.extract(dict(got['c'], thr=E.ENV['NOW']['ctx'].thr), raw, got['hk'], got['ctx0'], got['th2'], full=False)
        finally:
            object.__setattr__(raw, 'thr', held)
    r, f, hk = raw.r, raw.r['fund'], got['hk']
    gdp = np.asarray(r['gdp'], float)
    T, P = gdp.shape
    g = lambda k: np.asarray(f[k], float)
    pc = lambda m: 100.0 * float(np.mean(m))
    med = lambda v: float(np.median(v)) if v.size else float('nan')
    short = 100.0 * g('unmet') / gdp
    br = short > BREACH
    ever, years, gap = br.any(axis=0), br.sum(axis=0), short.max(axis=0)
    first = np.where(ever, br.argmax(axis=0) + 1, 0)
    out = dict(breach_by_year_100_pct=pc(ever & (first <= 100)), still_in_breach_at_horizon_pct=pc(br[-1]))
    out.update({f'sev_{n}_pct': pc((np.digitize(gap, SEV) == k) & ever) for k, n in enumerate(SEV_NAMES)})
    out.update({f'per_{n}_pct': pc((np.digitize(years, PER) == k) & ever) for k, n in enumerate(PER_NAMES)})
    rw = np.asarray(res['times']['minrw50'], float)
    hi = (np.inf,) + RUNWAY
    out.update({f'run_{n}_pct': pc((rw >= lo) & (rw < h)) for n, lo, h in zip(RUN_NAMES, RUNWAY + (-np.inf,), hi)})
    maj = np.asarray(res['series']['maj50'], float) >= 0.5
    out.update(maj50_first_year_median=med((maj.argmax(axis=0) + 1)[maj.any(axis=0)]), maj50_never_pct=pc(~maj.any(axis=0)))
    six, nine = (np.asarray(R.AR.summary_functions()['times'](hk.time(1.0, names), R.H), float) for names in (list(hk.names)[:6], None))
    done = lambda t: np.isfinite(t) & (t > 0) & (t <= T)
    out.update(six_median=med(six[done(six)]), six_never_pct=pc(~done(six)))
    # 442c's flags: no unpaid refund, no government draw, combined funding (p1) met in every window that fits, and the success filter
    out.update(unpaid_refund_paths_pct=float(row10['unpaid_refund_paths_pct']), backstop_paths_pct=float(row10['backstop_paths_pct']))
    T1 = (np.asarray(r['M1a'], float) + np.asarray(r['M1b'], float)) / 100.0 * gdp - g('cost_paid') - g('gov_repaid')
    D, Fo, rr = g('D'), np.vstack([np.zeros((1, P)), g('stock')[:-1]]), g('rr')
    gg = gdp / np.vstack([gdp[:1], gdp[:-1]]) - 1.0
    gg[0] = gg[1]
    ok = np.ones(P, bool)
    for lo, hi_ in R.WINDOWS:
        if hi_ > T:
            continue
        w = slice(lo - 1, hi_)
        okw = T1[w].sum(axis=0) + np.maximum(rr[w].mean(axis=0) - gg[w].mean(axis=0), 0.0) * Fo[w].sum(axis=0) >= D[w].sum(axis=0)
        out[f'combined_funding_met_pct_w{lo}_{hi_}'] = pc(okw)
        assert abs(out[f'combined_funding_met_pct_w{lo}_{hi_}'] - row10[f'cf_p1_ok_pct_w{lo}_{hi_}']) < 1e-9, 'combined funding disagrees with run 10'
        ok &= okw
    out['kept_by_success_filter_pct'] = pc(done(nine) & ok & ~(g('unpaid') > 1e-9).any(axis=0))
    return out


def work(item):
    SEEN.clear()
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
        rec = run['c508']
        for k in FLOWS:
            v = rec.get(k, np.zeros((rec['T'], rec['P'])))
            row.update({f'{k}_bn': round(float(v.sum(axis=0).mean()), 4), f'{k}_bn_y1_30': round(float(v[:30].sum(axis=0).mean()), 4)})
        row['unpaid_D_bn_y31_100'] = round(float(rec['unpaid_D'][30:100].sum(axis=0).mean()), 4) if 'unpaid_D' in rec else 0.0
        row['auction_case'] = 'worst case: auction_fall on' if c['new'].get('auction_fall') == 'on' else '-'
        # the author, 2026-12-30: a fund out of units or out of cash is a management failure
        fail = (np.asarray(f['unpaid']) > 1e-9).any(axis=0)
        if ledger:
            fail = fail | (f['units_out_year'] > 0) | f['units_no_price'].any(axis=0) | (f['units_redeem_deferred'] > 1e-9).any(axis=0)
        row['management_failure_paths_pct'] = round(float(100 * fail.mean()), 3)
        row.update(chart_columns(c, raw))
        return i, row, ser, None
    except Exception as e:
        import traceback
        return i, None, [], f'{item[1]["cell"]} seed {item[1]["seed"]} 508c: {type(e).__name__}: {e}\n{traceback.format_exc()[-2000:]}'


E.design_levers, E.setup, E.work = design_levers, setup, work
_own = lambda unit, text: ('float64', 'chart', unit, text)
E.OWN.update(breach_by_year_100_pct=_own('% of paths', 'paths with a shortfall over 0.01% of GDP in any of years 1 to 100'), still_in_breach_at_horizon_pct=_own('% of paths', 'paths short over 0.01% of GDP in the last year'),
             **{f'sev_{n}_pct': _own('% of paths', 'paths that breach, by largest annual shortfall (% of GDP)') for n in SEV_NAMES}, **{f'per_{n}_pct': _own('% of paths', 'paths that breach, by years in breach') for n in PER_NAMES},
             **{f'run_{n}_pct': _own('% of paths', 'all paths, by lowest runway from year 50 (years); with the unit ledger L includes the part unit holders own') for n in RUN_NAMES},
             maj50_first_year_median=_own('year', 'first year at least half of households are ahead by half the old bill; median over paths that get there'), maj50_never_pct=_own('% of paths', 'paths where that year never comes'),
             six_median=_own('year', 'year six taxes are replaced, median over paths that finish'), six_never_pct=_own('% of paths', 'paths where six are never replaced'),
             unpaid_refund_paths_pct=_own('% of paths', 'paths with an unpaid refund in any year'), backstop_paths_pct=_own('% of paths', 'paths with a government draw in any year'),
             kept_by_success_filter_pct=_own('% of paths', "442c's filter: nine replaced, combined funding met in every window, no unpaid refund"),
             **{f'combined_funding_met_pct_w{lo}_{hi}': _own('% of paths', 'combined funding (p1) met over the window') for lo, hi in ((1, 20), (21, 50), (51, 100), (101, 200), (201, 300))})
# 566c: these hold 100 x issued / GDP summed over years, not GDP-years; without an entry 488c's meta() reads 'years' off the name. The names stay, as the stored rows have them.
E.OWN.update(unit_issued_gdpyears_p50=_own('% GDP, summed over years', 'units issued, percent of GDP summed over all years; median over paths'),
             unit_issued_gdpyears_y1_30_p50=_own('% GDP, summed over years', 'units issued, percent of GDP summed over years 1 to 30; median over paths'))
E.OWN.update(management_failure_paths_pct=_own('% of paths', 'paths where the state runs out of fund units or the fund out of cash (no price, a redemption deferred, a refund unpaid) in any year'))
_text = dict(corr_up='basis raised by corrective auctions', corr_tax='tax assessed on that rise (before the floor write-off and caps)', corr_down='basis lowered by corrective auctions, nothing refunded',
             unpaid_D='Route D bills the units held could not cover')
E.OWN.update({f'{k}_bn{w}': _own('bn', f'{_text[k]}; mean over paths, {t}') for k in FLOWS for w, t in (('', 'all years'), ('_y1_30', 'years 1 to 30'))})
E.OWN.update(unpaid_D_bn_y31_100=_own('bn', 'Route D bills the units held could not cover; mean over paths, years 31 to 100'))
E.KEYS.update(auction_case=('str', 'key', '-', 'the declaration cells are a worst case: the corrective auction picks at random'), arm508=('str', 'key', '-', '508c arm'), variant=('str', 'key', '-', '508c central variant'), reserve_s=('str', 'key', '-', 'short reserve multiple as the run record states it'))

if __name__ == '__main__':
    C.M.selftest()
    sys.path.insert(0, str(HERE.parents[1] / 'model'))
    block = sys.argv[sys.argv.index('--block') + 1]
    a = E.args_parser().parse_args([x for n, x in enumerate(sys.argv[1:], 1) if x != '--block' and sys.argv[n - 1] != '--block'])
    cells = {'core': core_cells, 'central': central_cells, 'tails': tail_cells, 'time': time_cells}[block]()
    assert len({c['cell'] for c in cells}) == len(cells)
    check_cells(cells)
    if block == 'tails':
        print('508c tail scenarios:', ' '.join(chosen()), flush=True)
    E.main('508c', cells, a, lambda j: 870.0 if j['new'] else 141.0)
