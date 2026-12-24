"""441c S2/S3: the death-phase timing sensitivity on the headline (the household arm), paired: the same paths and seeds at 6, 10 (the headline), 15 and 30 phases. Analysis only: no model change, no default moved.
The count is `switches.N_PHASE`, read by `phase_kw` on every run; the driver sets it for a cell and restores it (the 10 of the household arm is run 10's base: the 10-phase cell is run 10's C-arm row to the digit).
Cells: situations a, b x pace x 10, 30 (run 10's grid) x seeds 20261118, 20261125, 20261201 x phases 6, 10, 15, 30: 48 runs of run 10's arm C (proactive council lag 1, lien on, net), 1,000 paths, 300 years, through run 10's own `run_job`.
Added per run: the year's receipts and refunds as the run holds them (M1a, M1b, refunds, heir tax, the death settlement, % GDP: medians and means over paths; years 1 to 100 in series.csv) and their year-to-year swing (the 149c measure).
Block: the majority block at the 8% receipts target on 434c's driver (`results/434c-ldw-household/run.py`), with its PHASES set to the count: shapes council_logistic (cap 1.0) and proportional, a and b, 200 paths, three seeds.
  --part 0: the 30-phase runs (7.5 GB a run: one worker); --part 1: 6 and 10 phases; --part 2: 15 phases (two workers); --block: the block; --merge DIR; --list; --smoke (50 paths, 60 years)
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/140c-death-phases/run.py --part 1 --workers 4 --out out    (from the repo root)"""
import sys, os, csv, json, glob, time, argparse, resource, importlib.util, multiprocessing as mp
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--part', type=int, default=-1)
ap.add_argument('--block', action='store_true')
ap.add_argument('--merge', default='')
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--list', action='store_true')
ap.add_argument('--dry', action='store_true', help='the first 30-phase run at full size (time and memory)')
A_ = ap.parse_args()
PHASES, SITS, XS, SEEDS = (6, 10, 15, 30), ('a', 'b'), (10.0, 30.0), (20261118, 20261125, 20261201)
BASE_PHASES = 10
SERIES_YEARS = 100
SWING = ((5, 30), (31, 60), (61, 100))


def jobs():
    return [(n, s, x, d) for n in PHASES for s in SITS for x in XS for d in SEEDS]


def part_jobs(k):
    return [j for j in jobs() if (0 if j[0] == 30 else 2 if j[0] == 15 else 1) == k]           # 30 phases: 7.5 GB a run, one worker; 15: 6 GB, two workers; 6 and 10: four workers


R10 = None


def load():
    global R10, np, sw
    if R10 is not None:
        return
    sys.path.insert(0, 'model')
    out = Path(A_.out)
    (out / 'frag').mkdir(parents=True, exist_ok=True)
    old, sys.argv = sys.argv, ['x', '--confirm-full', '415c', '--out', str(out)] + (['--paths', '50', '--horizon', '60'] if A_.smoke else [])
    try:
        s = importlib.util.spec_from_file_location('run10', 'results/415c-run10/run.py')
        R10 = importlib.util.module_from_spec(s)
        sys.modules['run10'] = R10
        s.loader.exec_module(R10)
    finally:
        sys.argv = old
    np = R10.np
    from model_v3.runner import switches as sw_
    sw = sw_
    run_cell = R10.hl.run_cell

    def keep(*a, **k):
        res = run_cell(*a, **k)
        CAP[0] = res[0]
        return res
    R10.hl.run_cell = keep


CAP = [None]


def pcts(v, q):
    return float(np.percentile(np.asarray(v, float), q))


def receipts(raw, n):
    """The receipts and refunds as the run holds them, % of GDP: M1a, M1b (the model's net lines), the year's refunds, heir tax, death settlement, assessments; medians and means over paths by year (series) and the swing."""
    r, run = raw.r, raw.run
    gdp = np.asarray(r['gdp'], float)
    T = gdp.shape[0]
    pct = lambda v: 100.0 * np.asarray(v, float) / gdp
    S = dict(M1a=np.asarray(r['M1a'], float), M1b=np.asarray(r['M1b'], float), refund=pct(run['refund']), heir=pct(run['heir']), death_D=pct(run['death_D']), assessed=pct(run['assessed']))
    S['refund_share_of_assessed'] = np.where(np.abs(S['assessed']) > 1e-9, -S['refund'] / np.maximum(S['assessed'], 1e-9), 0.0)
    out, rows = {}, []
    for k, v in S.items():
        med, mean = np.median(v, axis=1), v.mean(axis=1)
        for y in range(1, min(SERIES_YEARS, T) + 1):
            rows.append((k, y, float(med[y - 1]), float(mean[y - 1])))
        for a, b in SWING:
            if b <= T:
                w = mean[a - 1:b]
                out[f'{k}_mean_w{a}_{b}'] = float(w.mean())
                out[f'{k}_swing_range_w{a}_{b}'] = float(w.max() - w.min())
                out[f'{k}_swing_sd_w{a}_{b}'] = float(np.std(np.diff(w)))
    return out, rows


