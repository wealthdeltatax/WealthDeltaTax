"""445c: the DR pool and the TP bond on the household arm (design.md). ANALYSIS ONLY: nothing under model/ changes.

Reuses 434c's machinery (results/434c-ldw-household/run.py): the headline capture, `walk`, the scale solver, the household constants. Per (situation, shape) job: the scales of 434c's receipts levels are
re-solved on seed 1 (434c's solved scales are not in the repo), every level is walked on the three seeds, and the per-line records are kept (artifact). Everything else is post-processing of those
records: no walk per setting. Idealised, as the guru ruled (G1 to G6): TP = net payers only; FS only as a bound check; the death phase is the only age proxy; no default on any switch.

  NPY_DISABLE_CPU_FEATURES=X86_V4 PYTHONPATH=model python -I results/445c-chambers/run.py --workers N --out DIR      (the run)
  ... --dry      one walk a situation (40 paths), the whole post-processing on it, timed, and the checks
  ... --smoke    20 paths, one seed, one level
Run from the repo root.
"""
import argparse
import csv
import gzip
import importlib.util
import json
import multiprocessing as mp
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location('ldw_household_run', HERE.parent / '434c-ldw-household' / 'run.py')
LH = importlib.util.module_from_spec(SPEC)
sys.modules['ldw_household_run'] = LH
SPEC.loader.exec_module(LH)

YEARS, PHASES = LH.YEARS, LH.PHASES
PERIODS = ((0, 10), (10, 20), (20, 30), (0, 30))                  # years 1-10, 11-20, 21-30, all 30: index 3 is 434c's bill
PERIOD_NAMES = ('y1-10', 'y11-20', 'y21-30', 'y1-30')
SHAPES = ('council_logistic', 'proportional')                     # 434c's two shapes, cap 1.0
TARGETS = (3.0, 5.0, 8.0, 12.0, 31.13)                            # receipts % of GDP; 31.13 is unreachable and returns the peak
CUTS = (0.0, 500.0, 2000.0, 5000.0)                               # materiality cut, pounds a year an adult (assumption)
FLAT = (0.10, 0.25, 0.50, 1.00)
S0 = (0.0, 500.0, 2000.0, 5000.0)
FLOORS = (50e3, 250e3, 1e6, 5e6)
BS = (0.0, 0.005, 0.01, 0.02, 0.05, 0.10, 0.20)
US = (0.0, 0.25, 0.50)
SAFE = (0.0, 0.01, 0.02)
CASHES = ('strict', 'loose')
BASE_C, BASE_H = 1, 30                                            # the grid's cooling-off and holding horizon (years); the sensitivity slice varies them
SLICE_C, SLICE_H = (1, 3, 5), (10, 30)
QS = (0.10, 0.25, 0.33, 0.50)                                     # control share of TP in the flood test
FS_F = (0.0, 0.001)                                               # G1: the bound check, f of adults taken from the pool pro rata
CORNERS = [dict(floor=f, b=b, u=0.0, safe=0.01, cash=c, c=BASE_C, H=BASE_H) for f in (50e3, 1e6, 5e6) for b in (0.0, 0.05) for c in CASHES]
ARMS_CHECK = ('rho0.6', 'ons')                                    # other joint weights, TP empty only


# ───────────── pure post-processing (tested without a walk) ─────────────

def weights(J, aph):
    """Adults' weight of each type (income decile x line), summing to one."""
    a = np.asarray(J, float) * np.asarray(aph, float)[None, :]
    return a / a.sum()


def positions(sav, aph, B):
    """Net position a year of one adult (10, L, P): the household's saving over its adults less the line's bill an adult. B (L, P) in pounds an adult a year."""
    return (np.asarray(sav, float) / 1.0)[:, None, None] / np.asarray(aph, float)[None, :, None] - np.asarray(B, float)[None]


def bond_of(floor, b, u, W):
    """The bond of each line (L,): max(floor, b x stated net worth), stated = (1 - u) x true."""
    return np.maximum(floor, b * (1.0 - u) * np.asarray(W, float))


