"""Compare two dumps of dump.py: python -I compare.py OLD.json NEW.json OUT.csv. One row per array that moved: the mean over its values, old and new, the change, and the largest single change in relative terms."""
import csv, json, sys
import numpy as np
o, n = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
rows = []
for k in o:
    a, b = np.array(o[k], float), np.array(n[k], float)
    if np.array_equal(a, b, equal_nan=True): continue
    d = np.abs(b - a); scale = np.maximum(np.abs(a), 1e-12)
    seed, oid, key = k.split('|')
    rows.append([seed, oid, key, int((d > 0).sum()), a.size, float(np.nanmean(a)), float(np.nanmean(b)), float(np.nanmean(b) - np.nanmean(a)), float(np.nanmax(d / scale)), float(np.nanmax(d))])
w = csv.writer(open(sys.argv[3], 'w', newline='')); w.writerow(['seed', 'id', 'key', 'values_moved', 'values', 'mean_old', 'mean_new', 'mean_change', 'max_relative_change', 'max_abs_change']); w.writerows(rows)
for r in sorted(rows, key=lambda r: -abs(r[7] / (abs(r[5]) + 1e-12)))[:12]: print(r[:3], r[3], '/', r[4], f'mean {r[5]:.5g} -> {r[6]:.5g}', f'max rel {r[8]:.3g}')
print(len(rows), 'arrays moved of', len(o))
