"""254c: does reinvesting the yield (247c) double count what saving already retains? ANALYSIS ONLY, nothing under `model/` changes; no tax (the pre-tax household account at the scenario's mean returns).
Reads the household hook's own state (the lines' balances, income, saving ratio, accrual, class gains) from one 20-path run, then rolls every line 30 years through `household_step` (convention A, T = 0) with the 247c extra gain s x y on net
financial and pension (y = 4.26115%), and writes: terms.csv (the term table, year 1, billions), trace.csv (a median payer D8, D10a and all lines, years 1, 10, 20, 30, s 0 and 100), overlap.csv (the overlap at s 0, 50, 85, 100, years 1, 10, 30),
split.csv (passive gain against saving, as run in 247c and with the yield booked as saving, per s), ons.csv (the 2024 national-account cross-check). Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/254c-double-count/trace.py"""
import sys, csv, importlib.util
sys.argv = ['trace.py']
sys.path.insert(0, 'model')
from model_v3 import numerics  # noqa: F401
import numpy as np


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


sw = _load('sw', 'results/217c-screening/sweep.py')
from model_v3.runner import runner as R, arm as AB
from model_v3.core import household as hh
from dataclasses import replace  # noqa: F401

OUT = 'results/254c-double-count'
S_LIST, YEARS, LINES = (0, 50, 85, 100), (1, 10, 20, 30), ('D8', 'D10a')
cap = {}
_b = AB.build


def _rec(*a, **k):
    ar = _b(*a, **k)
    cap['ar'], cap['base'] = ar, a[3]
    return ar


def state():
    """The household hook's state as a run builds it (line_state after the register-read scenario values), and the regime yield."""
    ctx, th, gr, gd = sw.setup('household', 20)
    AB.build = _rec
    from model_v3.runner import fund_switches as fs
    R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, {'I-D8o': 0.05, 'I-D8l': 3.0, 'I-D8s': 0, 'I-D8q': 0.75, 'I-D8m': 20.0})), th, sw.SPEC, gr, gd, full=True)
    AB.build = _b
    h = cap['ar'].make()
    return h, cap['base'], float(ctx.arm['inputs']['yreg']['mid'])


def roll(h, y, s_pct, T=30):
    """Every line, T years, no tax: per year the closing balances by class and the terms of the change (per line, millions of pounds per adult). Convention A through the arm's own `_year`."""
    st, gn, gr, s = h.st, h.gn, h.gr, s_pct / 100.0
    gain = {**gn, 'net_financial': gn['net_financial'] + s * y, 'pension': gn['pension'] + s * y}
    K = 1e-6                                                                             # the account's 1e-9 absolute check sits below float rounding on the richest line (23,000 million a head): the same account in millions of millions a head (rescaled only for that check)
    q = {**{k: np.asarray(v, float).copy() * K for k, v in st['pos'].items()}, 'debt': np.zeros(len(st['income']))}
    rows = []
    for t in range(T):
        inc = st['income'] * (1.0 + gr) ** t * K
        rets = AB.returns(q, gain)
        q1, a = h._year(q, inc, st['sav'], st['acc'], rets)
        u = 1.0 / K
        rows.append(dict(open={k: v * u for k, v in q.items()}, inc=inc * u, sav=st['sav'] * inc * u, acc=st['acc'] * inc * u, dNW=a['dNW'] * u, S=a['S'] * u, CG=a['CG'] * u,
                         gain_by={k: rets[k] * q[k] * u for k in rets}, yield_earned=y * (q['net_financial'] + q['pension']) * u, reinv=s * y * (q['net_financial'] + q['pension']) * u))
        q = q1
    return rows


def ons(year='2024'):
    d = {}
    for f in ('ons_household_flows_annual.csv', 'ons_ukea_household_annual.csv'):
        for r in csv.DictReader(open(f'data/uk-wealth-tables/097r/{f}')):
            if r['period'] == year:
                d[(r['series_id'], r['sign_convention'])] = float(r['value'])
    g = lambda k, c: d[(k, c)]
    return dict(B6g=g('RPHA', 'resources/received'), D8=g('RNMB', 'pension-entitlement-adjustment'), interest_D41=g('HAXV', 'resources/received'), dividends_D42=g('HAXW', 'resources/received'),
                pension_inv_income_KZK9=g('KZK9', 'resource_positive'), policyholder_inv_income_KZK8=g('KZK8', 'resource_positive'), saving_ratio_pct=g('DG5H', 'ratio'))


