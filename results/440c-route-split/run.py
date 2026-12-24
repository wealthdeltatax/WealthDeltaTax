"""440c S2: the route split as a range. What the valuation route mix (A, B, C, D) does to the headlines. ANALYSIS ONLY: nothing under model/ changes, no default or register row moves.
The mix is patched into the base here (V0 by route = wealth x share; in the household arm it applies to NON-PENSION wealth), as results/428c-declaration-thorough/sweep.py did. Three kinds of job, one kind to a process:
  honest   the fund and breach base of 436c (`uncapped` setting: proactive council at lag 1, `pension_gain_lien` on, tranche levy N1), every adult honest, 1,000 paths a seed: tax by period, the nine's completion year, fund, breach.
           x 10 and 34 (G2), and x 70 for the honest cells when the plan stays under 3 hours (`--x70`).
  zone     the tolerant zone on the five named mixes, 428c's setting (unreactive council, lien on): final wealth at first death against all-honest, at four alphas, with the current-system comparator;
           present value of receipts beside it. x 10 and 34.
  block    434c's household-arm block at ONE target (G3): receipts 8% of GDP, council-logistic shape, cap 1.0, wealth and income independent; the peak receipts beside it. 200 paths a seed as 434c, unreactive council.
Mixes: (f, sC, sD) = (fungible share of non-pension wealth, share of it self-declared, share of the rest self-declared); A = f(1-sC), B = (1-f)(1-sD), C = f sC, D = (1-f) sD.
  python -I results/440c-route-split/run.py --plan [--x70]                                  print the cells and the estimated wall time; run nothing
  python -I results/440c-route-split/run.py --check [--smoke]                              the register-mix honest cell against the stored base (results/436c-fund-rules/runs.csv, setting `uncapped`)
  python -I results/440c-route-split/run.py --kind honest|zone|block --part 0 --parts 4 --workers N --out DIR [--smoke] [--x70]
  python -I results/440c-route-split/run.py --merge FOLDER --out DIR                       (FOLDER holds the part folders; writes honest.csv zone.csv block.csv meta.json)"""
import argparse
import csv
import glob
import importlib.util
import json
import multiprocessing as mp
import resource
import sys
import time
from dataclasses import replace
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--kind', choices=('honest', 'zone', 'block'))
ap.add_argument('--part', type=int, default=0)
ap.add_argument('--parts', type=int, default=1)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--x70', action='store_true')
ap.add_argument('--plan', action='store_true')
ap.add_argument('--check', action='store_true')
ap.add_argument('--merge', default='')
ap.add_argument('--out', default='out')
ARGS = ap.parse_known_args()[0]                                    # known only: the test file imports this module under pytest

SITS, SEEDS = ('a', 'b'), (20261118, 20261125, 20261201)
XS = (10, 34)
BASE_RET = 4.74                                                    # I-D1a, the 436c cell's fund return
ALPHAS = (0.5, 0.9, 1.25, 2.0)                                     # the zone's alphas (S4's six without 0.1 and 1.1); 1.0 and the current system are always run
F_ONS, F_BIZ, F_REG = 0.22, 0.33, 0.58                             # ONS WAS 2020-22 (14 of 64); Wealth Tax Commission paper 1, Table 1 ((1.7 + 1.0) / 8.3); the register's A + C
SC_REG, SD_REG = 8 / 58, 17 / 42                                   # the register's own take-up of the self-declared routes
NAMED = ('register', 'ons', 'business', 'business_little', 'business_all')
MIXES = dict(register=(F_REG, SC_REG, SD_REG), ons=(F_ONS, SC_REG, SD_REG), business=(F_BIZ, SC_REG, SD_REG), business_little=(F_BIZ, 0.1, 0.1), business_all=(F_BIZ, 1.0, 1.0))
SWEEP = {f'biz_s{int(100 * s):03d}': (F_BIZ, s, s) for s in (0.0, 0.25, 0.5, 0.75)} | {'ons_s050': (F_ONS, 0.5, 0.5)}      # sC = sD at 0, .25, .5, .75 (0.1 and 1.0 are the two brackets above); one run at f 0.22
ALL = MIXES | SWEEP
LABELS = dict(register='Register (model today)', ons='UK household survey', business='UK with business wealth', business_little='UK, little self-declaring (bracket)',
              business_all='UK, all self-declared (bracket)', ons_s050='UK household survey, half self-declared', **{k: f'UK with business wealth, {k[-3:]}% self-declared' for k in SWEEP if k.startswith('biz')})
