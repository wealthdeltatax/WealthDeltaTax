"""428c S3: the population. A share of adults misdeclaring at one alpha, a spread of alpha, and one wealth band misdeclaring, against all-honest, on the headline point cell (results/292c-headline/run.py) at x 10, 20, 40, 70,
situations a and b, three seeds. ANALYSIS ONLY. Actions (workflow `428c declaration thorough`), or locally the smallest case:
  python -I results/428c-declaration-thorough/population.py --part 0 --smoke --workers 2 --out DIR          (one part: one situation and one x)
  python -I results/428c-declaration-thorough/population.py --merge FOLDER --out DIR                        (FOLDER holds the part folders; writes population.csv and tables.md)
Each part writes part.json (rows) and part.npz (the government's per-path values). The mix is the UK headline (`business`, measure.py) except the arms labelled full_self.
A SPREAD is a normal around 1 (sd 0.1, 0.2, 0.4) on seven Gauss-Hermite nodes, alpha clipped at 0.1 from below (the node is 0.05% of adults at sd 0.4); the arm spread15 checks seven nodes against fifteen.
BREACH is 382c's rule: replaced revenue not raised above 0.01% of GDP in a year. Lines do not see each other's declaration and nobody responds."""
import argparse
import importlib.util
import json
import multiprocessing as mp
import resource
import sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--part', type=int, default=0)
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--workers', type=int, default=4)
ap.add_argument('--merge', default='')
ap.add_argument('--out', default='out')
ARGS = ap.parse_known_args()[0]                             # known only: the test file imports this module under pytest
import numpy as np

PARTS = [(sit, x) for sit in 'ab' for x in (10, 20, 40, 70)]
SHARES, ALPHAS, SDS = (0.1, 0.25, 0.5, 1.0), (0.1, 0.5, 0.8, 1.25, 2.0), (0.1, 0.2, 0.4)
PATHS, CHUNK = 333, 111                                     # paths a seed (999 pooled, as the headline's 1,000 a cell) and a chunk of one or two declaration types; more types take smaller chunks (memory)
RATES, HORIZONS = ('safe', 'fund', 'social'), (30, 300)
HONEST = dict(arm='honest', kind='honest', mix='business', alpha=1.0, share=1.0, sd=0.0, who='all', opening='honest')


def arms(part, smoke):
    a = lambda kind, alpha=1.0, share=1.0, sd=0.0, who='all', opening='alpha', mix='business': dict(
        arm=f'{kind} a{alpha:g} s{share:g} sd{sd:g} {who} {opening} {mix}', kind=kind, mix=mix, alpha=alpha, share=share, sd=sd, who=who, opening=opening)
    if smoke:
        return [a('share', 0.5, 0.5), a('spread', sd=0.4), a('band', 0.5, who='rich'), a('share', 0.5, mix='full_self')]
    out = [a('share', x, s, opening=o) for s in SHARES for x in ALPHAS for o in ('alpha', 'honest')]
    out += [a('spread', sd=s, opening=o) for s in SDS for o in ('alpha', 'honest')]
    out += [a('band', x, who=w) for w in ('deciles', 'rich') for x in (0.5, 2.0)]
    out += [a('share', x, mix='full_self') for x in ALPHAS]
    return out + ([a('spread15', sd=0.4)] if part == 0 else [])


def declaration(arm, labels):
    if arm['kind'] == 'honest':
        return dict(alpha=1.0)
    if arm['kind'].startswith('spread'):
        z, w = np.polynomial.hermite_e.hermegauss(15 if arm['kind'] == 'spread15' else 7)
        d = dict(alpha=[float(max(1.0 + arm['sd'] * v, 0.1)) for v in z], share=[float(v) for v in w / w.sum()])
    else:
        rich = np.array([str(x).startswith('RL') for x in labels])
        s = arm['share'] * (np.ones(len(labels)) if arm['who'] == 'all' else (rich if arm['who'] == 'rich' else ~rich).astype(float))
        d = dict(alpha=[arm['alpha']], share=[1.0]) if np.all(s == 1.0) else dict(alpha=[1.0, arm['alpha']], share=[(1.0 - s).tolist(), s.tolist()])
    return dict(d, open=arm['opening'], years=[30, 100])


