"""
fund_switches.py -- the fund and replacement switches of a run (model v3, brief 216c)
=====================================================================================
Layer 3.55: reads the register rows through `ctx.reg` and the pack's receipts through `core.pack`; `runner.core_run` passes what `kw` returns to `revenue.revenue`. Wiring only: no rule here.
`ctx.fund` is None (every switch off: `kw` is empty and a run is byte for byte what it was) or {'mode': 'off' | 'capped' | 'waterfall', 'replacement': bool, 'rows': {id: 'low' | 'central' | 'high' | number}}.
Modes: `capped` is 207c's fund (rows I-D8d to I-D8j), `waterfall` is 213c's (those rows, I-D8l, I-D8m running cost `o` (219c, central 20 basis points) and I-D8n `cap`); `replacement` (208c, rows
I-D8o to I-D8t, needs `waterfall`) is a setting, not a row: no register row says it is on. Every row is read at its central value unless `rows` names a point or a number. The stress target `s_b` (I-D8g) is read only
when `rows` names it. The household run passes `led=None` to the waterfall (214c ruling, revenue.py): the state's class returns are replaced by the fund's asset return, an approximation, stated in `label`.
"""
from model_v3.core import council_policy as cpo
from model_v3.core import pack as pk
from model_v3.core import threshold as ths

MODES = ('off', 'capped', 'waterfall')
SWITCHES = ('waterfall', 'replacement', 'wealth_link')
SHORT_DEFAULT = 1.46   # 497c: the lever file's `short_reserve_return`; at this value, not set for the run, it is the default, which steps aside where it cannot apply


def setting(mode='off', replacement=(), rows=None):
    """The `ctx.fund` value for a mode (None when everything is off); ValueError for a mode or a combination the rules do not allow. `replacement` is the tuple of the phase-two taxes' receipts lines (named by the
    caller: the lever file has no key for them, and a tax name is never written in model code, R11); empty means the rule is off."""
    if mode not in MODES:
        raise ValueError(f'fund mode must be one of {MODES}, not {mode!r}')
    if replacement and mode != 'waterfall':
        raise ValueError('the replacement rule needs the waterfall fund (--fund waterfall): it is that fund\'s step 7')
    return None if mode == 'off' and not replacement else dict(mode=mode, replacement=tuple(replacement), rows=dict(rows or {}))


def val(ctx, i):
    p = ctx.fund['rows'].get(i, 'central')
    return float(p) if isinstance(p, (int, float)) else float(getattr(ctx.reg[i], p))


def design(ctx):
    """207c's design from the rows; `s_b` only when named in `rows`."""
    d = dict(a=f'A{int(val(ctx, "I-D8d"))}', w=int(val(ctx, 'I-D8e')), s=val(ctx, 'I-D8f'), l=val(ctx, 'I-D8h'), q=int(val(ctx, 'I-D8i')), delta=val(ctx, 'I-D8j'))
    return {**d, 's_b': val(ctx, 'I-D8g')} if 'I-D8g' in ctx.fund['rows'] else d


def order(levers):   # 276c: the lever file's retirement order; None for 'parallel', the rule's default, so such a run and its record are as before
    if levers['retirement_order'] == 'parallel' and (levers.get('retirement_pace', 'pounds') != 'pounds' or levers.get('pace_carry', 'off') != 'off'): raise ValueError('retirement_pace and pace_carry act only under retirement_order ascending: under parallel they would be ignored')
    d = {} if levers['retirement_order'] == 'parallel' else dict(order=levers['retirement_order'], pace=levers['retirement_pace'], **({'carry': levers['pace_carry']} if levers.get('pace_carry', 'off') != 'off' else {}))   # 312c: the key only when not off, so an off run and its record are as before
    if levers.get('council_control', 'off') != 'off':   # 364c: the proactive council's settings (the key only when on); replacement.council_check validates them
        d['council'] = dict(levers['council_control'])
    elif (levers.get('threshold_path') or {}).get('path') == 'controlled' or levers.get('rate_control', 'off') != 'off':   # 386c: the threshold control reads the runway: a watching control reads it and leaves the pace as it is
        d['council'] = dict(watch=True)
    pol = cpo.setting(levers)
    if pol:                                                                      # 481c: the priority rule, with the instruments the run has (the key only when on)
        rc, th = ths.rate_setting(levers), levers.get('threshold_path') or {}
        rc = ths.rate_control({**rc, 'm_lo': pol['rate_floor']}) if rc else None
        th = ths.control(th) if th.get('path') == 'controlled' else None
        d['policy'] = dict(pol, rate=(rc['steps'], ths.rate_start(rc)) if rc else None, thr=None if not th else (th['steps'], ths.start_level(th), th['up']) if th['years'] is None else (th['years'], 0, th['slow'] < 1, (th['slow'], th['fast'])), levy=levers.get('levy_top_up', 'off') != 'off')
    if levers.get('retired_share', 'off') != 'off':   # 443c: the cap on phi for the taxes after the first six (the key only when set)
        d['retired_share'] = levers['retired_share']
    return d or None


