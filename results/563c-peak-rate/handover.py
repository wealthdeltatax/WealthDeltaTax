"""563c S3: the handover's figure by fortune size. The value doubles, the bill leaves the holding, then the value falls by the same pounds it rose (to the start less the bill). Writes handover.csv.
  python -I results/563c-peak-rate/handover.py"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import holders as H                                                    # noqa: E402

rows = []
for size in (1.0, 10.0, 100.0, 1000.0):
    for rule in H.RULES:
        bill = H.walk([size, 2 * size], rule, 'cash', 'asset')[-1][0]
        held = 2 * size - bill
        paid, back, _, wealth = H.walk([size, 2 * size, 2 * size * (held - size) / held], rule, 'cash', 'asset')[-1]
        rows.append(dict(size=size, rule=rule, paid=paid, refunded=back, returned_share=back / paid, end_value=wealth))
        print(size, rule, f'{paid:.4g} {back:.4g} {100 * back / paid:.1f}% {wealth:.4g}')
H.write(HERE / 'handover.csv', rows)
