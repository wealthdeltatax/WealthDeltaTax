"""257c items 2 and 3: the council at 1,000 paths on further seeds, `results/255c-council-corrected/council.py` imported (its `one2` job, the graceful-slowdown measures, the council hook through `council_two.py`). NOTHING under `model/` changes.
  --item 2  P0 and G1 at the x and scenarios of 255c stage 2 (1.1%: x 2, 3, 4; 2.1%: x 4, 5, 6; none, A1, A2) on the seeds given by --seeds (indexes into SEEDS: 1 and 2 are 20261125 and 20261202; seed 20261118 is the 255c run, read from its results.json)
  --item 3  G2 (k 3) and G3 at x 3 (1.1%) and x 5 (2.1%), none, A1, A2, 1,000 paths, on the seeds given by --seeds (0, 1, 2)
s is the 255c value (solved at seed 1, x 5%, 1,000 paths, to the 237c growth measure): 68.6387 and 98.1654 percent of the yield, the 'low' overlap reading (share 0.1333).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/257c-robustness/rob_council.py --item 2 --seeds 1,2 --out DIR --workers 4"""
import sys, json, time, argparse, importlib.util, subprocess, os
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--item', type=int, required=True)
ap.add_argument('--seeds', default='1,2')
ap.add_argument('--out', default='results/257c-robustness/out')
ap.add_argument('--workers', type=int, default=2)
A = ap.parse_args()
os.makedirs(A.out, exist_ok=True)
SEEDS = (20261118, 20261125, 20261202)
_argv = sys.argv


def _load(name, path, argv):
    sys.argv = argv
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    sys.argv = _argv
    return m


CC = _load('cc', 'results/255c-council-corrected/council.py', ['x', '--workers', str(A.workers), '--out', A.out, '--big', '1000'])
ct, C, sw = CC.ct, CC.C, CC.sw
prev = json.load(open('results/255c-council-corrected/results.json'))
S_PCT = prev['reinvestment']['s_pct']                                              # the 255c s, as strings of the codes
NEAR = {int(k): v for k, v in prev['nearest_x'].items()}                           # {0: .., 1: [2, 3, 4], 2: [4, 5, 6]}
for c in (0, 1, 2):
    CC.PARAM[c] = float(S_PCT[str(c)])
SCEN = ('none', 'A1', 'A2')


def main():
    t0 = time.time()
    seeds = [SEEDS[int(i)] for i in A.seeds.split(',')]
    if A.item == 2:
        names, xmap = ('P0', 'G1'), {1: NEAR[1], 2: NEAR[2]}
    else:
        names, xmap = ('G2k3', 'G3'), {1: [3], 2: [5]}
    allres = {}
    for sd in seeds:
        sw.SEED = sd
        tag = f'big{sd}'
        CC.CTX[tag] = sw.setup('household', 1000)
        C.MODE['y'] = float(CC.CTX[tag][0].arm['inputs']['yreg']['mid'])
        jobs = [(n, c, x, adv, tag) for c in (1, 2) for n in names for x in xmap[c] for adv in SCEN]
        res = CC.run_jobs(jobs, A.out, f'item{A.item}_seed{sd}')
        for (n, c, x, adv, tg), m, _ in res:
            allres[f'{n}/c{c}/x{x}/{adv}/seed{sd}'] = dict(case=n, code=c, x=x, adv=adv, seed=sd, paths=1000, measures=m)
        del CC.CTX[tag]
        print(f'seed {sd}: {len(res)} jobs, {time.time() - t0:.0f} s', flush=True)
    json.dump(dict(item=A.item, commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), s_pct={c: CC.PARAM[c] for c in CC.PARAM}, seeds=seeds, names=names, x=xmap, schedule=sw.SPEC,
                   share_of_saving_that_is_yield=C.MODE['share'], seconds=round(time.time() - t0, 1), results=allres), open(f'{A.out}/council_item{A.item}.json', 'w'), indent=1, default=float)
    print(f'item {A.item} done: {len(allres)} runs, {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
