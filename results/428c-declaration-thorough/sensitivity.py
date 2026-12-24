"""428c S4: do the claims hold when the model's settings move? Each VARIANT of the headline cell runs the current system (rates zero), all-honest and every adult at one alpha, on the same paths; x 10 and 40, situations a and b,
three seeds. ANALYSIS ONLY, no change under model/. Actions (workflow `428c declaration thorough`), or locally the smallest case:
  python -I results/428c-declaration-thorough/sensitivity.py --part 0 --smoke --workers 2 --out DIR
  python -I results/428c-declaration-thorough/sensitivity.py --merge FOLDER --out DIR               (writes sensitivity.csv and tables.md)
Run twice: --lien on (main's default) and --lien off (S3's base). VARIANTS: base (main's defaults: index GDP per head, the 217c schedule, verification 5% on C and D); weaker and stronger (267c's schedules); self8 and self25 (C and D together 8% and 25% of
non-pension wealth, both scaled from the UK mix's 32%); index_asset and index_none; verify_off (no verification hazard); death_verify (Route C also verified at death).
Not run: consumption (3.5% of net worth is superseded and the household arm does not read it)."""
import argparse
import importlib.util
import json
import multiprocessing as mp
import sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--part', type=int, default=0)
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--lien', choices=('on', 'off'), default='on')              # the whole sweep once with main's pension-gain lien and once without it (S3's base)
ap.add_argument('--workers', type=int, default=4)
ap.add_argument('--merge', default='')
ap.add_argument('--out', default='out')
ARGS = ap.parse_known_args()[0]
import numpy as np

PARTS = [(sit, x) for sit in 'ab' for x in (10, 40)]
ALPHAS = (0.1, 0.5, 0.9, 1.1, 1.25, 2.0)
VARIANTS = ('base', 'weaker', 'stronger', 'self8', 'self25', 'index_asset', 'index_none', 'verify_off', 'death_verify')
SCHEDULES = dict(weaker=dict(k_ln=0.5, tau_m=0.5), stronger=dict(k_ln=2.0, tau_m=0.9))
SELF = dict(self8=0.08, self25=0.25)
EXTRA = {}                                                  # what the walk wrapper adds to revenue.run_lines for the variant in hand


def load():
    """population.py (S3's runner of one arm) and through it measure.py and the headline driver."""
    s = importlib.util.spec_from_file_location('population', 'results/428c-declaration-thorough/population.py')
    P = importlib.util.module_from_spec(s)
    sys.modules['population'] = P
    s.loader.exec_module(P)
    P.ARGS.smoke = ARGS.smoke
    M = P.load()
    f, sc, sd = M.MIXES['business']
    own = f * sc + (1 - f) * sd
    for name, share in SELF.items():
        M.MIXES[name] = (f, sc * share / own, sd * share / own)
    walk = M.rv.run_lines
    M.rv.run_lines = lambda *a, **kw: walk(*a, **{**kw, **EXTRA})
    return P, M


def one(P, M, variant, sit, x, seed, alpha, labels, zero=False):
    """One run of a variant: every adult at `alpha` (1: honest), opening basis at alpha; `zero` is the current system."""
    arm = dict(P.HONEST, arm=f'{variant} {alpha:g}', kind='share', alpha=alpha, opening='alpha', mix=variant if variant in SELF else 'business')
    H = M.H
    ctx0 = H.cs.context(seed, H.cs.N_ALL)[0]
    spec, lien, cell = H.cs.sw.SPEC, ctx0.pglien, P.H_cell
    EXTRA.clear()
    if variant in SCHEDULES:
        H.cs.sw.SPEC = dict(spec, **SCHEDULES[variant])
    if ARGS.lien == 'off':
        object.__setattr__(ctx0, 'pglien', None)
    if variant.startswith('index_'):
        P.H_cell = lambda M_, s, x_: M_.H.cell(s, x=float(x_), thr=dict(path='fixed', index=variant[6:]))
    if variant == 'verify_off':
        EXTRA.update(lam_C=0.0, lam_D=0.0)
    if variant == 'death_verify':
        EXTRA.update(death_verify=True)
    M.STATE['zero'] = zero
    try:
        return P.one(M, sit, x, seed, arm, labels)
    finally:
        M.STATE['zero'] = False
        H.cs.sw.SPEC, P.H_cell = spec, cell
        object.__setattr__(ctx0, 'pglien', lien)
        EXTRA.clear()


def job(j):
    """A variant at one seed: the current system, honest, then each alpha, so the ratios need nothing from another worker."""
    seed, variant = j
    sit, x = PARTS[ARGS.part]
    P, M = sys.modules['population'], sys.modules['measure']
    labels = LABELS
    alphas = (0.5, 2.0) if ARGS.smoke else ALPHAS
    now = one(P, M, variant, sit, x, seed, 1.0, labels, zero=True)[1][0]
    rows = []
    for alpha in (1.0,) + alphas:
        gov, net, _, w, rich = one(P, M, variant, sit, x, seed, alpha, labels)
        net = net[0]                                                            # one type: everyone at alpha
        if alpha == 1.0:
            hon = net
        r, c = (net / hon).mean(axis=(0, 1)), (net / now).mean(axis=(0, 1))
        mean = lambda v, lines: float((v[lines] * w[lines]).sum() / w[lines].sum())
        rows.append((dict(variant=variant, sit=sit, x=x, seed=seed, alpha=alpha, wealth_deciles=mean(r, ~rich), wealth_rich=mean(r, rich), best_line=float(r.max()),
                          current_deciles=mean(c, ~rich), current_rich=mean(c, rich)), gov))
    print('done', sit, x, seed, variant, flush=True)
    return rows


LABELS = []


def run():
    P, M = load()
    seeds = M.H.SEEDS[:2] if ARGS.smoke else M.H.SEEDS
    ctx0, th = M.H.cs.context(seeds[0], M.H.cs.N_ALL)[:2]
    for s in seeds:
        M.H.cs.context(s, M.H.cs.N_ALL)                                        # built before the fork
    LABELS.extend(M.R.shaped(ctx0, th, M.H.PD.RATIO(M.H.PD.END_GBP)).labels)
    todo = [(s, v) for s in seeds for v in (('base', 'weaker', 'self8', 'index_asset', 'death_verify') if ARGS.smoke else VARIANTS)]
    rows, arrays = [], {}
    with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1) as pool:
        for got in pool.imap(job, todo):
            for row, gov in got:
                key = f'{len(rows)}'
                rows.append(dict(row, key=key))
                arrays.update({f'{key}|{k}': v for k, v in gov.items()})
    out = Path(ARGS.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / 'part.json').write_text(json.dumps(dict(part=ARGS.part, lien=ARGS.lien, smoke=ARGS.smoke, rows=rows), indent=0))
    np.savez_compressed(out / 'part.npz', **arrays)


