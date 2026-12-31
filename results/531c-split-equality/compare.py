"""531c: every lever smoke entry of the parent branch, and the default run, give the same outputs.json on this branch.

usage: python compare.py BASE_REF [--only I]   (from the repository root; BASE_REF is checked out into a temporary worktree)
The parent of a branch of the agent 3 stack is in PARENT. Fields that name the day or the lever file (a new lever changes its hash) are left out."""
import json, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PARENT = {'531': 'code/508-new-design', '534': 'code/531-split-runner', '536': 'code/534-close-differences', '514': 'code/536-route-moves'}
SKIP = ('run_date', 'levers_sha256')
CALL = "import sys; sys.path.insert(0, 'model'); from model_v3 import run; run.main(sys.argv[1:])"


def outputs(root, args, out):
    r = subprocess.run([sys.executable, '-I', '-c', CALL, '--size', 'rough', '--out', str(out), *args], cwd=root, capture_output=True, text=True)
    f = Path(out, 'outputs.json')
    if r.returncode or not f.is_file():
        return f'FAILED {r.returncode}: {(r.stderr or r.stdout).strip().splitlines()[-1:]}'
    d = json.loads(f.read_text())
    for k in SKIP:
        d['run'].pop(k, None)
    return json.dumps(d, sort_keys=True)


def main(base_ref, only=None):
    tmp = Path(tempfile.mkdtemp())
    base = tmp / 'base'
    subprocess.run(['git', 'worktree', 'add', '--detach', str(base), base_ref], check=True, capture_output=True)
    entries = [('default', [])] + [(f.stem, ['--paths', '2', *json.loads(f.read_text())['args']]) for f in sorted((base / 'model/model_v3/lever_smoke').glob('*.json'))]
    entries = entries if only is None else entries[only:only + 1]

    def one(x):
        i, (name, args) = x
        a, b = (outputs(root, args, tmp / f'{side}-{i}') for side, root in (('base', base), ('head', Path.cwd())))
        ok = a == b and not a.startswith('FAILED')
        print(f"{'same' if ok else 'DIFFERENT'} {name}" + ('' if ok else f'\n  base {a[:300]}\n  head {b[:300]}'), flush=True)
        return ok

    with ThreadPoolExecutor(4) as pool:
        res = list(pool.map(one, enumerate(entries)))
    subprocess.run(['git', 'worktree', 'remove', '--force', str(base)], check=True)
    print(f'{sum(res)} of {len(res)} the same as {base_ref}')
    return 0 if all(res) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], int(sys.argv[3]) if sys.argv[2:3] == ['--only'] else None))
