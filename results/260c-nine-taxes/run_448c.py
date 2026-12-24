"""448c: the nine taxes one by one and the corporation-tax incidence range (design.md). ANALYSIS ONLY: nothing under model/ changes.

The incidence enters only the relief, and the relief is not read by the funding side (443c), so every case is a post-processing of the same council walks of 444c: per (situation, seed, rho) one walk (the bill by line, PHI by tax, per path); the cases
change tax k's pounds by household type (income decile x wealth line); the coalitions of retired taxes (2^7: IHT and CGT have no household incidence) give leave-one-out and the exact Shapley value of the adults' block share.
Reuses 444c's `results/443c-beneficiary-envelope/run.py` (`council_walk`, `inc_by_tax`) and `support` (`bill_series`).

  NPY_DISABLE_CPU_FEATURES=X86_V4 PYTHONPATH=model python -I results/260c-nine-taxes/run_448c.py --workers N --out DIR      (the run)
  ... --dry     one seed, 20 paths, the whole post-processing, timed, and the checks
  ... --smoke   alias of --dry with one situation
Run from the repo root. Every assumption is listed in assumptions.md (A1 to A24): none is a result.
"""
import argparse
import csv
import gzip
import importlib.util
import itertools
import json
import math
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'model'))
os.chdir(ROOT)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


BE = _load('be_run', ROOT / 'results' / '443c-beneficiary-envelope' / 'run.py')            # 444c's driver module (its own import of the 434c driver is `BE.W`)
W = BE.W
SEEDS = (20261118, 20261125, 20261201)
SITS = ('a', 'b')
RHOS = (0.4, 1.0)
XF = 34.0
YEARS = (10, 30, 60, 100)                                         # the years read; 30 and 100 are the brief's
CUTS = (0.0, 1000.0, 2500.0)                                      # materiality, pounds an adult a year (the brief's)
YLAB = tuple(str(y) for y in YEARS) + ('ss',)                     # 'ss': the retired-part steady state (Q7)
ORDER = ('iht', 'stamp_duties', 'cgt', 'business_rates', 'council_tax', 'corporation_tax', 'income_tax', 'nics', 'vat')
IX = {n: i for i, n in enumerate(ORDER)}
TAXES = tuple(IX[n] for n in ('stamp_duties', 'business_rates', 'council_tax', 'corporation_tax', 'income_tax', 'nics', 'vat'))      # the seven with a household incidence
SIX = tuple(IX[n] for n in ('iht', 'stamp_duties', 'cgt', 'business_rates', 'council_tax', 'corporation_tax'))
THREE = tuple(IX[n] for n in ('income_tax', 'nics', 'vat'))
CORP = IX['corporation_tax']
N7 = len(TAXES)
FULL = (1 << N7) - 1
CORP_BIT = TAXES.index(CORP)

# the corporation-tax cases: shares of the pool by leg (L workers, K capital, C consumers, summing to one) and f, the UK-household share of the capital leg. `kind` fallback = the model's gross-income allocation (case A).
CASES = {'A': dict(kind='fallback', label='fallback: gross income (model convention)'),
         'B': dict(L=0.0, K=1.0, C=0.0, f=1.0, label='capital-heavy: all to owners of capital, wealth lines (proxy)'),
         'B_f0.7': dict(L=0.0, K=1.0, C=0.0, f=0.7, label='capital-heavy, UK-household share of the capital leg 0.7 (E)'),
         'B_f0.4': dict(L=0.0, K=1.0, C=0.0, f=0.4, label='capital-heavy, UK-household share of the capital leg 0.4 (E)'),
         'C': dict(L=1.0, K=0.0, C=0.0, f=1.0, label='labour-heavy: all to workers, employee-NICs shape (proxy)'),
         "C'": dict(L=0.0, K=0.0, C=1.0, f=1.0, label='consumer-heavy: all to consumers, VAT shape (proxy)')}
for _l in (0.3, 0.5, 0.7):
    for _n, _kc in (('allK', (1.0, 0.0)), ('half', (0.5, 0.5)), ('allC', (0.0, 1.0))):
        CASES[f'D_L{_l:g}_{_n}'] = dict(L=_l, K=round((1 - _l) * _kc[0], 6), C=round((1 - _l) * _kc[1], 6), f=1.0, label=f'mixed: workers {_l:g}, remainder {_n} (judgement)')