def tp_join(pos, R, W, cashcap, floor, b, u, safe, cash, c, H):
    """G3, idealised: only net payers join. A type (decile x line x path) joins if it is a net payer, can fund the bond (strict: the line's non-pension net financial wealth; loose: any), and its stake
    over the years after the cooling-off beats the carry over the whole holding: |position| x (H - c) > bond x max(r - safe, 0) x H. Returns the mask (10, L, P) and the bond (L,)."""
    bond = bond_of(floor, b, u, W)
    fund = (bond <= cashcap) if cash == 'strict' else np.ones_like(bond, bool)
    cost = bond[:, None] * np.maximum(R - safe, 0.0) * H                               # (L, P)
    gain = (-pos) * max(H - c, 0)
    return (pos < 0) & (gain > cost[None]) & fund[None, :, None], bond


def accept(stake, kind, x):
    """Acceptance probability of a serving DR member by the stake |position|: flat x, step at x (accept if stake >= x), logistic centred at x with width x/2 (x = 0: everyone)."""
    if kind == 'flat':
        return np.full_like(stake, x, dtype=float)
    if x == 0.0:
        return np.ones_like(stake, dtype=float)
    if kind == 'step':
        return (stake >= x).astype(float)
    return 1.0 / (1.0 + np.exp(-(stake - x) / (x / 2.0)))


def ratio(num, den):
    with np.errstate(divide='ignore', invalid='ignore'):
        return np.where(den > 0, num / np.where(den > 0, den, 1.0), np.nan)


def dr_measures(Wad, pos, join, cuts=CUTS):
    """The DR pool (adults not in TP), per path (P,): size, beneficiary share with each materiality cut, mean gain and mean loss (pounds a year)."""
    pool = Wad[:, :, None] * (~join)
    n = pool.sum(axis=(0, 1))
    out = dict(pool_size=n)
    for m in cuts:
        ben = pool * (pos > m)
        out[f'ben_share@{m:g}'] = ratio(ben.sum(axis=(0, 1)), n)
    ben = pool * (pos > 0)
    out['mean_gain'] = ratio((ben * pos).sum(axis=(0, 1)), ben.sum(axis=(0, 1)))
    los = pool * (pos <= 0)
    out['mean_loss'] = ratio((los * -pos).sum(axis=(0, 1)), los.sum(axis=(0, 1)))
    return out


def dr_serving(Wad, pos, join, kind, x, cuts=CUTS):
    """Serving members: pool weighted by the acceptance of their stake. Returns per path: the beneficiary share of the serving (each cut), of the pool, their difference, the serving share of the
    pool, and the serving members' mean gain."""
    pool = Wad[:, :, None] * (~join)
    a = accept(np.abs(pos), kind, x)
    srv = pool * a
    out = dict(serving_share_of_pool=ratio(srv.sum(axis=(0, 1)), pool.sum(axis=(0, 1))))
    for m in cuts:
        s = ratio((srv * (pos > m)).sum(axis=(0, 1)), srv.sum(axis=(0, 1)))
        p = ratio((pool * (pos > m)).sum(axis=(0, 1)), pool.sum(axis=(0, 1)))
        out[f'serving_ben@{m:g}'] = s
        out[f'selection@{m:g}'] = s - p
    sb = srv * (pos > 0)
    out['serving_mean_gain'] = ratio((sb * pos).sum(axis=(0, 1)), sb.sum(axis=(0, 1)))
    return out


def tp_measures(Wad, pos, B, join, bond, cost_year, N_adults):
    """TP per path: size (share of adults), share of WDT receipts, mean stake of a member (pounds a year), the members' mean carry (pounds a year), their mean bond, the share who are net beneficiaries
    (zero by the join rule: a check) and the persons."""
    w = Wad[:, :, None] * join
    n = w.sum(axis=(0, 1))
    rec = Wad[:, :, None] * B[None]
    return dict(tp_size=n, tp_persons=n * N_adults, tp_rev_share=ratio((w * B[None]).sum(axis=(0, 1)), rec.sum(axis=(0, 1))),
                tp_mean_stake=ratio((w * -pos).sum(axis=(0, 1)), n), tp_mean_carry=ratio((w * cost_year[None]).sum(axis=(0, 1)), n),
                tp_mean_bond=ratio((w * bond[None, :, None]).sum(axis=(0, 1)), n), tp_net_beneficiary_share=ratio((w * (pos > 0)).sum(axis=(0, 1)), n))