def load():
    """measure.py (and through it the headline driver) reads its own arguments at import."""
    argv = sys.argv
    sys.argv = ['x']
    s = importlib.util.spec_from_file_location('measure', 'results/428c-declaration-thorough/measure.py')
    M = importlib.util.module_from_spec(s)
    sys.modules['measure'] = M
    s.loader.exec_module(M)
    sys.argv = argv
    return M


def one(M, sit, x, seed, arm, labels):
    """One arm at one seed, chunk by chunk: the government's per-path values, each line's wealth by declaration type (types, phases, paths, lines) and `omega` (types, lines): whose wealth the taxpayer figures read.
    A share or a band reads the misdeclaring type only, on the lines that have it; a spread is the share-weighted mean over its types."""
    from model_v3.core import declare as dc
    H, gov, net, cell = M.H, [], [], H_cell(M, sit, x)
    ctx0 = H.cs.context(seed, H.cs.N_ALL)[0]                                                  # one context a seed: the lever goes on this seed's
    paths, chunk = (6, 3) if ARGS.smoke else (PATHS, CHUNK)
    dec = dc.setting({'declaration': declaration(arm, labels)})
    object.__setattr__(ctx0, 'declare', dec)
    M.STATE.update(mix=arm['mix'])
    try:
        if len(dec['alpha']) > 2:                                                               # memory grows with types times paths: the first study run lost two runners with four 7-type arms at once
            chunk = max(2, chunk * 2 // len(dec['alpha']))
        for a in range(0, paths, chunk):
            raw, hk, c0, th2, _ = H.run_cell(cell, seed, a, min(a + chunk, paths))
            rec = M.records(raw)
            e = H.extract(cell, raw, hk, c0, th2, full=False)
            s, t = e['series'], e['times']
            T = rec['R'].shape[0]
            g = {}
            for k, d in M.rates(T).items():
                for h in HORIZONS:
                    g[f'pv_{k}_{h}'] = (rec['R'][:h] * d[:h, None]).sum(axis=0)
                g[f'pva_{k}_{T}'] = (rec['assessed'] * d[:, None]).sum(axis=0)
            gap = np.asarray(s['shortfall_pct_gdp'], float)
            g.update(breach=(gap > 0.01).any(axis=0).astype(float), breach_years=(gap > 0.01).sum(axis=0).astype(float), max_gap=gap.max(axis=0), nine=t['nine'], six=t['six'],
                     unpaid=(np.asarray(s['refund_peak'])[-1] > H.TOL).astype(float), borrow=np.asarray(s['borrowing_on']).max(axis=0).astype(float),
                     fund_y100=np.asarray(s['fund_pct_gdp'], float)[99], fund_y300=np.asarray(s['fund_pct_gdp'], float)[T - 1])
            gov.append(g)
            K = len(dec['alpha'])
            net.append(np.stack([rec['net'] if k == 0 else M.records(raw, k)['net'] for k in range(K)]))
            w, rich = rec['w'], rec['rich']
            pay = raw.base.wealth >= raw.base.w_min
            omega = np.array([np.broadcast_to(np.asarray(v, float), (len(labels),)) for v in dec['share']])[:, pay]
            if arm['kind'] in ('share', 'band'):                                                    # the misdeclarer is the last type
                omega = np.stack([(omega[k] > 0) * (1.0 if k == K - 1 else 0.0) for k in range(K)])
    finally:
        object.__setattr__(ctx0, 'declare', None)
        M.STATE.update(mix=None)
    return {k: np.concatenate([g[k] for g in gov]) for k in gov[0]}, np.concatenate(net, axis=2), omega, w, rich


def H_cell(M, sit, x):
    return M.H.cell(sit, x=float(x))


HON = {}


def job(j):
    seed, arm = j
    sit, x = PARTS[ARGS.part]
    M = sys.modules['measure']
    labels, hon = HON[seed, arm['mix']]
    gov, net, omega, w, rich = one(M, sit, x, seed, arm, labels)
    r = (net / hon[0]).mean(axis=(1, 2))                                                       # (types, lines)
    own = omega.sum(axis=0) > 0
    line = (omega * r).sum(axis=0) / np.where(own, omega.sum(axis=0), 1.0)
    mean = lambda lines: float((line[lines & own] * w[lines & own]).sum() / w[lines & own].sum()) if (lines & own).any() else float('nan')
    tax = dict(wealth_deciles=mean(~rich), wealth_rich=mean(rich), best_line=float(line[own].max()))
    print('done', sit, x, seed, arm['arm'], f'peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB', flush=True)
    return seed, arm, gov, tax


def run():
    M = load()
    sit, x = PARTS[ARGS.part]
    seeds = M.H.SEEDS[:2] if ARGS.smoke else M.H.SEEDS
    todo = arms(ARGS.part, ARGS.smoke)
    ctx0, th = M.H.cs.context(seeds[0], M.H.cs.N_ALL)[:2]
    labels = list(M.R.shaped(ctx0, th, M.H.PD.RATIO(M.H.PD.END_GBP)).labels)
    rows, arrays = [], {}

    def keep(seed, arm, gov, tax):
        key = f'{len(rows)}'
        rows.append(dict(arm, sit=sit, x=x, seed=seed, key=key, **tax))
        arrays.update({f'{key}|{k}': v for k, v in gov.items()})

    for seed in seeds:
        for mix in sorted({a['mix'] for a in todo}):
            arm = dict(HONEST, mix=mix, arm=f'honest {mix}')
            gov, net = one(M, sit, x, seed, arm, labels)[:2]
            HON[seed, mix] = (labels, net)
            keep(seed, arm, gov, dict(wealth_deciles=1.0, wealth_rich=1.0, best_line=1.0))
    with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1) as pool:               # forked after the honest runs, so every worker holds them; a fresh one an arm, so memory is given back
        for got in pool.imap(job, [(s, a) for s in seeds for a in todo]):
            keep(*got)
    out = Path(ARGS.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / 'part.json').write_text(json.dumps(dict(part=ARGS.part, sit=sit, x=x, smoke=ARGS.smoke, rows=rows), indent=0))
    np.savez_compressed(out / 'part.npz', **arrays)