CASES['D_ADMshort'] = dict(L=0.637, K=0.1815, C=0.1815, f=1.0, label='mixed: workers 0.637 (direct channel, short run, nine-country panel), remainder half and half (judgement)')
CASES['D_ADMlong'] = dict(L=0.493, K=0.2535, C=0.2535, f=1.0, label='mixed: workers 0.493 (direct channel, long run, nine-country panel), remainder half and half (judgement)')
for _f in (0.7, 0.4):
    CASES[f'D_L0.5_half_f{_f:g}'] = dict(L=0.5, K=0.25, C=0.25, f=_f, label=f'mixed L 0.5 K 0.25 C 0.25, UK share of the capital leg {_f:g} (E)')
FULL_CASES = ('A', 'B', 'C', "C'")                                # the cases with every coalition (leave-one-out and Shapley)
MASKS_PLAIN = (0, FULL, 1 << CORP_BIT, FULL ^ (1 << CORP_BIT))    # none, all, corporation tax alone, all but corporation tax


# ───────────────────────── pure functions (tested without a walk) ─────────────────────────

def line_constants(labels, wealth_gbp, aph, J, comp_csv):
    """The capital leg's weights: e_l the equity-like wealth of a household of line l (a proxy: non-pension net financial wealth plus pension wealth, each floored at 0, times the line's wealth and its adults a household; D10a, D10b and the Rich List
    take the D10 mix), and q_l the households' share of the line. Returns (e (L,), q (L,))."""
    comp = {}
    for r in csv.DictReader(open(comp_csv)):
        if r['class'] in ('net_financial', 'pension'):
            comp[(r['decile'], r['class'])] = max(0.0, float(r['value'])) / 100.0
    share = np.array([comp[(l if (l, 'pension') in comp else 'D10', 'net_financial')] + comp[(l if (l, 'pension') in comp else 'D10', 'pension')] for l in labels])
    e = np.asarray(aph, float) * np.asarray(wealth_gbp, float) * share
    J = np.asarray(J, float)
    return e, J.sum(axis=0) / J.sum()


def corp_incidence(inc, J, e, q, spec):
    """The corporation tax's pounds a household by type (income decile d, wealth line l): (10, L). Case A returns the model's own decile pounds on every line. Otherwise the pool (the household mean of the model's pounds, held) is split by legs:
    workers by the employee-NICs decile shares, consumers by the VAT decile shares, capital by the wealth lines' equity-like wealth, the capital leg times f (the part 1 - f leaks to non-UK owners and reaches no UK household)."""
    inc = np.asarray(inc, float)
    J = np.asarray(J, float)
    w = J / J.sum()
    m = w.sum(axis=1)                                             # the households' share of each decile
    if spec.get('kind') == 'fallback':
        return np.repeat(inc[CORP][:, None], J.shape[1], axis=1)
    pool = float((m * inc[CORP]).sum())
    nic, vat = inc[IX['nics']], inc[IX['vat']]
    dec = pool * (spec['L'] * nic / (m * nic).sum() + spec['C'] * vat / (m * vat).sum())              # (10,): sum_d m_d dec_d = pool (L + C)
    cap = pool * spec['K'] * spec['f'] * np.asarray(e, float) / float((np.asarray(q, float) * e).sum())   # (L,): sum_l q_l cap_l = pool K f
    return dec[:, None] + cap[None, :]


def tax_incidence(inc, J, e, q, spec):
    """(9, 10, L): the nine taxes' pounds a household by type under a corporation-tax case; the other eight as the model's decile pounds."""
    inc = np.asarray(inc, float)
    out = np.repeat(inc[:, :, None], np.asarray(J).shape[1], axis=2).copy()
    out[CORP] = corp_incidence(inc, J, e, q, spec)
    return out


def shares(rel, bill, aph, a, cuts=CUTS):
    """The adults' block share at each cut: rel (Y, 10, L, P) relief by type (pounds a household a year), bill (Y, L, P) the line's WDT pounds an adult a year; a (10, L) adults' weights. A household is in at a cut if the gain an adult
    (relief less aph x bill, over aph) is above the cut (cut 0: the position above zero: exactly zero is not in). (Y, len(cuts), P)."""
    pos = rel - bill[:, None] * aph[None, None, :, None]
    g = pos / aph[None, None, :, None]
    return np.stack([np.einsum('dl,ydlp->yp', a, g > c) for c in cuts], axis=1)