def flood(tp_persons, mean_bond, W, cashcap, R, safe, cash, bill, q):
    """One third party funds seats to hold a share q of TP: seats = q/(1-q) x TP persons, capital = seats x bond. A line can fund it if one of its adults can (strict: cash; loose: wealth); its carry is
    capital x max(r - safe, 0) a year against that line's own annual WDT bill. Per path: the capital, the lines able, the lines for which carry < bill, deterrent (no line has carry below its bill)."""
    cap = q / (1 - q) * tp_persons * mean_bond                                         # (P,)
    lim = (cashcap if cash == 'strict' else np.asarray(W, float))[:, None]
    able = cap[None] <= lim
    carry = cap[None] * np.maximum(R - safe, 0.0)
    cheap = able & (carry < bill)
    bad = np.isnan(cap)
    return dict(flood_capital=cap, flood_lines_able=np.where(bad, np.nan, able.sum(axis=0)), flood_lines_cheap=np.where(bad, np.nan, cheap.sum(axis=0)),
                flood_deterrent=np.where(bad, np.nan, (~cheap.any(axis=0)).astype(float)))


def fs_bound(Wad, pos, join, f, cuts=CUTS):
    """G1: FS (the second chamber) is not drawn from the arm. The bound check takes f of adults out of the pool pro rata: the pool's shares must not move. Any FS member who would sit in TP leaves TP:
    at most f of adults, so TP's size is within f of the figure without it. Returns the pool's measures with f taken out."""
    pool = Wad[:, :, None] * (~join)
    keep = 1.0 - f / np.maximum(pool.sum(axis=(0, 1)), 1e-300)                         # (P,) the pool's remaining fraction
    n = pool.sum(axis=(0, 1)) * keep
    out = dict(pool_size=n)
    for m in cuts:
        out[f'ben_share@{m:g}'] = ratio((pool * keep * (pos > m)).sum(axis=(0, 1)), n)
    return out


# ───────────── aggregation and rows ─────────────

def agg(x, seed_id, nseed):
    """Mean over the paths, p10 and p90 over the paths, and the three seed means."""
    x = np.asarray(x, float)
    if np.all(np.isnan(x)):
        return dict(mean=None, p10=None, p90=None, **{f's{i + 1}': None for i in range(nseed)})
    r = dict(mean=float(np.nanmean(x)), p10=float(np.nanpercentile(x, 10)), p90=float(np.nanpercentile(x, 90)))
    for i in range(nseed):
        v = x[seed_id == i]
        r[f's{i + 1}'] = None if np.all(np.isnan(v)) else float(np.nanmean(v))
    return r


class Rows:
    def __init__(self, base, seed_id, nseed):
        self.base, self.seed_id, self.nseed, self.rows = base, seed_id, nseed, []

    def add(self, table, meas, **sw):
        for k, v in meas.items():
            self.rows.append(dict(self.base, table=table, measure=k, **sw, **agg(v, self.seed_id, self.nseed)))


# ───────────── one cell: the records of a level -> every table ─────────────