def pool_part(path):
    """One part pooled over seeds: a row per arm, ratios against the honest arm of the same mix on the same paths."""
    meta = json.loads((path / 'part.json').read_text())
    z = np.load(path / 'part.npz')
    by = {}
    for r in meta['rows']:
        by.setdefault(r['arm'], []).append(r)
    got = {a: {k.split('|')[1]: np.concatenate([z[f"{r['key']}|{k.split('|')[1]}"] for r in rs]) for k in z.files if k.startswith(f"{rs[0]['key']}|")} for a, rs in by.items()}
    out = []
    for a, rs in by.items():
        g, h = got[a], got[f"honest {rs[0]['mix']}"]
        row = {k: rs[0][k] for k in ('sit', 'x', 'arm', 'kind', 'mix', 'alpha', 'share', 'sd', 'who', 'opening')}
        for k in [k for k in g if k.startswith('pv')]:
            row[k] = float(g[k].mean() / h[k].mean())
        per_seed = [float(z[f"{r['key']}|pv_safe_300"].mean() / z[f"{[q for q in by[f'honest {r['mix']}'] if q['seed'] == r['seed']][0]['key']}|pv_safe_300"].mean()) for r in rs]
        row.update(pv_safe_300_seed_lo=min(per_seed), pv_safe_300_seed_hi=max(per_seed))
        done = g['nine'][np.isfinite(g['nine'])]
        row.update(breach=float(g['breach'].mean()), breach_change=float(g['breach'].mean() - h['breach'].mean()), breach_years=float(g['breach_years'].mean()), max_gap_p95=float(np.percentile(g['max_gap'], 95)),
                   nine_median=float(np.median(done)) if done.size else float('nan'), nine_never=float(1 - done.size / g['nine'].size), nine_never_change=float(np.isnan(g['nine']).mean() - np.isnan(h['nine']).mean()),
                   unpaid=float(g['unpaid'].mean()), borrow=float(g['borrow'].mean()), fund_y100=float(np.median(g['fund_y100'])), fund_y300=float(np.median(g['fund_y300'])),
                   **{k: float(np.mean([r[k] for r in rs])) for k in ('wealth_deciles', 'wealth_rich')}, best_line=max(r['best_line'] for r in rs))
        out.append(row)
    return out, meta


def table(head, body):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(v) for v in r) + ' |' for r in body] + ['']


