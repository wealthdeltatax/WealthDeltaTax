"""250c: repo size and history audit. Read-only: it runs git commands on a FULL clone (argument 1) and writes csv files next to this script. Nothing in the repo is changed.
Run:  python -I results/250c-repo-size/analyse.py <path to a full clone> [out dir]
Sizes: `raw` is the uncompressed blob size, `disk` the object's size in the pack (after zlib and delta; it is the cost a clone pays, but a delta's disk size depends on what it is stored against, so it is a guide, not an exact share).
Outputs: blobs_top30.csv, folders.csv (tree and history by top-level folder; results/ one level down), months.csv, briefs.csv, rewrites.csv, totals.json."""
import sys, os, re, csv, json, subprocess, collections

REPO = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__))


def git(*a, text=True):
    return subprocess.run(['git', '-C', REPO, *a], capture_output=True, text=text, check=True).stdout


def top(path, depth=1):
    p = path.split('/')
    return '/'.join(p[:depth]) if len(p) > depth else (p[0] if len(p) > 1 else '(root files)')


# 1. every object: type, size, disk size, a first-seen path
lines = git('rev-list', '--objects', '--all').splitlines()
names = {}
for ln in lines:
    sha, _, path = ln.partition(' ')
    if path:
        names.setdefault(sha, path)
inp = '\n'.join(l.split(' ', 1)[0] for l in lines) + '\n'
res = subprocess.run(['git', '-C', REPO, 'cat-file', '--batch-check=%(objecttype) %(objectname) %(objectsize) %(objectsize:disk)'], input=inp, capture_output=True, text=True, check=True).stdout
obj = {}
for ln in res.splitlines():
    t, sha, sz, dk = ln.split()
    obj[sha] = (t, int(sz), int(dk))
blobs = {s: v for s, v in obj.items() if v[0] == 'blob'}

# 2. first commit that introduced each blob, and every (commit, path, blob) change, oldest first
log = git('log', '--all', '--reverse', '--no-abbrev', '--raw', '--no-renames', '-m', '--format=C%x09%H%x09%ad%x09%s', '--date=format:%Y-%m-%d')
first, commits, changes, cur = {}, {}, collections.defaultdict(list), None
for ln in log.splitlines():
    if ln.startswith('C\t'):
        _, h, d, s = ln.split('\t', 3)
        cur = h
        commits[h] = (d, s)
    elif ln.startswith(':') and cur:
        meta, _, path = ln.partition('\t')
        f = meta.split()
        new, st = f[3], f[4]
        if st[0] != 'D' and set(new) != {'0'}:
            if new not in first:
                first[new] = (cur, path)
            changes[path].append((cur, new))

head = {}
for ln in git('ls-tree', '-r', '-l', 'HEAD').splitlines():
    meta, path = ln.split('\t', 1)
    head[path] = (meta.split()[2], int(meta.split()[3]) if meta.split()[3] != '-' else 0)
in_tree_sha = {v[0] for v in head.values()}

# 3. the 30 largest blobs (raw size)
rows = []
for sha, (t, sz, dk) in sorted(blobs.items(), key=lambda kv: -kv[1][1])[:30]:
    c, path = first.get(sha, (None, names.get(sha, '?')))
    rows.append(dict(size_mb=round(sz / 1e6, 2), disk_mb=round(dk / 1e6, 2), path=path, first_commit=(c or '')[:8], first_date=commits.get(c, ('', ''))[0], first_subject=commits.get(c, ('', ''))[1][:70], blob=sha[:10],
                     this_version_in_tree='yes' if sha in in_tree_sha else 'no', path_in_tree_now='yes' if path in head else 'no'))