def values(inc9, phi, bill, aph, a, masks, cuts=CUTS):
    """v(S) for the coalitions `masks` (bit i set: tax TAXES[i] retired): phi (Y, 9, P), bill (Y, L, P). (len(masks), Y, len(cuts), P)."""
    out = []
    for mk in masks:
        on = np.zeros(9)
        for i, k in enumerate(TAXES):
            if mk >> i & 1:
                on[k] = 1.0
        rel = np.einsum('ykp,kdl->ydlp', phi * on[None, :, None], inc9)
        out.append(shares(rel, bill, aph, a, cuts))
    return np.stack(out)


def leave_one_out_and_shapley(v):
    """v: (2^7, ...) the value of every coalition (index = bitmask). Returns loo (7, ...) = v(all) - v(all but k), shapley (7, ...) exact, and the residual v(all) - v(none) - sum(loo)."""
    n = N7
    full = (1 << n) - 1
    loo = np.stack([v[full] - v[full ^ (1 << k)] for k in range(n)])
    sh = np.zeros_like(loo)
    fact = [math.factorial(i) for i in range(n + 1)]
    for k in range(n):
        for mk in range(1 << n):
            if mk >> k & 1:
                continue
            wgt = fact[bin(mk).count('1')] * fact[n - bin(mk).count('1') - 1] / fact[n]
            sh[k] += wgt * (v[mk | (1 << k)] - v[mk])
    return loo, sh, v[full] - v[0] - loo.sum(axis=0)


# ───────────────────────── the walks ─────────────────────────

def reduce_ss(S, w):
    """The 30-year mean bill of each line (L, P), pounds an adult a year over the index, as 434c (the steady state's bill)."""
    c = 1e6 * (w['cash'] / w['idx'][:, None, :]).reshape(W.YEARS, W.PHASES, S.L, S.P)
    return c.mean(axis=(0, 1))


def solved_scale():
    d = json.load(open(ROOT / 'results' / '443c-beneficiary-envelope' / 'solve.json'))
    return float(d['council_logistic']['8.0']['scale'])


def job(a):
    """One (situation, seed): the capture, the council walk at each rho, the steady-state bill; every case on the reference years. Returns plain arrays."""
    sit, seed, paths = a
    t0 = time.time()
    S = W.capture(sit, seed, paths)
    HH = W.household(S)
    inc = BE.inc_by_tax(S)
    J = np.asarray(HH.J['independent'], float)
    aph = np.asarray(HH.aph, float)
    ad = J * aph[None, :]
    ad = ad / ad.sum()
    e, q = line_constants(HH.labels, 1e6 * np.asarray(HH.wealth, float), aph, J, ROOT / 'data' / 'country-packs' / 'GBR' / 'decile_composition.csv')
    cell = dict(sit=sit, shape='council_logistic', tau_0=0.04, k=1.0, scale=solved_scale(), cap=1.0)
    from model_v3.core import support as su
    inc9 = {c: tax_incidence(inc, J, e, q, spec) for c, spec in CASES.items()}
    out = dict(sit=sit, seed=seed, labels=list(HH.labels), inc=inc.tolist(), e=e.tolist(), q=q.tolist(), aph=aph.tolist(), values={}, secs={})
    rate = W.rate_of(W.shape_f('council_logistic', float(HH.wealth.min()), 0.04, 1.0), cell['scale'], 1.0)
    bss = reduce_ss(S, W.walk(S, rate))
    for rho in RHOS:
        bill, phi, _, secs = BE.council_walk(S, HH, cell, seed, paths, XF, rho=None if rho >= 1 else rho)
        b = su.bill_series(bill, n_phase=W.PHASES)
        T = b.shape[0]
        ix = [min(y, T) - 1 for y in YEARS]
        phi_y, bill_y = np.asarray(phi, float)[ix, :9], b[ix]
        top = np.array([1.0 if k in SIX else rho for k in range(9)])                              # the retired part: the six at 1, the three at rho
        phi_ss = np.repeat(top[None, :, None], S.P, axis=2)
        for c in CASES:
            masks = range(1 << N7) if c in FULL_CASES else MASKS_PLAIN
            v = values(inc9[c], phi_y, bill_y, aph, ad, masks)
            vs = values(inc9[c], phi_ss, bss[None], aph, ad, masks)
            out['values'][(rho, c)] = dict(masks=list(masks), v=np.concatenate([v, vs], axis=1).mean(axis=-1))        # (masks, 5 years, cuts): the mean over paths
        out['secs'][rho] = secs
        if rho == 1.0:
            out['check_A'] = check_case_a(su, bill, phi, inc, HH, J, ad, aph, inc9['A'], b)
    out['pool'] = {c: pool_tables(inc9[c], J) for c in CASES}
    out['secs']['total'] = time.time() - t0
    return out


