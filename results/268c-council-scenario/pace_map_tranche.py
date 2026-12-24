"""359c part 1: the pace map under the tranche levy. One job = one row: a situation, a seed, an x and a net levy N (the tranche levy, % of GDP; K = N / 6.09 as results/299c-phased-design/run.py `NET_PER_K`).
It is 356c's `map_row` (results/268c-council-scenario/run.py) with the levy set to the tranche: the headline setting (`line_anchor` external, `line_growth` cohort, `promise_regime` backstop unlimited), horizon 300, 1,000 paths, scenario none, the council rule, and the pace carry (`pace_carry`) ON,
as the 350c study had it (356c's map did not state it and ran with the council default, carry off: the constant-levy rows are 356c's, not rerun). `--net 0` is the neutral check: the constant levy, carry off, i.e. 356c's own row, compared with the stored pace_map.csv.
Nothing under `model/` changes; with no `TRANCHE` set `results/268c-council-scenario/run.py` is what it was.
Run (Actions only): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/268c-council-scenario/pace_map_tranche.py --sit a --seed 20261118 --x 10 --net 1 --out out [--smoke]
Writes map_<sit>_<seed>_<x>_N<net>.json (the row, as 356c's plus levy, levy_net, carry, started_share)."""
import sys, json, argparse, csv
import importlib.util

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--sit', choices=('a', 'b'), required=True)
ap.add_argument('--seed', type=int, default=20261118)
ap.add_argument('--x', type=float, required=True)
ap.add_argument('--net', type=float, required=True, help='net tranche levy N, % of GDP (1, 2, 3); 0: the neutral check (constant levy, carry off)')
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
A = ap.parse_args()
NET_PER_K = 6.09                                                                  # as results/299c-phased-design/run.py: the mean unit gain of 293c (K x U = net levy)
_argv = sys.argv
sys.argv = ['x', '--stage', 'checks']                                             # the drivers parse their own arguments at import; their stages sit under __main__
_s = importlib.util.spec_from_file_location('lt', 'results/293c-corporate-levy-tranche/run.py')
lt = importlib.util.module_from_spec(_s)
sys.modules['lt'] = lt
_s.loader.exec_module(lt)
sys.argv = _argv
m = lt.m                                                                          # 268c's driver, one copy only
m.ARGS.horizon, m.ARGS.anchor, m.ARGS.lines, m.ARGS.promise = 300, 'external', 'cohort', 'backstop'
if A.smoke:
    m.N_ALL = m.N_SIDE = 40
if A.net:
    spec = dict(levy='tranche', K=A.net / NET_PER_K)
    m.TRANCHE = dict(levy=lt.levy_cfg(spec), theta=lambda th: lt.theta_for(spec, th), net=A.net, carry=True)
m.context(A.seed, m.N_ALL)
row = m.map_row(A.sit, A.seed, A.x)
json.dump(row, open(f'{A.out}/map_{A.sit}_{A.seed}_{A.x:g}_N{A.net:g}.json', 'w'))
if not A.net and not A.smoke:                                                     # neutral: 356c's stored row for this cell
    st = next(r for r in csv.DictReader(open('results/268c-council-scenario/pace_map.csv')) if r['sit'] == A.sit and int(r['seed']) == A.seed and float(r['x']) == A.x)
    mine = dict(six_median=row['years_six']['median'], six_p10=row['years_six']['p10'], six_p90=row['years_six']['p90'], six_never_pct=100 * row['never_six'], nine_never_pct=100 * row['never_nine'],
                political_failure_pct=100 * row['political_failure'], fund_failure_pct=100 * row['fund_failure'], gov_share_paths_pct=100 * row['gov_share_paths'])
    bad = {k: (v, st[k]) for k, v in mine.items() if abs(v - float(st[k])) > 1e-6}
    print('NEUTRAL', A.sit, A.seed, A.x, 'identical' if not bad else f'DIFFERENT {bad}')
    sys.exit(1 if bad else 0)
