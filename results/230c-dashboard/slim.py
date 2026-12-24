"""Slim copies of three 288c files for the dashboard (brief 373c S3): python -I results/230c-dashboard/slim.py DIR
DIR holds the merged files of run 8 (branch results/288c-48854526971-chunk-1000, folder results-out/headline-results-1000/). Rows are copied as the file holds them (text, nothing recomputed); only rows are dropped:
completion.csv: years 1 and every 5th; shortfall_fan.csv: the shortfall series, years 1 and every 10th; ribbons.csv: the reference cell (x 10, N1), the median-year metrics of the six and the nine (the one-at-a-time levers)."""
import csv, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
KEEP = dict(completion=lambda r: int(r['year']) == 1 or int(r['year']) % 5 == 0,
            shortfall_fan=lambda r: r['series'].startswith('shortfall') and (int(r['year']) == 1 or int(r['year']) % 10 == 0),
            ribbons=lambda r: r['x'] == '10' and r['levy'] == 'N1' and r['metric'] in ('six_median_time', 'nine_median_time') and not r['lever'].startswith('pace x'))


def main(src):
    for name, keep in KEEP.items():
        with open(os.path.join(src, name + '.csv'), newline='', encoding='utf-8') as f:
            rd = csv.reader(f); head = next(rd); rows = [r for r in rd if keep(dict(zip(head, r)))]
        with open(os.path.join(HERE, 'data', name + '.csv'), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(rows)
        print(name, len(rows), 'rows')


if __name__ == '__main__':
    main(sys.argv[1])