def short_return(levers, user=False):   # 495c: the lever `short_reserve_return`: None for 'off'; a real rate in percent a year S earns flat, or {"floor": rate}, S earns the lower of the drawn return and the rate
    v = levers.get('short_reserve_return', 'off')
    if v == 'off':
        return None
    floor = isinstance(v, dict) and set(v) == {'floor'}
    x = v['floor'] if floor else v
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not -20.0 <= x <= 20.0:
        raise ValueError(f'short_reserve_return is off, a percent a year from -20 to 20, or {{"floor": percent}}: {v!r}')
    return dict(rate=x / 100.0, floor=floor, **({'default': True} if v == SHORT_DEFAULT and not user else {}))   # 497c


def cost(levers):   # 304c: the lever file's running-cost rule; None for 'own', the rule's default, so such a run and its record are as before
    if levers.get('fund_cost', 'own') == 'own':
        return None
    g = dict(share=levers['gov_cost_share'], years=levers['gov_cost_years'], floor=levers['gov_cost_floor'], cooperates=levers['gov_cooperates'])
    if levers['fund_cost'] != 'government' or not all(isinstance(g[k], (int, float)) and not isinstance(g[k], bool) and (0 <= g[k] <= 1 or k == 'years') for k in ('share', 'floor', 'years')) or g['years'] < 0 or g['years'] != int(g['years']) or not isinstance(g['cooperates'], bool):
        raise ValueError(f'fund_cost is own or government; gov_cost_share and gov_cost_floor lie in [0, 1], gov_cost_years is a whole number from 0, gov_cooperates is true or false: {g}')
    return dict(g, years=int(g['years']))


def repl(ctx):
    """208c's settings from the rows: the phase-two taxes' council multiplier `m` (I-D8p) and their base receipts (percent of GDP, the pack's receipts table); `n` is the waterfall's."""
    bases = {k: pk.lookup(ctx.pack, 'receipts', line=k)[0]['pct_gdp'] for k in ctx.fund['replacement']}
    return dict(x=val(ctx, 'I-D8o'), p=val(ctx, 'I-D8q'), theta=val(ctx, 'I-D8r'), extra=f'E{int(val(ctx, "I-D8s"))}', phase=('sequential', 'simultaneous')[int(val(ctx, 'I-D8t')) - 1],
                m={k: val(ctx, 'I-D8p') for k in ctx.fund['replacement']}, bases=bases, **(ctx.order or {}))