def main():
    h, base, y = state()
    st, ad = h.st, np.asarray(base.adults_k, float)
    labels = list(base.labels)
    bn = lambda v: float((ad * np.asarray(v, float)).sum())                              # millions per adult x thousand adults = billions
    O = ons()
    prop_share = (O['interest_D41'] + O['dividends_D42']) / O['B6g']                  # the share of gross household income that is interest and dividends (the yield the saving ratio can act on)
    gdp0 = float(sw.setup.__globals__['R'].__dict__.get('x', 0)) or 2211.48          # GDP in billions at the start (arm context), only to print % of GDP
    # 1. term table, year 1, s 0 and 100 (billions; % of GDP in the CSV)
    terms = []
    for s in (0, 100):
        r = roll(h, y, s, 1)[0]
        tot = lambda k: bn(r['gain_by'][k])
        add = lambda n, v, w, note: terms.append(dict(s_pct=s, term=n, billions=round(v, 2), pct_gdp=round(100 * v / gdp0, 3), where=w, note=note))
        for k in ('property', 'net_financial', 'physical', 'pension'):
            add(f'holding gain, {k}', tot(k), f'class {k}, the scenario gain ' + ('(I-D1o)' if k == 'property' else '(r - y for net financial and pension, plus s x y)' if k in ('net_financial', 'pension') else '(I-D1j)'), 'in CG')
        add('saving from income (non-pension)', bn(r['sav']), 'sav x income, to net financial (the sink)', 'in S; income is B.6g scaled, so it holds interest and dividends')
        add('pension accrual', bn(r['acc']), 'acc x income, to pension (I-D1k, D.8 over B.6g)', 'in S; D.8 is retained fund income plus net contributions')
        add('yield earned on net financial and pension', bn(r['yield_earned']), 'y x balance (4.26115%)', 'not a term of the account at s 0: consumed')
        add('yield reinvested (247c)', s / 100 * bn(r['yield_earned']), 'added to the holding gain of net financial and pension', 'in CG at s > 0')
        add('change in net wealth (pre-tax)', bn(r['dNW']), 'S + CG', '')
    with open(f'{OUT}/terms.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(terms[0])); w.writeheader(); w.writerows(terms)
    # 2. trace of a median payer (D8), D10a and all lines, s 0 and 100
    tr = []
    for s in (0, 100):
        rows = roll(h, y, s, 30)
        for ln in LINES + ('all',):
            i = None if ln == 'all' else labels.index(ln)
            f = (lambda v: bn(v)) if i is None else (lambda v, i=i: float(np.asarray(v)[i]))
            for t in YEARS:
                r = rows[t - 1]
                w0 = sum(f(r['open'][k]) for k in ('property', 'net_financial', 'physical', 'pension'))
                gains = {k: f(r['gain_by'][k]) for k in ('property', 'net_financial', 'physical', 'pension')}
                reinv = f(r['reinv']) if s else 0.0
                cg = sum(gains.values())
                tr.append(dict(s_pct=s, line=ln, year=t, opening_wealth=round(w0, 5), holding_gain_ex_reinvest=round(cg - reinv, 5), reinvested_yield=round(reinv, 5), saving_nonpension=round(f(r['sav']), 5),
                               pension_accrual=round(f(r['acc']), 5), dNW=round(f(r['dNW']), 5), passive_share_of_dNW=round(cg / f(r['dNW']), 3), yield_earned=round(f(r['yield_earned']), 5),
                               saving_over_yield_earned=round((f(r['sav']) + f(r['acc'])) / f(r['yield_earned']), 3)))
    with open(f'{OUT}/trace.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(tr[0])); w.writeheader(); w.writerows(tr)
    # 3. the overlap: the part of s x y the saving rule already retains, line by line (a line cannot retain more yield than it earns)
    ov = []
    for s in S_LIST:
        rows = roll(h, y, s, 30)
        for t in (1, 10, 30):
            r = rows[t - 1]
            for case, nf_share in (('low: saving is yield in proportion to its share of income', prop_share), ('high: all non-pension saving is yield', 1.0)):
                Rnf, Rpen = r['sav'] * nf_share, r['acc']                          # the yield the saving rule retains by line (year-t flows), at most the line's yield on the class
                Ynf, Ypen = y * np.maximum(r['open']['net_financial'], 0), y * r['open']['pension']
                if s == 0:
                    ovv, flow = float('nan'), 0.0
                else:
                    ovf = bn(np.minimum(Rnf, s / 100 * Ynf)) + bn(np.minimum(Rpen, s / 100 * Ypen))          # reinvested yield that saving already retains
                    flow = s / 100 * (bn(Ynf) + bn(Ypen))
                    ovv = ovf / flow
                rho = (bn(np.minimum(Rnf, Ynf)) + bn(np.minimum(Rpen, Ypen))) / (bn(Ynf) + bn(Ypen))       # share of the whole yield the saving rule already retains
                ov.append(dict(s_pct=s, year=t, case=case, yield_earned_bn=round(bn(Ynf) + bn(Ypen), 2), retained_by_saving_bn=round(bn(np.minimum(Rnf, Ynf)) + bn(np.minimum(Rpen, Ypen)), 2), share_of_whole_yield_retained=round(rho, 4),
                               reinvested_bn=round(flow, 2), overlap_share_of_s_y=None if s == 0 else round(ovv, 4), net_new_reinvestment_bn=None if s == 0 else round(flow - ovf, 2),
                               overlap_pension_share=None if s == 0 else round(bn(np.minimum(Rpen, s / 100 * Ypen)) / max(s / 100 * bn(Ypen), 1e-12), 4), overlap_nonpension_share=None if s == 0 else round(bn(np.minimum(Rnf, s / 100 * Ynf)) / max(s / 100 * bn(Ynf), 1e-12), 4)))
    with open(f'{OUT}/overlap.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(ov[0])); w.writeheader(); w.writerows(ov)
    # 4. passive against saving: share of the year's change in net wealth, years 1 to 10 and 21 to 30, all lines; as run in 247c (the reinvested yield in the gain) and booked as saving (convention A)
    sp = []
    for s in range(0, 101, 10):
        rows = roll(h, y, s, 30)
        for lab, a, b in (('years 1-10', 0, 10), ('years 21-30', 20, 30)):
            cg = sum(bn(sum(r['gain_by'].values())) for r in rows[a:b]); re = sum(bn(r['reinv']) for r in rows[a:b]); sv = sum(bn(r['sav']) + bn(r['acc']) for r in rows[a:b])
            sp.append(dict(s_pct=s, window=lab, passive_share_as_run=round(cg / (cg + sv), 3), saving_share_as_run=round(sv / (cg + sv), 3), passive_share_yield_as_saving=round((cg - re) / (cg + sv), 3), saving_share_yield_as_saving=round((sv + re) / (cg + sv), 3)))
    with open(f'{OUT}/split.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(sp[0])); w.writeheader(); w.writerows(sp)
    # 5. the national accounts, 2024 (millions of pounds), against the arm's year 1
    r1 = roll(h, y, 0, 1)[0]
    o = dict(O, share_interest_dividends_of_B6g=round(prop_share, 4), arm_income_bn=round(bn(r1['inc']), 1), arm_pension_accrual_bn=round(bn(r1['acc']), 1), arm_nonpension_saving_bn=round(bn(r1['sav']), 1),
             arm_pension_yield_bn=round(y * bn(st['pos']['pension']), 1), arm_netfinancial_yield_bn=round(y * bn(st['pos']['net_financial']), 1), accrual_over_pension_yield_in_arm=round(bn(r1['acc']) / (y * bn(st['pos']['pension'])), 4),
             KZK9_over_arm_pension_yield=round(O['pension_inv_income_KZK9'] / 1000 / (y * bn(st['pos']['pension'])), 4), D8_over_KZK9=round(O['D8'] / O['pension_inv_income_KZK9'], 4))
    with open(f'{OUT}/ons.csv', 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['item', 'value']); w.writerows(o.items())
    print('done; prop share', round(prop_share, 4), '; arm accrual / arm pension yield', o['accrual_over_pension_yield_in_arm'])


main()
