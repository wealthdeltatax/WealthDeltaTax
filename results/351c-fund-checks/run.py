"""351c item 3: the 339c `share_paid` restated. 339c's `share_paid` is the share of the claim the capped promise admits (`claim_admitted`, formerly `claim_paid`), not what the fund paid; the fund's own failure on the admitted claim (`unpaid`, U1) is separate.
This driver reruns 339c's capped points on its representative cells (fixed path, calm, own cost rule, levy N1, N2, N3 and the constant; first seed; 1,000 paths, 300 years) and prints, per cell and point, the admitted share beside the share net of the fund failure (`refc - U1`).
Run (Actions only): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/351c-fund-checks/run.py --workers {nproc} --out out [--smoke]. Writes out/fund-checks.json and out/tables.md."""
import sys, os, json, argparse, importlib.util, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--workers', '1'] + (['--smoke'] if ARGS.smoke else [])      # 339c's driver parses its own arguments at import; its stages sit under __main__
_s = importlib.util.spec_from_file_location('pr339', 'results/339c-promise-regimes/run.py')
PR = importlib.util.module_from_spec(_s)
sys.modules['pr339'] = PR
_s.loader.exec_module(PR)
sys.argv = _argv
PC, cs = PR.PC, PR.cs
IDS = ('capped_levy_q1_defer', 'capped_levy_q1_lost', 'capped_levy_q05_defer', 'capped_levy_q2_defer', 'capped_share_q05_defer')
PTS = [p for p in PR.POINTS if p['id'] in IDS]


def one(job):
    c, p = job
    r = PR.point(c, PR.SEEDS[0], p)
    return dict(sit=c['sit'], levy=c['levy'], id=p['id'], refund_fail=r['refund_fail'], capped=r.get('capped'))


def fmt(s):
    return '-' if not s else f"{s['median']:.4f} / {s['p90']:.4f} / {s['max']:.4f}"


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    cs.ARGS.horizon = PR.H
    cs.CTX.clear()
    cs.context(PR.SEEDS[0], cs.N_ALL)
    cases = [c for c in PC.cases() if c['path'] is None and c['adv'] == 'none' and c['rule'] == 'own' and c['levy'] in ('N1', 'N2', 'N3', 'constant')]
    cases = cases[:2] if ARGS.smoke else cases
    jobs = [(c, p) for c in cases for p in PTS]
    with mp.get_context('fork').Pool(max(1, min(ARGS.workers, len(jobs)))) as pool:
        rows = pool.map(one, jobs, chunksize=1)
    json.dump(rows, open(f'{ARGS.out}/fund-checks.json', 'w'), indent=1)
    md = ['| cell | point | refund-fail paths | share admitted (median / p90 / max) | share net of fund failure | worst year admitted | worst year net | paths partly unpaid |', '|---|---|---:|---|---|---|---|---:|']
    for r in rows:
        k = r['capped'] or {}
        md.append(f"| {r['sit']} {r['levy']} | {r['id']} | {r['refund_fail']} | {fmt(k.get('share_paid'))} | {fmt(k.get('share_admitted_net_of_failure'))} | {fmt(k.get('worst_year_share_paid'))} | {fmt(k.get('worst_year_share_net_of_failure'))} | {k.get('paths_partly_unpaid', '-')} |")
    open(f'{ARGS.out}/tables.md', 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md))


if __name__ == '__main__':
    main()