def pool_part(path):
    meta = json.loads((path / 'part.json').read_text())
    z = np.load(path / 'part.npz')
    by = {}
    for r in meta['rows']:
        by.setdefault((r['variant'], r['alpha']), []).append(r)
    fields = [k.split('|')[1] for k in z.files if k.startswith('0|')]
    got = {a: {k: np.concatenate([z[f"{r['key']}|{k}"] for r in rs]) for k in fields} for a, rs in by.items()}
    out = []
    for (v, alpha), rs in by.items():
        g, h = got[v, alpha], got[v, 1.0]
        row = dict(variant=v, sit=rs[0]['sit'], x=rs[0]['x'], alpha=alpha)
        row.update({k: float(g[k].mean() / h[k].mean()) for k in fields if k.startswith('pv')})
        row.update(breach=float(g['breach'].mean()), breach_change=float(g['breach'].mean() - h['breach'].mean()), nine_never=float(np.isnan(g['nine']).mean()),
                   nine_never_change=float(np.isnan(g['nine']).mean() - np.isnan(h['nine']).mean()), unpaid=float(g['unpaid'].mean()), borrow=float(g['borrow'].mean()),
                   **{k: float(np.mean([r[k] for r in rs])) for k in ('wealth_deciles', 'wealth_rich', 'current_deciles', 'current_rich')}, best_line=max(r['best_line'] for r in rs))
        out.append(row)
    return out, meta