def cell(job):
    n, sit, x, seed = job
    load()
    sw.N_PHASE = n
    t0 = time.time()
    try:
        j = R10.job('C', sit, x, seed, ctl=dict(R10.BASE_CTL), n=1000)
        row, arrays = R10.run_job(j)
        ex, series = receipts(CAP[0], n)
        lines = CAP[0].fl['net'].shape[1]
        if lines != len(CAP[0].base.labels) * n:
            raise RuntimeError(f'the phase count did not reach the kernel: {lines} lines for {n} phases')
    finally:
        sw.N_PHASE = BASE_PHASES
    row = dict(phases=n, situation=sit, pace=x, **{k: v for k, v in row.items() if k not in ('arm', 'job', 'sit', 'x')}, **ex, rss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)
    print('done', n, sit, x, seed, row['seconds'], 's', row['rss_mb'], 'MB', flush=True)
    return row, [(n, sit, x, seed, *s) for s in series]


def write(rows, path):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def block_run(n):
    """434c's driver at `n` phases, target 8%: the two shapes at cap 1.0, a and b, three seeds, 200 paths."""
    sys.path.insert(0, 'model')
    load()
    sw.N_PHASE = n
    s = importlib.util.spec_from_file_location(f'ldw{n}', 'results/434c-ldw-household/run.py')
    L = importlib.util.module_from_spec(s)
    old, sys.argv = sys.argv, ['x']
    try:
        s.loader.exec_module(L)
    finally:
        sys.argv = old
    L.PHASES = n
    H = L.load()
    seeds = H.SEEDS[:1] if A_.smoke else H.SEEDS
    paths = 20 if A_.smoke else L.PATHS
    todo = [dict(set='main', sit=sit, shape=sh, cap=1.0, tau_0=0.04, k=1.0, targets=(8.0,), lift=False) for sit in SITS for sh in ('council_logistic', 'proportional')]
    L.setups(SITS, seeds, paths)
    out = []
    for job in todo:
        cells, bills, head = L.run_schedule(job, *L.SETUPS[job['sit']])
        for c in cells:
            md = lambda q: q['median']
            out.append(dict(phases=n, sit=c['sit'], shape=c['shape'], cap=c['cap'], target=c['target'], scale=c['scale'], reached=c['reached'], peak_receipts_seed1=c['peak_receipts_seed1'], receipts=c['receipts'],
                            receipts_seed1=c['receipts_by_seed'][0], receipts_seed_min=min(c['receipts_by_seed']), receipts_seed_max=max(c['receipts_by_seed']),
                            block_hh=md(c['total']['share_hh']), block_adults=md(c['total']['share_adults']), block_hh_in_life=md(c['in_life']['share_hh']), block_hh_rho05=md(c['arms']['rho0.5']['total']['share_hh']),
                            block_hh_ons=md(c['arms']['ons']['total']['share_hh']), members_save_gbp=md(c['total']['gain_gbp']), others_pay_more_gbp=md(c['total']['pay_more_gbp'])))
    sw.N_PHASE = BASE_PHASES
    return out


def main():
    if A_.list:
        print(json.dumps(dict(runs=len(jobs()), part0=len(part_jobs(0)), part1=len(part_jobs(1)), part2=len(part_jobs(2)), phases=PHASES, paces=XS, seeds=SEEDS)))
        return
    out = Path(A_.out)
    out.mkdir(parents=True, exist_ok=True)
    if A_.merge:
        rows = [r for f in sorted(glob.glob(f'{A_.merge}/*/runs.csv')) for r in csv.DictReader(open(f, newline=''))]
        have = {(int(r['phases']), r['situation'], float(r['pace']), int(r['seed'])) for r in rows}
        miss = [j for j in jobs() if (j[0], j[1], j[2], j[3]) not in have]
        if miss or len(rows) != len(jobs()):
            sys.exit(f'merge: {len(rows)} runs of {len(jobs())}, {len(miss)} missing, e.g. {miss[:4]}')
        write(rows, out / 'runs.csv')
        sers = [r for f in sorted(glob.glob(f'{A_.merge}/*/series.csv')) for r in csv.reader(open(f, newline=''))]
        with open(out / 'series.csv', 'w', newline='') as fh:
            csv.writer(fh).writerows([('phases', 'situation', 'pace', 'seed', 'series', 'year', 'p50', 'mean')] + [r for r in sers if r and r[0] != 'phases'])
        blocks = [r for f in sorted(glob.glob(f'{A_.merge}/*/block.csv')) for r in csv.DictReader(open(f, newline=''))]
        if blocks:
            write(blocks, out / 'block.csv')
        json.dump(dict(brief='441c', runs=len(rows), phases=PHASES, paces=XS, seeds=SEEDS, base_phases=BASE_PHASES), open(out / 'meta.json', 'w'), indent=1)
        return
    if A_.block:
        rows = [r for n in PHASES for r in block_run(n)]
        write(rows, out / 'block.csv')
        return
    mine = part_jobs(A_.part)
    if A_.dry:
        mine = part_jobs(0)[:1]
    if A_.smoke:
        mine = [(n, 'a', 10.0, SEEDS[0]) for n in PHASES]
    if A_.workers > 1:
        with mp.get_context('fork').Pool(A_.workers, maxtasksperchild=1) as pool:
            res = pool.map(cell, mine, chunksize=1)
    else:
        res = [cell(j) for j in mine]
    write([r for r, _ in res], out / 'runs.csv')
    with open(out / 'series.csv', 'w', newline='') as fh:
        csv.writer(fh).writerows([('phases', 'situation', 'pace', 'seed', 'series', 'year', 'p50', 'mean')] + [s for _, ss in res for s in ss])


if __name__ == '__main__':
    main()