def check_case_a(su, bill, phi, inc, HH, J, ad, aph, inc9A, b):
    """Case A reproduces 444c: the yearly block of `su.year_block` (444c's function) against this driver's, all years of the walk, every cut."""
    T = b.shape[0]
    ref = su.year_block(su.relief(np.asarray(phi, float)[:T, :9], inc), b, aph, J, CUTS)
    on = np.ones(9)
    rel = np.einsum('ykp,kdl->ydlp', np.asarray(phi, float)[:T, :9] * on[None, :, None], inc9A)
    mine = shares(rel, b, aph, ad)
    return float(max(np.abs(mine[:, 0] - ref['share']).max(), np.abs(mine - np.moveaxis(ref['mat'], 0, 1)).max()))


def pool_tables(inc9c, J):
    """The corporation tax's pounds a household by income decile (mean over the wealth lines, household weights) and by wealth line (mean over deciles) under a case."""
    w = np.asarray(J, float) / np.asarray(J, float).sum()
    x = inc9c[CORP]
    return dict(by_decile=((w * x).sum(axis=1) / w.sum(axis=1)).tolist(), by_line=((w * x).sum(axis=0) / w.sum(axis=0)).tolist(), total=float((w * x).sum()))


# ───────────────────────── rows ─────────────────────────

def agg(per_seed):
    x = np.asarray(per_seed, float)
    d = dict(mean=float(x.mean()), min=float(x.min()), max=float(x.max()))
    d.update({f's{i + 1}': float(v) for i, v in enumerate(x)})
    return d


def make_rows(jobs_out):
    rows = []
    for sit in SITS:
        js = sorted([j for j in jobs_out if j['sit'] == sit], key=lambda j: j['seed'])
        if not js:
            continue
        for rho in RHOS:
            for c in CASES:
                ms = js[0]['values'][(rho, c)]['masks']
                V = np.stack([j['values'][(rho, c)]['v'] for j in js])                              # (seeds, masks, 5, cuts)
                pos = {m: i for i, m in enumerate(ms)}
                for yi, yl in enumerate(YLAB):
                    for ci, cut in enumerate(CUTS):
                        key = dict(sit=sit, rho=rho, case=c, year=yl, cut=cut)
                        va, v0 = V[:, pos[FULL], yi, ci], V[:, pos[0], yi, ci]
                        vc, vnc = V[:, pos[1 << CORP_BIT], yi, ci], V[:, pos[FULL ^ (1 << CORP_BIT)], yi, ci]
                        for name, x in (('v_all', va), ('v_none', v0), ('v_corp_alone', vc), ('v_all_but_corp', vnc), ('corp_alone_gain', vc - v0), ('corp_loo', va - vnc)):
                            rows.append(dict(table='block', tax='', measure=name, **key, **agg(100 * x)))
                        if c in FULL_CASES:
                            loo, sh, res = (np.stack(z) for z in zip(*[leave_one_out_and_shapley(V[s, :, yi, ci]) for s in range(len(js))]))
                            for k, tx in enumerate(TAXES):
                                rows.append(dict(table='decomp', tax=ORDER[tx], measure='loo', **key, **agg(100 * loo[:, k])))
                                rows.append(dict(table='decomp', tax=ORDER[tx], measure='shapley', **key, **agg(100 * sh[:, k])))
                                rows.append(dict(table='decomp', tax=ORDER[tx], measure='shapley_share', **key, **agg(np.where(np.abs(va - v0) > 1e-12, sh[:, k] / (va - v0 + 1e-300), np.nan))))
                            rows.append(dict(table='decomp', tax='', measure='total', **key, **agg(100 * (va - v0))))
                            rows.append(dict(table='decomp', tax='', measure='loo_sum', **key, **agg(100 * loo.sum(axis=1))))
                            rows.append(dict(table='decomp', tax='', measure='interaction_residual', **key, **agg(100 * res)))
                if c != 'A':
                    A = np.stack([j['values'][(rho, 'A')]['v'] for j in js])
                    for yi, yl in enumerate(YLAB):
                        for ci, cut in enumerate(CUTS):
                            rows.append(dict(table='block', tax='', measure='all_vs_A', sit=sit, rho=rho, case=c, year=yl, cut=cut,
                                             **agg(100 * (V[:, pos[FULL], yi, ci] - A[:, list(js[0]['values'][(rho, 'A')]['masks']).index(FULL), yi, ci]))))
        for c in CASES:
            pt = js[0]['pool'][c]
            for d, v in enumerate(pt['by_decile']):
                rows.append(dict(table='pool', sit=sit, case=c, tax='corporation_tax', measure='gbp_by_decile', year=f'D{d + 1}', cut='', rho='', **agg([v])))
            for l, v in enumerate(pt['by_line']):
                rows.append(dict(table='pool', sit=sit, case=c, tax='corporation_tax', measure='gbp_by_line', year=js[0]['labels'][l], cut='', rho='', **agg([v])))
            rows.append(dict(table='pool', sit=sit, case=c, tax='corporation_tax', measure='gbp_total_per_household', year='', cut='', rho='', **agg([pt['total']])))
        inc = np.mean([j['inc'] for j in js], axis=0)
        for k, n in enumerate(ORDER):
            for d in range(10):
                rows.append(dict(table='tax_pounds', sit=sit, case='', tax=n, measure='gbp_by_decile', year=f'D{d + 1}', cut='', rho='', **agg([inc[k][d]])))
    return rows