def kw(ctx, share=0.0):
    """The keyword arguments `revenue.revenue` takes for this run: empty when off."""
    f = ctx.fund
    if f is None or f['mode'] == 'off':
        return {}
    if f['mode'] == 'capped':
        if getattr(ctx, 'shift', None) is not None:
            raise ValueError('fund_return_shift needs the waterfall fund (--fund waterfall)')
        if getattr(ctx, 'sret', None) and not ctx.sret.get('default'):
            raise ValueError('short_reserve_return needs the waterfall fund (--fund waterfall)')
        return dict(design=design(ctx))
    w = {
        **design(ctx),                                                                    # one setting a line, sorted by key (407c): a lever adds its line at its own place
        **({'arch': ctx.arch} if getattr(ctx, 'arch', None) else {}),
        **({'flow_cap': ctx.fflow} if getattr(ctx, 'fflow', None) else {}),
        **({'fund_cap': ctx.fcap} if getattr(ctx, 'fcap', None) else {}),
        **({'gov': ctx.gov} if getattr(ctx, 'gov', None) else {}),
        **({'l_bound': ctx.lbound} if getattr(ctx, 'lbound', None) else {}),
        **({'l_less': ctx.lless} if getattr(ctx, 'lless', None) else {}),
        'n': val(ctx, 'I-D8l'),
        'o': val(ctx, 'I-D8m'),
        **({'paydown': ctx.paydown} if getattr(ctx, 'paydown', None) else {}),
        **({'reserve_gdp': ctx.runit} if getattr(ctx, 'runit', None) else {}),
        **({'return_shift': ctx.shift} if getattr(ctx, 'shift', None) is not None else {}),
        **({'return_size': {**ctx.rsize, **({'r0': val(ctx, 'I-D1a') / 100.0} if 'z' in ctx.rsize else {})}} if getattr(ctx, 'rsize', None) else {}),
        **({'s_return': ctx.sret} if getattr(ctx, 'sret', None) and not (share > 0 and ctx.sret.get('default')) else {}),   # 497c: no default beside a safe mix
    }
    return dict(waterfall=w if f['replacement'] else {**w, 'cap': bool(val(ctx, 'I-D8n'))}, **(dict(repl=repl(ctx)) if f['replacement'] else {}))   # with the rule the extra-cut case sets `cap` (revenue.py)


def switches(ctx):
    """The run's `run.switches` (name -> bool), or None when no switch is on (a run with every switch off writes no field)."""
    f, arm = ctx.fund, ctx.arm
    s = dict(waterfall=bool(f and f['mode'] == 'waterfall'), replacement=bool(f and f['replacement']), wealth_link=not isinstance(arm, str) and bool(arm.get('retired_tax_wealth')))
    return s if any(s.values()) else None


def label(ctx, household):
    """What the run record says about these switches (None when off): never a central case; the household run's approximation and the no-refund case are stated."""
    f = ctx.fund
    if f is None:
        return None
    out = dict(mode=f['mode'], replacement=f['replacement'], rows={k: v for k, v in f['rows'].items()}, central=False, running_cost_bp=val(ctx, 'I-D8m') if f['mode'] == 'waterfall' else None, **({'fund_cap': ctx.fcap} if getattr(ctx, 'fcap', None) else {}), **({'flow_cap': ctx.fflow} if getattr(ctx, 'fflow', None) else {}), **({'reserve_unit_gdp': ctx.runit} if getattr(ctx, 'runit', None) else {}), **({'l_bound': ctx.lbound} if getattr(ctx, 'lbound', None) else {}), **({'l_target_less': ctx.lless} if getattr(ctx, 'lless', None) else {}), **({'return_size': ctx.rsize} if getattr(ctx, 'rsize', None) else {}), **({'fund_return_shift': ctx.shift} if getattr(ctx, 'shift', None) is not None else {}))
    if getattr(ctx, 'sret', None):
        why = ctx.sret.get('default') and ('the capped fund' if f['mode'] == 'capped' else 'safe_share above 0' if ctx.centre['I-D14f'] > 0 else None)
        out['short_reserve_return'] = dict(ctx.sret, **({'applied': False, 'why': why} if why else {}))   # 497c: the record says where the default does not apply
    if f['mode'] == 'waterfall' and getattr(ctx, 'gov', None):
        out['fund_cost'] = dict(ctx.gov, rule='government')
    if f['replacement'] and ctx.order:
        out['retirement_order'] = dict(ctx.order)
    if f['replacement'] and val(ctx, 'I-D8s') == 1 and (not (ctx.order or {}).get('council') or (ctx.order['council'] or {}).get('watch')):
        out['limit_case'] = 'extra-cut case E1 (all surplus) is a limit case, not a central one (author, 2026-12-01)'
    if household and f['mode'] == 'waterfall':
        out['household'] = ('the waterfall reads the cash lines tax and refund; the state\'s class returns are replaced by the fund\'s asset return (approximate); under fixed class gains the household run has no refund at any '
                            'point, so the fund never pays one and S is never drawn: every such result is labelled "no refunds"; refunds appear only with per-path market returns (paths on)')
    return out
