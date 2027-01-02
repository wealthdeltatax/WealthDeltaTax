"""565c S1, the smallest case: can one gift reach several recipients with no model change? Runs the lever `top_gift` (503c) through run.py at rough size (20 paths) for 1 to 10,000 recipients and reads what moved. ANALYSIS ONLY.
  PYTHONPATH=model python -I results/565c-giving/smallest.py --out DIR"""
import argparse
import json
import os
import sys
from pathlib import Path

os.environ.setdefault('NPY_DISABLE_CPU_FEATURES', 'X86_V4')
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'model'))
from model_v3 import run as R                                          # noqa: E402
from model_v3.runner import transfers as tx                            # noqa: E402


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True)
    a = p.parse_args()
    split, move, seen = tx.split, tx.move, {}

    def spy_split(base, x):
        b, plan = split(base, x)
        d, r = [i for i, _ in plan['pairs']], [j for _, j in plan['pairs']]
        seen.update(donors_k=float(b.adults_k[d].sum()), recipients_k=float(b.adults_k[r].sum()), adults_before_k=float(base.adults_k.sum()), adults_after_k=float(b.adults_k.sum()),
                    wealth_before_bn=float(base.wealth_bn.sum()), wealth_after_bn=float(b.wealth_bn.sum()), adults=b.adults_k, lines=len(b.labels), pairs=plan['pairs'])
        return b, plan

    def spy_move(q, plan, L, t):
        q1, net = move(q, plan, L, t)
        if t == 1 and 'given_bn' not in seen:
            bn = lambda ids: sum(float((net[i::L] * seen['adults'][i]).mean()) for i in ids)      # net: millions per adult; adults in thousands
            seen.update(given_bn=-bn([d for d, _ in plan['pairs']]), received_bn=bn([r for _, r in plan['pairs']]))
        return q1, net
    tx.split, tx.move = spy_split, spy_move
    print('| recipients per giver | givers, thousand | recipients, thousand | given in year 1, GBP bn | received, GBP bn | adults unchanged | wealth unchanged |\n|---|---|---|---|---|---|---|')
    for n in (1, 10, 100, 10000):
        seen.clear()
        gift = json.dumps(dict(share=10, to=n, every='once', wealth=0.001))
        R.main(['--size', 'rough', '--out', str(Path(a.out) / f'n{n}'), '--lever', f'top_gift={gift}', '--fund', 'waterfall', '--replacement', 'income_tax,nics,vat', '--grid-point', '0.04,0.7,1,0.5'])
        s = seen
        print(f"ROW | {n} | {s['donors_k']:.4g} | {s['recipients_k']:.4g} | {s['given_bn']:.4g} | {s['received_bn']:.4g} | {abs(s['adults_after_k'] - s['adults_before_k']) < 1e-6} | {abs(s['wealth_after_bn'] - s['wealth_before_bn']) < 1e-6} |", flush=True)


if __name__ == '__main__':
    main()