def table(head, body):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(v) for v in r) + ' |' for r in body] + ['']


def tables(rows):
    L = ['# 428c S4: the claims under each variant', '', 'Ratios are to the honest run of the same variant on the same paths; "now" is the current system. Both paces (x 10, 40) together.', '']
    span = lambda g, k, f='{:.3f}': f"{f.format(min(r[k] for r in g))} to {f.format(max(r[k] for r in g))}"
    pts = lambda g, k: f"{100 * min(r[k] for r in g):+.1f} to {100 * max(r[k] for r in g):+.1f}"
    order = [v for v in VARIANTS if any(r['variant'] == v for r in rows)]
    for sit in 'ab':
        here = [r for r in rows if r['sit'] == sit]
        if not here:
            continue
        L += [f'## Situation {sit}: (i) the state, over every alpha', '']
        body = []
        for v in order:
            g = [r for r in here if r['variant'] == v]
            h = [r for r in g if r['alpha'] == 1.0]
            body.append([v, span(g, 'pv_safe_300'), span(g, 'pv_safe_30'), span(h, 'breach', '{:.1%}'), pts(g, 'breach_change'), pts(g, 'nine_never_change'), f"{max(r['unpaid'] for r in g):.3f}", span(g, 'borrow', '{:.1%}')])
        L += table(['variant', 'PV 300y', 'PV 30y', 'honest breach', 'breach change, points', 'nine never change, points', 'worst unpaid', 'borrowing'], body)
        for key, title in (('wealth_rich', '(ii) and (iv): Rich List final wealth over honest'), ('wealth_deciles', '(ii) and (iv): deciles final wealth over honest'), ('current_rich', 'Rich List final wealth over the current system'),
                           ('current_deciles', 'deciles final wealth over the current system'), ('best_line', '(iii): the best-off line over honest')):
            al = sorted({r['alpha'] for r in here})
            L += [f'## Situation {sit}: {title} (x 10)', ''] + table(['variant'] + [f'{a:g}' for a in al], [[v] + [f"{next(r[key] for r in here if (r['variant'], r['alpha']) == (v, a) and r['x'] == min(q['x'] for q in here)):.4f}" for a in al] for v in order])
    return '\n'.join(L)


def merge():
    import csv
    rows, metas = [], []
    for p in sorted(q.parent for q in Path(ARGS.merge).glob('**/part.json')):
        r, m = pool_part(p)
        rows += [dict(x, lien=m['lien']) for x in r]
        metas.append(m)
    if not rows or (not any(m['smoke'] for m in metas) and sorted(m['part'] for m in metas) != list(range(len(PARTS)))):
        sys.exit(f'parts missing: found {sorted(m["part"] for m in metas)}')
    if len({m['lien'] for m in metas}) != 1:
        sys.exit('parts of both lien settings in one folder: merge one setting at a time')
    rows.sort(key=lambda r: (r['sit'], r['x'], r['variant'], r['alpha']))
    out = Path(ARGS.out)
    out.mkdir(parents=True, exist_ok=True)
    with (out / 'sensitivity.csv').open('w', newline='') as fh:
        wr = csv.DictWriter(fh, list(rows[0]))
        wr.writeheader()
        wr.writerows([{k: round(v, 6) if isinstance(v, float) else v for k, v in r.items()} for r in rows])
    (out / 'tables.md').write_text(tables(rows).replace('under each variant', f'under each variant, pension-gain lien {metas[0]["lien"]}', 1) + '\n')


if __name__ == '__main__':
    sys.path.insert(0, 'model')
    merge() if ARGS.merge else run()