# ───────────────────────── main ─────────────────────────

def write(out, rows, jobs_out, meta):
    out.mkdir(parents=True, exist_ok=True)
    cols = []
    for r in rows:
        for k in r:
            if k not in cols:
                cols.append(k)
    with gzip.open(out / 'rows.csv.gz', 'wt', newline='') as fh:
        wr = csv.DictWriter(fh, fieldnames=cols)
        wr.writeheader()
        for r in rows:
            wr.writerow({k: ('' if v is None else v) for k, v in r.items()})
    j0 = jobs_out[0]
    json.dump(dict(meta=meta, labels=j0['labels'], e=j0['e'], q=j0['q'], cases={c: {k: v for k, v in s.items()} for c, s in CASES.items()}), open(out / 'results.json', 'w'), indent=1)


def main(args):
    t0 = time.time()
    H = W.load()
    paths = 20 if (args.dry or args.smoke) else 200
    seeds = SEEDS[:1] if (args.dry or args.smoke) else SEEDS
    sits = SITS[:1] if args.smoke else SITS
    todo = [(s, sd, paths) for s in sits for sd in seeds]
    with mp.get_context('fork').Pool(max(1, min(args.workers, len(todo)))) as pool:
        jobs_out = pool.map(job, todo, chunksize=1)
    t1 = time.time()
    rows = make_rows(jobs_out)
    ck = max(j['check_A'] for j in jobs_out)
    tp = []
    for j in jobs_out:
        for c, p in j['pool'].items():
            tp.append((c, p['total']))
    leaks = {c: v for c, v in tp if c.startswith('B_f')}
    meta = dict(paths=paths, seeds=list(seeds), sits=list(sits), rhos=list(RHOS), years=list(YLAB), cuts=list(CUTS), case_a_max_diff_vs_444c=ck, secs={f"{j['sit']}|{j['seed']}": j['secs'] for j in jobs_out},
                post_secs=time.time() - t1, dry=args.dry, smoke=args.smoke, rows=len(rows))
    ok = ck < 1e-12
    meta['checks_ok'] = bool(ok)
    write(Path(args.out), rows, jobs_out, meta)
    if not (args.dry or args.smoke):
        sys.path.insert(0, str(HERE))
        import tables_448c as tables
        (Path(args.out) / 'tables_448c.md').write_text(tables.render(Path(args.out)))
    print(f'{len(rows)} rows, case A vs 444c max diff {ck:.2e}, checks {"ok" if ok else "FAILED"}, walks {sum(j["secs"][1.0] + j["secs"][0.4] for j in jobs_out):.0f}s, post {meta["post_secs"]:.0f}s, done in {time.time() - t0:.0f}s', flush=True)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='out')
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--dry', action='store_true')
    ap.add_argument('--smoke', action='store_true')
    main(ap.parse_args())