def cell_tables(rec, K, base, seed_id, nseed, grid=True):
    """rec: B (4, L, P) the line's bill an adult a year by period (pounds, mean over the ten death phases), Bph (PH, L, P) by phase (all 30 years), R (L, P) the line's mean growth of wealth.
    K: the arm's constants (Wad by arm, aph, sav, W, cashcap, N_adults). Returns the rows of every table for this (situation, shape, level)."""
    R_ = Rows(base, seed_id, nseed)
    B, Bph, R = rec['B'], rec['Bph'], rec['R']
    Wad, W, cashcap = K['Wad']['independent'], K['W'], K['cashcap']
    pos = positions(K['sav'], K['aph'], B[3])
    none = np.zeros(pos.shape, bool)
    # the receipts check and the TP-empty DR pool
    R_.add('dr', dr_measures(Wad, pos, none), tp='empty')
    for f in FS_F:
        R_.add('fs_check', fs_bound(Wad, pos, none, f), tp='empty', f=f)
    for arm in ARMS_CHECK:
        R_.add('dr_arm', dr_measures(K['Wad'][arm], pos, none), tp='empty', arm=arm)
    for kind, xs in (('flat', FLAT), ('step', S0), ('logistic', S0)):
        for x in xs:
            R_.add('dr_accept', dr_serving(Wad, pos, none, kind, x), tp='empty', acc=kind, x=x)
    for p, name in enumerate(PERIOD_NAMES[:3]):                                         # G6: the pool's beneficiary share by period (the walk's bands)
        R_.add('dr_path', dr_measures(Wad, positions(K['sav'], K['aph'], B[p]), none), tp='empty', period=name)
    # the phase layer (the age proxy): the pool's composition by phase, TP empty
    wph = Wad[:, :, None, None] / PHASES
    pph = K['sav'][:, None, None, None] / K['aph'][None, :, None, None] - Bph.transpose(1, 0, 2)[None]       # (10, L, PH, P)
    for ph in range(PHASES):
        sh = ratio(((Wad[:, :, None] * (pph[:, :, ph] > 0))).sum(axis=(0, 1)), Wad.sum() * np.ones(pph.shape[-1]))
        R_.add('dr_phase', dict(ben_share_of_all_adults=sh, phase_mean_bill=(Wad.sum(axis=0)[:, None] * Bph[ph]).sum(axis=0)), tp='empty', phase=ph + 1)
    ben_ph = (wph * (pph > 0)).sum(axis=(0, 1, 2))
    R_.add('dr_phase', dict(ben_share_phase_resolved=ben_ph), tp='empty', phase=0)      # the same pool at (line x decile x phase) types, against the phase-mean figure in `dr`
    # by line
    wl = Wad.sum(axis=0)
    for l in range(len(wl)):
        R_.add('line', dict(bill_gbp=B[3][l], ben_share_of_line=ratio((Wad[:, l, None] * (pos[:, l] > 0)).sum(axis=0), Wad[:, l].sum() * np.ones(B.shape[-1]))), line=K['labels'][l])
    # TP
    def tp_rows(setting, tag):
        c, H = setting['c'], setting['H']
        join, bond = tp_join(pos, R, W, cashcap, setting['floor'], setting['b'], setting['u'], setting['safe'], setting['cash'], c, H)
        cost_year = bond[:, None] * np.maximum(R - setting['safe'], 0.0)
        sw = dict(floor=setting['floor'], b=setting['b'], u=setting['u'], safe=setting['safe'], cash=setting['cash'], c=c, H=H)
        m = tp_measures(Wad, pos, B[3], join, bond, cost_year, K['N_adults'])
        d = dr_measures(Wad, pos, join)
        meas = dict(m, **{f'pool_{k}': v for k, v in d.items()})
        for q in QS:
            fl = flood(m['tp_persons'], m['tp_mean_bond'], W, cashcap, R, setting['safe'], setting['cash'], B[3], q)
            meas.update({f'{k}@q{q:g}': v for k, v in fl.items()})
        R_.add(tag, meas, **sw)
        return join, sw
    if grid:
        for floor in FLOORS:
            for b in BS:
                for u in US:
                    for safe in SAFE:
                        for cash in CASHES:
                            tp_rows(dict(floor=floor, b=b, u=u, safe=safe, cash=cash, c=BASE_C, H=BASE_H), 'tp_grid')
        for c in SLICE_C:                                                               # the cooling-off and horizon slice at the corners
            for H in SLICE_H:
                for s in CORNERS:
                    tp_rows(dict(s, c=c, H=H), 'tp_slice')
    for s in CORNERS:                                                                   # DR with TP in, at the corners: acceptance and the path reading
        join, sw = tp_rows(s, 'tp_corner')
        for kind, xs in (('flat', FLAT), ('step', S0), ('logistic', S0)):
            for x in xs:
                R_.add('dr_accept', dr_serving(Wad, pos, join, kind, x), acc=kind, x=x, tp='corner', **sw)
        for p, name in enumerate(PERIOD_NAMES[:3]):
            R_.add('dr_path', dr_measures(Wad, positions(K['sav'], K['aph'], B[p]), join), tp='corner', period=name, **sw)
    return R_.rows


# ───────────── walks and records ─────────────