with open(f'{OUT}/blobs_top30.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader(), w.writerows(rows)

# 4. size by folder: tree (HEAD) and history (each distinct blob once, at its first path)
tree, hist = collections.Counter(), collections.defaultdict(lambda: [0, 0, 0])
tree_n = collections.Counter()
for path, (sha, sz) in head.items():
    for key in {top(path)} | ({top(path, 2)} if path.startswith('results/') else set()):
        tree[key] += sz
        tree_n[key] += 1
for sha, (t, sz, dk) in blobs.items():
    path = first.get(sha, (None, names.get(sha, '?')))[1]
    for key in {top(path)} | ({top(path, 2)} if path.startswith('results/') else set()):
        h = hist[key]
        h[0] += sz; h[1] += dk; h[2] += 1
keys = sorted(set(tree) | set(hist), key=lambda k: -hist[k][0])
with open(f'{OUT}/folders.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['folder', 'tree_files', 'tree_mb', 'history_blobs', 'history_raw_mb', 'history_disk_mb'])
    for k in keys:
        w.writerow([k, tree_n[k], round(tree[k] / 1e6, 2), hist[k][2], round(hist[k][0] / 1e6, 2), round(hist[k][1] / 1e6, 2)])

# 5. growth by month and by brief (blobs counted at the commit that first introduced them)
mon, brief = collections.defaultdict(lambda: [0, 0, 0, collections.Counter()]), collections.defaultdict(lambda: [0, 0, 0, collections.Counter()])
for sha, (t, sz, dk) in blobs.items():
    c, path = first.get(sha, (None, names.get(sha, '?')))
    if c is None:
        continue
    d, s = commits[c]
    m = re.findall(r'\b(\d{3}[a-z])\b', s)
    for acc, key in ((mon, d[:7]), (brief, m[0] if m else '(none)')):
        a = acc[key]
        a[0] += sz; a[1] += dk; a[2] += 1; a[3][top(path, 2) if path.startswith('results/') else top(path)] += dk
with open(f'{OUT}/months.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['month', 'new_blobs', 'raw_mb', 'disk_mb', 'biggest_folder_by_disk'])
    for k in sorted(mon):
        w.writerow([k, mon[k][2], round(mon[k][0] / 1e6, 2), round(mon[k][1] / 1e6, 2), f'{mon[k][3].most_common(1)[0][0]} ({mon[k][3].most_common(1)[0][1] / 1e6:.1f} MB)'])
day = collections.defaultdict(lambda: [0, 0, 0, 0])        # new blobs by commit date: count, raw, disk, disk under results/
for sha, (t, sz, dk) in blobs.items():
    c, path = first.get(sha, (None, names.get(sha, '?')))
    if c is None:
        continue
    a = day[commits[c][0]]
    a[0] += 1; a[1] += sz; a[2] += dk; a[3] += dk if path.startswith('results/') else 0
with open(f'{OUT}/days.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['date', 'new_blobs', 'raw_mb', 'disk_mb', 'disk_mb_under_results'])
    for k in sorted(day):
        if k >= '2026-11-10':
            w.writerow([k, day[k][0], round(day[k][1] / 1e6, 2), round(day[k][2] / 1e6, 2), round(day[k][3] / 1e6, 2)])
with open(f'{OUT}/briefs.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['brief_in_commit_message', 'new_blobs', 'raw_mb', 'disk_mb', 'biggest_folder_by_disk'])
    for k, v in sorted(brief.items(), key=lambda kv: -kv[1][1])[:40]:
        w.writerow([k, v[2], round(v[0] / 1e6, 2), round(v[1] / 1e6, 2), f'{v[3].most_common(1)[0][0]} ({v[3].most_common(1)[0][1] / 1e6:.1f} MB)'])

# 6. files rewritten many times: distinct blob versions per path and what they cost
rw = []
for path, ch in changes.items():
    vers = {b for _, b in ch}
    if len(vers) < 2:
        continue
    raw = sum(blobs[b][1] for b in vers if b in blobs)
    disk = sum(blobs[b][2] for b in vers if b in blobs)
    last = max(vers, key=lambda b: blobs[b][1] if b in blobs else 0)
    rw.append((disk, path, len(vers), len({c for c, _ in ch}), raw, blobs[last][1] if last in blobs else 0, path in head))
rw.sort(reverse=True)
with open(f'{OUT}/rewrites.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['path', 'versions', 'commits_touching', 'all_versions_raw_mb', 'all_versions_disk_mb', 'largest_version_mb', 'in_tree_now'])
    for disk, path, nv, nc, raw, big, intree in rw[:60]:
        w.writerow([path, nv, nc, round(raw / 1e6, 2), round(disk / 1e6, 2), round(big / 1e6, 2), 'yes' if intree else 'no'])

tot = dict(commits_all_refs=len(commits), blobs=len(blobs), blobs_raw_mb=round(sum(v[1] for v in blobs.values()) / 1e6, 1), blobs_disk_mb=round(sum(v[2] for v in blobs.values()) / 1e6, 1),
           all_objects_disk_mb=round(sum(v[2] for v in obj.values()) / 1e6, 1), tree_files=len(head), tree_mb=round(sum(v[1] for v in head.values()) / 1e6, 1),
           blobs_not_in_tree_disk_mb=round(sum(v[2] for s, v in blobs.items() if s not in in_tree_sha) / 1e6, 1), blobs_in_tree_disk_mb=round(sum(v[2] for s, v in blobs.items() if s in in_tree_sha) / 1e6, 1),
           trees_commits_disk_mb=round(sum(v[2] for v in obj.values() if v[0] != 'blob') / 1e6, 1))
json.dump(tot, open(f'{OUT}/totals.json', 'w'), indent=1)
print(json.dumps(tot, indent=1))