def tables(rows):
    cols = ('pv_safe_30', 'pv_safe_300', 'pv_fund_300', 'pv_social_300', 'breach', 'breach_change', 'nine_median', 'nine_never')
    head = ['arm', 'sit', 'x', 'safe 30y', 'safe 300y', 'fund 300y', 'social 300y', 'breach', 'breach change', 'nine median year', 'nine never']
    line = lambda r: [r['arm'], r['sit'], r['x']] + [f"{r[c]:.3f}" for c in cols[:4]] + [f"{r['breach']:.1%}", f"{100 * r['breach_change']:+.1f} pt", f"{r['nine_median']:.0f}", f"{r['nine_never']:.1%}"]
    L = ['# 428c S3: the population, against all-honest', '', 'Present values of WDT receipts are ratios to the honest arm of the same mix on the same paths; breach is the share of paths with replaced revenue not raised above 0.01% of GDP in some year.', '']
    for kind, title in (('share', 'A share of adults at one alpha'), ('spread', 'A spread of alpha'), ('band', 'One band misdeclaring')):
        L += [f'## {title} (x 10)', ''] + table(head, [line(r) for r in rows if r['kind'] == kind and r['x'] == 10])
    L += ['## Across the pace x: the largest change from honest in any arm', '']
    body = []
    for sit in 'ab':
        for x in sorted({r['x'] for r in rows}):
            g = [r for r in rows if (r['sit'], r['x']) == (sit, x) and r['mix'] == 'business' and r['kind'] in ('share', 'spread', 'band')]
            if not g:
                continue
            h = next(r for r in rows if (r['sit'], r['x'], r['arm']) == (sit, x, 'honest business'))
            worst = max(g, key=lambda r: abs(r['breach_change']))
            body.append([sit, x, f"{h['breach']:.1%}", f"{h['nine_never']:.1%}", f"{100 * worst['breach_change']:+.1f} pt", worst['arm'], f"{100 * max((r['nine_never_change'] for r in g), key=abs):+.1f} pt",
                         f"{min(r['pv_safe_300'] for r in g):.3f} to {max(r['pv_safe_300'] for r in g):.3f}"])
    L += table(['sit', 'x', 'honest breach', 'honest nine never', 'largest breach change', 'in arm', 'largest nine-never change', 'safe 300y, lowest to highest'], body)
    L += ['## Claim (iii): the best-off line among understating arms', '']
    under = [r for r in rows if r['kind'] in ('share', 'band') and r['alpha'] < 1]
    top = max(under, key=lambda r: r['best_line'])
    L += [f"Largest gain of any line from understating, over {len(under)} cells: {100 * (top['best_line'] - 1):.3f}% of final wealth ({top['arm']}, situation {top['sit']}, x {top['x']}). Each line is read on its misdeclaring adults only.", '']
    check = [r for r in rows if r['kind'] in ('spread', 'spread15') and r['sd'] == 0.4 and r['opening'] == 'alpha' and (r['sit'], r['x']) == ('a', 10)]
    if len(check) == 2:
        L += ['## Seven nodes against fifteen (sd 0.4, situation a, x 10)', ''] + table(head, [line(r) for r in check])
    return '\n'.join(L)


def merge():
    import csv
    parts = sorted(p.parent for p in Path(ARGS.merge).glob('**/part.json'))
    rows, metas = [], []
    for p in parts:
        r, m = pool_part(p)
        rows += r
        metas.append(m)
    if not rows or (not any(m['smoke'] for m in metas) and sorted(m['part'] for m in metas) != list(range(len(PARTS)))):
        sys.exit(f'parts missing: found {sorted(m["part"] for m in metas)}')
    rows.sort(key=lambda r: (r['sit'], r['x'], r['arm']))
    out = Path(ARGS.out)
    out.mkdir(parents=True, exist_ok=True)
    with (out / 'population.csv').open('w', newline='') as fh:
        wr = csv.DictWriter(fh, list(rows[0]))
        wr.writeheader()
        wr.writerows([{k: round(v, 6) if isinstance(v, float) else v for k, v in r.items()} for r in rows])
    (out / 'tables.md').write_text(tables(rows) + '\n')


if __name__ == '__main__':
    sys.path.insert(0, 'model')
    merge() if ARGS.merge else run()