def reduce_walk(S, w):
    """The records of one walk: B (4, L, P) the bill an adult a year (pounds, base-year terms) by period, mean over the ten death phases; Bph (PH, L, P) by phase over the 30 years; R (L, P) the line's
    mean growth of wealth (the walk's change in wealth over its start-of-year wealth; the carry's return)."""
    L, P = S.L, S.P
    c = 1e6 * (w['cash'] / w['idx'][:, None, :]).reshape(YEARS, PHASES, L, P)
    B = np.stack([c[a:b].mean(axis=(0, 1)) for a, b in PERIODS])
    Bph = c.mean(axis=0)
    d = np.asarray(w['delta']).reshape(YEARS, PHASES, L, P)
    w0 = np.asarray(w['w0']).reshape(YEARS, PHASES, L, P)
    r = np.where(w0 > 0, d / np.where(w0 > 0, w0, 1.0), 0.0)
    R = np.clip(r, -1.0, 1.0).mean(axis=(0, 1))
    return dict(B=B.astype(np.float32), Bph=Bph.astype(np.float32), R=R.astype(np.float32))


def cat(recs):
    return {k: np.concatenate([r[k] for r in recs], axis=-1) for k in recs[0]}


def constants(S, HH):
    """The arm's constants for the post-processing (pounds an adult; N_adults the number of adults)."""
    import csv as _csv
    nf = {}
    for r in _csv.DictReader(open('data/country-packs/GBR/decile_composition.csv')):
        if r['class'] == 'net_financial':
            nf[r['decile']] = float(r['value']) / 100.0
    W = 1e6 * np.asarray(HH.wealth, float)
    share = np.array([max(0.0, nf[l if l in nf else 'D10']) for l in HH.labels])
    ad = np.asarray(S[0].base.adults_k, float)
    return dict(Wad={a: weights(HH.J[a], HH.aph) for a in ('independent',) + ARMS_CHECK}, aph=HH.aph, sav=HH.sav, W=W, cashcap=share * W, labels=list(HH.labels), N_adults=1e3 * float(ad.sum()))


def level_job(job):
    t = time.time()
    S, HH = LH.SETUPS[job['sit']]
    K = constants(S, HH)
    f = LH.shape_f(job['shape'], float(HH.wealth.min()))
    rate = lambda s: LH.rate_of(f, s, 1.0)
    walks = 0
    if job.get('scale') is not None:
        sol, seen = {job['targets'][0]: dict(scale=job['scale'], got=None, reached=True)}, {}
    else:
        def rec(s):
            nonlocal walks
            walks += 1
            return LH.receipts(S[0], LH.walk(S[0], rate(s)))
        sol, seen = LH.solve(rec, job['targets'], LH.grid_of(job['shape'], 1.0))
    tsolve = time.time() - t
    rows, records, levels, done = [], {}, [], {}
    peak = max(seen, key=seen.get) if seen else None
    nseed = len(S)
    for tg, v in sol.items():
        sc = v['scale']
        label = 'peak' if (tg == max(sol) and not v['reached']) else f'{tg:g}'
        if sc not in done:
            recs, rcpt = [], []
            for s in S:
                w = LH.walk(s, rate(sc), heir=1.0)
                walks += 1
                rcpt.append(LH.receipts(s, w))
                recs.append(reduce_walk(s, w))
            done[sc] = (cat(recs), rcpt)
        r, rcpt = done[sc]
        seed_id = np.concatenate([np.full(S[0].P, i) for i in range(nseed)])
        base = dict(sit=job['sit'], shape=job['shape'], level=label, scale=sc)
        rows += cell_tables(r, K, base, seed_id, nseed, grid=job.get('grid', True))
        levels.append(dict(sit=job['sit'], shape=job['shape'], level=label, target=tg, scale=sc, reached=v['reached'], seed1_receipts=v['got'], receipts_by_seed=rcpt, receipts_mean=float(np.mean(rcpt))))
        records[f"{job['sit']}|{job['shape']}|{label}"] = r
    print(f"{job['sit']} {job['shape']}: {len(levels)} levels, {walks} walks, solve {tsolve:.0f}s, total {time.time() - t:.0f}s, {len(rows)} rows", flush=True)
    return dict(rows=rows, records=records, levels=levels, grid=[[s, seen[s]] for s in sorted(seen)], peak=peak, walks=walks, secs=time.time() - t)


# ───────────── checks ─────────────

