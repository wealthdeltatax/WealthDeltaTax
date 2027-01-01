"""562c: the time charge each holder pays, not the difference. python -I results/562c-claim-ratios/charge_levels.py  (same paths and draws as the study)."""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import sim as S                                                        # noqa: E402
import study                                                           # noqa: E402

holders = [S.strategy('honest, declares once', k=0), S.strategy('honest, every 5 years', k=5), S.strategy('honest, every year', k=1), S.strategy('declares half, once', e=0.5)]
rows = []
for kind in study.KINDS:
    p = study.scenario(kind, 'area', {})
    V, d = study.paths_and_draws(p, 'score', 1000, 4)
    money, count = S.simulate(holders, V, d, p)
    for i, h in enumerate(holders):
        tax = (money['tax'][0, i] - money['refunds'][0, i] + money['fee_owner'][0, i]).mean()
        rows.append(dict(type=kind, holder=h['name'], tax_less_refunds_plus_fees=f'{tax:.3f}', **{f'charge_{c}': f"{money[f'charge_{c}'][0, i].mean():.3f}" for c in ('yearly', 'total', 'half')},
                         auction_ever=f"{count['ever'][i] / 4000:.2f}"))
with open(HERE / 'charge_levels.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