# measured cost, core-seconds a unit (sources in `plan`)
COST = dict(honest=53.0, zone=31.0, block=240.0)
CORES, LIMIT_H = 4, 3.0


def shares(name):
    f, sc, sd = ALL[name]
    return dict(A=f * (1 - sc), B=(1 - f) * (1 - sd), C=f * sc, D=(1 - f) * sd)


def jobs(kind, x70=False):
    if kind == 'honest':
        xs = XS + ((70,) if x70 else ())
        return [(m, s, x, d) for m in ALL for s in SITS for x in xs for d in SEEDS]
    if kind == 'zone':
        return [(m, s, x, d) for m in NAMED for s in SITS for x in XS for d in SEEDS]
    return [(m, s, 0, 0) for m in NAMED for s in SITS]                 # a block job runs the three seeds itself


def plan(x70=False):
    rows = []
    for kind in ('honest', 'zone', 'block'):
        n = len(jobs(kind, x70))
        per = {'honest': 1, 'zone': 6, 'block': 1}[kind]              # zone: current system, honest and four alphas a job
        core = n * per * COST[kind]                                          # a block job is one mix and one situation: three captures and the solve
        rows.append((kind, n, n * per, core / 60.0))
    return rows


def show_plan(x70):
    rows = plan(x70)
    print(f'{"kind":8}{"jobs":>6}{"runs":>7}{"core-min":>10}')
    for k, n, r, c in rows:
        print(f'{k:8}{n:>6}{r:>7}{c:>10.0f}')
    core = sum(r[3] for r in rows)
    print(f'total {core:.0f} core-minutes; on {CORES} cores in one job {core / CORES / 60:.1f} h; limit {LIMIT_H} h; x 70 honest cells {"in" if x70 else "out"}')
    print('honest: 53 s a cell-seed (427c cost run 50052714465, 1,000 paths, lag-1 council, lien on); zone: 31 core-s a run (428c S4 run 50056935011: 4 workers, 216 runs in 25 to 30 min);')
    print('block: ESTIMATE from 434c (run 50137441615: 402 cells, 26 min on 4 workers), to be replaced by the dry run')
    return core / CORES / 60


# ───────────────────────── the mix patch ─────────────────────────

MIX = [None]


def patch_mix():
    """R.shaped with the mix in force (MIX[0], shares as fractions; None: the register as the base carries it). One patch a process."""
    sys.path.insert(0, 'model')
    from model_v3.runner import runner as R
    if getattr(R.shaped, 'route_split', False):
        return R
    _shaped = R.shaped

    def shaped(ctx, theta, ratio):
        b = _shaped(ctx, theta, ratio)
        return b if MIX[0] is None else replace(b, V0={r: b.wealth * s for r, s in MIX[0].items()})
    shaped.route_split = True
    R.shaped = shaped
    return R


def load_module(name, path, argv=('x',)):
    old, sys.argv = sys.argv, list(argv)
    try:
        s = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(s)
        sys.modules[name] = m
        s.loader.exec_module(m)
    finally:
        sys.argv = old
    return m


# ───────────────────────── honest ─────────────────────────

FR = None
LAST = {}


def honest_load():
    """436c's driver (the base cell), its argparse run on defaults; the paths and years of this run set before its `load`."""
    global FR
    if FR is None:
        FR = load_module('fr436', 'results/436c-fund-rules/run.py')
        FR.PATHS, FR.H = (50, 120) if ARGS.smoke else (1000, 300)
        FR.load()
        run_built = FR.CS.run_built

        def keep(*a, **k):
            out = run_built(*a, **k)
            LAST['raw'], LAST['hk'] = out[0], out[1]
            return out
        FR.CS.run_built = keep
        patch_mix()
    return FR


def honest_cell(job):
    name, sit, x, seed = job
    fr = honest_load()
    t0 = time.time()
    MIX[0] = None if name == 'register' else shares(name)
    try:
        row = fr.cell(('uncapped', sit, x, BASE_RET, seed))
    finally:
        MIX[0] = None
    m1a = LAST['raw'].r['M1a']
    row.update(mix=name, wdt_1_30=float(m1a[:30].mean()), wdt_31_100=float(m1a[30:100].mean()), wdt_101_300=float(m1a[100:].mean()) if m1a.shape[0] > 100 else '', paths=fr.PATHS, wall_s=round(time.time() - t0, 1))
    return row


