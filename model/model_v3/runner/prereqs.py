"""
prereqs.py -- what a lever needs from the run, checked before the walk (531c, moved from runner.py)
Layer L3.9: the waterfall's `attach` and context.py's error. A new lever adds its check here.
"""

from model_v3.core import waterfall as wf
from model_v3.runner.context import RunnerError


def fund(ctx, kw, step):
    """The fund arguments `kw` (fund_switches.kw) with the levers' parts attached; raises where a lever's prerequisite is missing. `step` is the stepped walk's state (None: off)."""
    if ctx.promise and 'repl' not in kw:
        raise RunnerError('promise_cover > 0 gates the replacement rule: it needs --fund waterfall with the replacement')
    if ctx.promise:
        kw['repl'] = {**kw['repl'], 'cover': ctx.promise['cover'], 'ahead': ctx.promise.get('k', 1)}
    if (ctx.order or {}).get('council') is not None and 'repl' not in kw:
        raise RunnerError('council_control gates the replacement rule: it needs --fund waterfall with the replacement')
    if ctx.funits and ('waterfall' not in kw or 'repl' not in kw or not step):
        raise RunnerError('fund_units needs --fund waterfall with the replacement, council_stepping on and a controlled threshold or rate control')
    if (ctx.runit or ctx.lbound or ctx.lless or ctx.rsize or ctx.paydown) and 'waterfall' not in kw:
        raise RunnerError('reserve_unit_gdp, l_bound, l_target_less, return_size_effect and debt_paydown_share need --fund waterfall')
    if ctx.fcap and ('waterfall' not in kw or ctx.fcap['use'] != 'rebate' and 'repl' not in kw):
        raise RunnerError('fund_cap needs --fund waterfall, and cap_release replace and replace_safe need the replacement too')
    if ctx.fcap and ctx.fcap.get('gap') and 'repl' not in kw:
        raise RunnerError('fund_cap_gap reads the council\'s replaced revenue D: it needs --fund waterfall with the replacement')
    if ctx.fflow and ('waterfall' not in kw or 'repl' not in kw):
        raise RunnerError('flow_cap needs --fund waterfall with the replacement')
    if ctx.arch and ('waterfall' not in kw or ('gate' in ctx.arch and 'repl' not in kw)):
        raise RunnerError('ringfence and repay_* need --fund waterfall, sustain_gate the replacement too')
    kw = wf.attach(kw, ctx.regime)
    if ctx.funits:                                                             # 507c
        kw = {**kw, 'waterfall': {**kw['waterfall'], 'units': ctx.funits}}
    return kw


def household(ctx, tap, full):
    """The levers that need the household arm: `tap` is None under the legacy arm; `full` takes the receipts from revenue.run_lines."""
    if (ctx.settle or {}).get('refund_units') and not tap:
        raise RunnerError('refund_form units needs the household arm')
    if ctx.declare and not tap:
        raise RunnerError('declaration needs the household arm')
    if ctx.window and tap is None:
        raise RunnerError('assessment_window needs the household arm: the legacy arm takes its receipts from line_flows')
    if ctx.eros and not (tap or full or ctx.promise):
        raise RunnerError('effect_erosion_pct and effect_migration_pct need the household arm')
