"""543c S1d (author, 2026-12-29): the state's side of S1c's central case, and the fee rule of WDT.md 4.7. ext.py's simulation, the same ratios, paths and draws.
Run from the repo root: python -I results/543c-declaration-envelope/state.py --out DIR [--workers N] [--smoke] (writes state.npz; state_tables.py reads it). design-ext.md has the choices."""
import argparse
import sys
from multiprocessing import get_context
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import ext as E                                                        # noqa: E402

RATES = (0.0474, 0.0175, 0.0)                                          # the fund's central real return, the state's borrowing, none
STATE = ('tax', 'refunds', 'net', 'fees', 'position')                  # levels; against ratio 1 every one is signed so that positive is better for the state


def cell(job):
    kind, strategy, pathset, ratios, npaths, reps = job
    p = dict(E.CENTRAL)
    V = E.paths_of(pathset, npaths)
    d = {}
    cost, *_, more = E.simulate(ratios, V, reps, strategy, E.SIGMA[kind][1], p, detail=d)
    shape = cost.shape
    one = int(np.argmin(abs(ratios - 1)))
    pv = lambda a, rate: ((1 + rate) ** -np.minimum(np.arange(E.T + 3), E.T + 1.0) @ a).reshape(shape) / p['size']
    before = pv(d['paid'] - d['refunded'] + d['fee_state'] + d['fee_owner'], E.DISC)
    assert np.allclose(before * p['size'], cost, atol=1e-9)             # the parts add up to S1c's cost
    after = pv(d['paid'] - d['refunded'] + d['fee_owner'], E.DISC)

    def stats(x):
        """x (ratios, paths, reps): mean, its standard error, 5th and 95th percentile over paths and draws, share of paths whose mean is above zero."""
        per_path = x.mean(axis=2)
        se = np.sqrt(x.var(axis=2).sum(axis=1) / reps) / per_path.shape[1] if pathset == 'hand' else per_path.std(axis=1) / np.sqrt(per_path.shape[1])
        flat = x.reshape(len(ratios), -1)
        return np.stack([per_path.mean(axis=1), se, np.quantile(flat, 0.05, axis=1), np.quantile(flat, 0.95, axis=1), (per_path > 1e-9).mean(axis=1)])

    out = dict(holder_before=stats(-(before - before[one])), holder_after=stats(-(after - after[one])))
    for i, rate in enumerate(RATES):
        tax, ref, fee = pv(d['paid'], rate), pv(d['refunded'], rate), pv(d['fee_state'], rate)
        level = dict(tax=tax, refunds=ref, net=tax - ref, fees=fee, position=tax - ref - fee)
        for n in STATE:
            sign = -1.0 if n in ('refunds', 'fees') else 1.0
            out[f'{n}|{i}|level'] = level[n].mean(axis=(1, 2))
            out[f'{n}|{i}|diff'] = stats(sign * (level[n] - level[n][one]))
        out[f'pv_valuations|{i}'] = pv(d['valuations'], rate) * p['size']      # a count, discounted
        out[f'line_position|{i}'] = level['position']
    out['valuations'] = d['valuations'].sum(axis=0).reshape(shape).mean(axis=(1, 2))
    return (kind, strategy, pathset), out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--smoke', action='store_true')
    a = ap.parse_args()
    E.self_check()
    ratios, npaths, hand_reps, sim_reps, kinds = E.RATIOS, 1000, 500, 4, list(E.SIGMA)
    if a.smoke:
        ratios, npaths, hand_reps, sim_reps, kinds = np.array([0.85, 1.0, 1.15, 1.5, 1.75]), 20, 10, 1, ['property']
    jobs = [(k, s, ps, ratios, npaths, hand_reps if ps == 'hand' else sim_reps) for k in kinds for s in E.STRATEGIES for ps in E.PATHSETS]
    out = {}
    with get_context('spawn').Pool(a.workers) as pool:
        for i, (key, res) in enumerate(pool.imap(cell, jobs), 1):
            out.update({'|'.join(key) + '|' + n: v for n, v in res.items()})   # line arrays are (ratios, paths, draws): state_tables.py pairs the two holders
            print(f'{i}/{len(jobs)} {key}', flush=True)
    Path(a.out).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(Path(a.out) / 'state.npz', ratios=ratios, **out)


if __name__ == '__main__':
    main()