def check_arrays(K, rec):
    """The driver's checks on records: the DR pool with TP empty equals 434c's `share_adults` (to 1e-9), flat acceptance of 100% equals the pool, the FS bound check does not move the pool, only net
    payers are in TP."""
    B = rec['B'][3]
    HHJ = None
    pos = positions(K['sav'], K['aph'], B)
    Wad = K['Wad']['independent']
    none = np.zeros(pos.shape, bool)
    ours = dr_measures(Wad, pos, none)['ben_share@0']
    J = Wad / K['aph'][None, :]                                                          # 434c's joint household weights up to scale: weights() re-multiplies by aph
    ref = LH.block(J / J.sum(), K['aph'], K['sav'], B, np.ones(10), np.ones(10), full=False)['share_adults']
    out = dict(tp_empty_equals_434c_share_adults=float(np.nanmax(np.abs(ours - ref))))
    flat = dr_serving(Wad, pos, none, 'flat', 1.0)
    out['flat_100_equals_pool'] = float(np.nanmax(np.abs(flat['serving_ben@0'] - ours)))
    fs = max(float(np.nanmax(np.abs(fs_bound(Wad, pos, none, f)[k] - dr_measures(Wad, pos, none)[k]))) for f in FS_F for k in ('ben_share@0', 'ben_share@2000'))
    out['fs_bound_moves_pool'] = fs
    join, _ = tp_join(pos, rec['R'], K['W'], K['cashcap'], 50e3, 0.0, 0.0, 0.0, 'loose', 1, 30)
    out['tp_has_net_beneficiary'] = float(np.max(join & (pos >= 0)))
    return out


# ───────────── main ─────────────

def jobs(smoke=False):
    return [dict(sit=s, shape=sh, targets=(8.0,) if smoke else TARGETS) for s in LH.SITS for sh in SHAPES]


def write(out, results, meta):
    out.mkdir(parents=True, exist_ok=True)
    rows = [r for x in results for r in x['rows']]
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
    levels = [l for x in results for l in x['levels']]
    json.dump(dict(meta=meta, levels=levels, grids=[dict(grid=x['grid'], peak=x['peak']) for x in results]), open(out / 'results.json', 'w'), indent=1)
    np.savez_compressed(out / 'records.npz', **{f'{k}|{q}': v for x in results for k, rec in x['records'].items() for q, v in rec.items()})
    return len(rows)


def main(args):
    t0 = time.time()
    H = LH.load()
    seeds = H.SEEDS[:1] if (args.smoke or args.dry) else H.SEEDS
    paths = 20 if args.smoke else (40 if args.dry else LH.PATHS)
    out = Path(args.out)
    todo = jobs(args.smoke)
    if args.dry:
        todo = [dict(j, targets=(8.0,), scale=1.0, grid=True) for j in todo]
    LH.setups(sorted({j['sit'] for j in todo}), seeds, paths)
    print(f'captures done in {time.time() - t0:.0f}s ({len(seeds)} seeds, {paths} paths)', flush=True)
    with mp.get_context('fork').Pool(max(1, min(args.workers, len(todo)))) as pool:
        results = pool.map(level_job, todo, chunksize=1)
    checks = {}
    for x in results:
        for key, rec in x['records'].items():
            sit = key.split('|')[0]
            S, HH = LH.SETUPS[sit]
            checks[key] = check_arrays(constants(S, HH), rec)
    ok = all(v['tp_empty_equals_434c_share_adults'] < 1e-9 and v['flat_100_equals_pool'] < 1e-9 and v['fs_bound_moves_pool'] < 1e-9 and v['tp_has_net_beneficiary'] == 0 for v in checks.values())
    S, HH = LH.SETUPS[todo[0]['sit']]
    meta = dict(paths=paths, seeds=list(seeds), labels=HH.labels, wealth_gbp_per_adult=(1e6 * HH.wealth).tolist(), checks=checks, checks_ok=ok, dry=args.dry, smoke=args.smoke,
                walks={f"{x['levels'][0]['sit']}|{x['levels'][0]['shape']}": x['walks'] for x in results}, secs={f"{x['levels'][0]['sit']}|{x['levels'][0]['shape']}": x['secs'] for x in results})
    n = write(out, results, meta)
    if not (args.dry or args.smoke):
        import tables
        (out / 'tables.md').write_text(tables.render(out))
    print(f'{n} rows, checks {"ok" if ok else "FAILED"}, done in {time.time() - t0:.0f}s', flush=True)
    print(json.dumps(checks, indent=1))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    sys.path.insert(0, str(HERE))
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='out')
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--dry', action='store_true')
    ap.add_argument('--smoke', action='store_true')
    main(ap.parse_args())