# ───────────────────────── zone ─────────────────────────

S4 = {}


def zone_load():
    """428c's S4 runner (population.py, measure.py and the headline driver under it), with the five named mixes known to measure.py."""
    if not S4:
        S = load_module('sensitivity428', 'results/428c-declaration-thorough/sensitivity.py')
        S.ARGS.smoke = ARGS.smoke
        P, M = S.load()
        for name, (f, sc, sd) in MIXES.items():
            M.MIXES[name] = None if name == 'register' else (f, sc, sd)
            S.SELF.setdefault(name, 0.0)                                     # S.one reads the arm's mix as the variant's name when it is in SELF
        ctx0, th = M.H.cs.context(SEEDS[0], M.H.cs.N_ALL)[:2]
        S.LABELS.extend(M.R.shaped(ctx0, th, M.H.PD.RATIO(M.H.PD.END_GBP)).labels)
        S4.update(S=S, P=P, M=M)
    return S4['S'], S4['P'], S4['M']


def zone_cell(job):
    """A mix at one seed: the current system, all-honest, then every adult at each alpha (opening basis at alpha), as 428c S4."""
    name, sit, x, seed = job
    S, P, M = zone_load()
    ctx0 = M.H.cs.context(seed, M.H.cs.N_ALL)[0]
    t0 = time.time()
    now = S.one(P, M, name, sit, x, seed, 1.0, S.LABELS, zero=True)[1][0]
    rows = []
    for alpha in (1.0,) + (ALPHAS[:1] if ARGS.smoke else ALPHAS):
        gov, net, _, w, rich = S.one(P, M, name, sit, x, seed, alpha, S.LABELS)
        net = net[0]
        if alpha == 1.0:
            hon = net
        r, c = (net / hon).mean(axis=(0, 1)), (net / now).mean(axis=(0, 1))
        mean = lambda v, lines: float((v[lines] * w[lines]).sum() / w[lines].sum())
        row = dict(mix=name, sit=sit, x=x, seed=seed, alpha=alpha, wealth_deciles=mean(r, ~rich), wealth_rich=mean(r, rich), best_line=float(r.max()), current_deciles=mean(c, ~rich), current_rich=mean(c, rich),
                   breach=float(gov['breach'].mean()), nine_median=float(sorted(gov['nine'])[len(gov['nine']) // 2]))
        row.update({k: float(v.mean()) for k, v in gov.items() if k.startswith('pv_')})
        rows.append(row)
    for r in rows:
        r['wall_s'] = round(time.time() - t0, 1)
    print('done zone', name, sit, x, seed, f'{time.time() - t0:.0f}s', flush=True)
    return rows


# ───────────────────────── block ─────────────────────────

BL = {}


def block_load():
    if not BL:
        m = load_module('ldw434', 'results/434c-ldw-household/run.py')
        m.PATHS = 20 if ARGS.smoke else 200
        m.load()
        patch_mix()
        BL['m'] = m
    return BL['m']


def block_cell(job):
    """A mix in one situation, three seeds captured, the council-logistic schedule at cap 1.0 solved for receipts 8% of GDP, independent wealth and income (434c's `run_schedule`, one job)."""
    name, sit, _, _ = job
    m = block_load()
    t0 = time.time()
    seeds = SEEDS[:1] if ARGS.smoke else SEEDS
    MIX[0] = None if name == 'register' else shares(name)
    try:
        S = [m.capture(sit, sd, m.PATHS) for sd in seeds]
    finally:
        MIX[0] = None
    HH = m.household(S[0])
    cells, _, grid = m.run_schedule(dict(set='main', sit=sit, shape='council_logistic', cap=1.0, tau_0=0.04, k=1.0, targets=(8.0,), lift=False), S, HH)
    c = cells[0]
    q = c['total']['share_hh']
    row = dict(mix=name, sit=sit, paths=m.PATHS, seeds=len(seeds), target=8.0, reached=c['reached'], scale=c['scale'], receipts=c['receipts'], receipts_by_seed=json.dumps(c['receipts_by_seed']), peak_receipts_seed1=c['peak_receipts_seed1'],
               block_hh_p10=q['p10'], block_hh_median=q['median'], block_hh_p90=q['p90'], block_adults_median=c['total']['share_adults']['median'], in_life_block_median=c['in_life']['share_hh']['median'],
               wall_s=round(time.time() - t0, 1))
    print('done block', name, sit, f"{row['wall_s']}s", flush=True)
    return row


# ───────────────────────── runs ─────────────────────────

def write(rows, path):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def check():
    """The register-mix honest cell against the stored base, to the digit (every measured field both rows hold)."""
    sit, x, seed = 'a', 34, SEEDS[0]
    row = honest_cell(('register', sit, x, seed))
    ref = next(r for r in csv.DictReader(open('results/436c-fund-rules/runs.csv', newline='')) if (r['setting'], r['situation'], int(r['x']), float(r['R']), int(r['seed'])) == ('uncapped', sit, x, BASE_RET, seed))
    skip = {'wall_s', 'rss_mb', 'paths', 'mix', 'setting', 'situation', 'x', 'R', 'seed', 'wdt_1_30', 'wdt_31_100', 'wdt_101_300'}
    bad = [(k, row[k], ref[k]) for k in ref if k not in skip and k in row and str(row[k]) != ref[k] and not _same(row[k], ref[k])]
    n = sum(1 for k in ref if k not in skip and k in row)
    print(f'check: {n} fields compared, {len(bad)} differ', bad[:5])
    if ARGS.smoke:
        print('smoke: 50 paths, the stored row has 1,000: the comparison is not meaningful, the check only ran')
        return
    if bad or n < 100:
        sys.exit('the register-mix cell does not reproduce the stored base')


def _same(a, b):
    try:
        return float(a) == float(b)
    except (TypeError, ValueError):
        return str(a) == str(b)


def main():
    if ARGS.plan:
        show_plan(ARGS.x70)
        return
    if ARGS.check:
        check()
        return
    out = Path(ARGS.out)
    out.mkdir(parents=True, exist_ok=True)
    if ARGS.merge:
        merge(Path(ARGS.merge), out)
        return
    fn = dict(honest=honest_cell, zone=zone_cell, block=block_cell)[ARGS.kind]
    todo = jobs(ARGS.kind, ARGS.x70)
    mine = todo[ARGS.part::ARGS.parts]
    if ARGS.smoke:
        mine = {'honest': [('register', 'a', 34, SEEDS[0]), ('business_all', 'a', 34, SEEDS[0])], 'zone': [('register', 'a', 10, SEEDS[0]), ('business', 'a', 10, SEEDS[0])], 'block': [('register', 'a', 0, 0), ('business', 'a', 0, 0)]}[ARGS.kind]
    if ARGS.workers > 1 and ARGS.kind != 'block':
        with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=8) as pool:
            rows = pool.map(fn, mine, chunksize=1)
    else:
        rows = [fn(j) for j in mine]
    if ARGS.kind == 'zone':
        rows = [r for rs in rows for r in rs]
    for r in rows:
        r['rss_mb'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024
    write(rows, out / f'{ARGS.kind}.csv')


def expected_rows(kind, x70=False):
    """Rows a kind writes: a job a row, except a zone job, which writes all-honest and each alpha (the current-system run is a comparator column, not a row)."""
    return len(jobs(kind, x70)) * {'honest': 1, 'zone': 1 + len(ALPHAS), 'block': 1}[kind]


def merge(src, out):
    meta = dict(brief='440c', paths_honest=1000, paths_block=200, seeds=SEEDS, xs=XS, alphas=ALPHAS, mixes={k: dict(zip(('f', 'sC', 'sD'), v), shares=shares(k)) for k, v in ALL.items()}, labels=LABELS, x70=ARGS.x70)
    for kind in ('honest', 'zone', 'block'):
        rows = [r for f in sorted(glob.glob(f'{src}/*/{kind}.csv')) for r in csv.DictReader(open(f, newline=''))]
        want = expected_rows(kind, ARGS.x70)
        if len(rows) != want:
            sys.exit(f'merge {kind}: {len(rows)} rows, {want} expected')
        write(rows, out / f'{kind}.csv')
        meta[f'rows_{kind}'] = len(rows)
    json.dump(meta, open(out / 'meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
