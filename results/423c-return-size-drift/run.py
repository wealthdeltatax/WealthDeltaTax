"""423c: where the fixed-return cell moved between 401c (breach 15.8% in a) and 413c (15.1%). Analysis only: no model change.
For each commit of a list, check the commit out as a detached worktree and run the cell of cell.py in it (the tree's own model, data and results/292c-headline/run.py; only cell.py is this branch's), once per `variant:situation` of --cells.
The list: --refs (comma-separated), or by default the base (401c's merge, 8a6abaab), every first-parent commit after it that touches model/, data/, results/292c-headline/ or results/401c-return-size/ (the brief names model/ and data/; the headline driver is added because the cell runs through it), and the head. Oldest first.
Run on Actions only (through .github/workflows/423c-drift-bisect.yml):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/423c-return-size-drift/run.py --out out     (--smoke: 50 paths, 30 years, the base and the head only)"""
import sys, os, re, json, time, argparse, subprocess, tempfile, shutil
ap = argparse.ArgumentParser()
ap.add_argument('--base', default='180d1f0b5843bb7cd8cf0ea715258d4e885daa35', help='scan 2 (guru ruling): the tree of 401c\'s run 49106169073; scan 1 was 8a6abaab (the 401c merge) to 49ba20d')
ap.add_argument('--head', default='8a6abaab', help='scan 2: the 401c merge commit; scan 1: 49ba20d (main, the model is that of a531ad9)')
ap.add_argument('--refs', default='', help='comma-separated commits; empty: base, the candidates, head')
ap.add_argument('--cells', default='401:a,401:b,413:a', help='variant:situation, comma-separated')
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--out', default='out')
A_ = ap.parse_args()
OK = re.compile(r'^[0-9A-Za-z][0-9A-Za-z._/-]*$')
HERE = os.path.dirname(os.path.abspath(__file__))
CELL = os.path.join(HERE, 'cell.py')
FILTER = ('model', 'data', 'results/292c-headline', 'results/401c-return-size')


def git(*a, cwd=None):
    r = subprocess.run(['git', *a], capture_output=True, text=True, cwd=cwd)
    if r.returncode:
        raise RuntimeError(f'git {" ".join(a)}: {r.stderr.strip()}')
    return r.stdout.strip()


def full(ref):
    if not OK.match(ref):
        raise ValueError(f'refused ref {ref!r}')
    try:
        return git('rev-parse', '--verify', ref + '^{commit}')
    except RuntimeError:                                         # a commit of a deleted branch (401c's run tree 180d1f0): GitHub serves it by its full 40-character sha only
        git('fetch', '--no-tags', 'origin', ref)
        return git('rev-parse', '--verify', ref + '^{commit}')


def refs():
    if A_.refs:
        return [full(x) for x in A_.refs.split(',') if x]
    b, h = full(A_.base), full(A_.head)
    cand = git('log', '--first-parent', '--reverse', '--format=%H', f'{b}..{h}', '--', *FILTER).split()
    out = []
    for x in [b, *cand, h]:
        if x not in out:
            out.append(x)
    return [out[0], out[-1]] if A_.smoke else out


def main():
    lst = refs()                                                 # first: a refused ref stops the run before anything is made
    os.makedirs(f'{A_.out}/cells', exist_ok=True)
    P = 50 if A_.smoke else A_.paths
    cells = [tuple(c.split(':')) for c in A_.cells.split(',') if c]
    rows, t0 = [], time.time()
    print('refs', len(lst), 'cells per ref', len(cells), flush=True)
    for sha in lst:
        subj = git('log', '-1', '--format=%s', sha)
        date = git('log', '-1', '--format=%cs', sha)
        wt = tempfile.mkdtemp(prefix='wt423_')
        shutil.rmtree(wt)
        git('worktree', 'add', '--detach', wt, sha)
        try:
            for v, sit in cells:
                f = os.path.abspath(f'{A_.out}/cells/{sha[:8]}_{v}_{sit}.json')
                print(f'== {sha[:8]} {v} {sit} {subj[:70]}', flush=True)
                r = subprocess.run([sys.executable, '-I', CELL, '--variant', v, '--sit', sit, '--paths', str(P), '--out', f] + (['--smoke'] if A_.smoke else []), cwd=wt, env=os.environ.copy())
                row = dict(sha=sha, date=date, subject=subj, variant=v, situation=sit, returncode=r.returncode)
                if r.returncode == 0:
                    row.update(json.load(open(f)))
                rows.append(row)
                json.dump(rows, open(f'{A_.out}/summary.json', 'w'), indent=1)        # after every cell: a job that dies keeps what it did
        finally:
            subprocess.run(['git', 'worktree', 'remove', '--force', wt], capture_output=True)
    print('done', len(rows), 'cells', round(time.time() - t0), 's', flush=True)


if __name__ == '__main__':
    main()
