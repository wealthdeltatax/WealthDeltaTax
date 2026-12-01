"""docs_only.py -- is a change documents-only? (brief 220c; the list is `AGENTS.md` Tests rule 1, a test compares the two)

    python -I project/tools/docs_only.py <base-commit>

Prints one line, `docs` or `all`, then the reason. `docs`: every path changed between <base> and HEAD is a document of the list, so CI runs only the document checks and `tests/project`.
`all`: any other path, an empty diff, no base, a base of zeros, or a diff that fails (an unknown base): everything runs. Always exits 0; the caller reads the first word.
"""
import subprocess
import sys

DOC_PREFIXES = ('project/briefs/', 'project/inbox/', 'project/agents/', 'research/notes/')
DOC_FILES = ('project/STATUS.md', 'project/decisions.md', 'project/lane-plan.html')


def is_doc(path):
    return '..' not in path.split('/') and (path.startswith(DOC_PREFIXES) or path in DOC_FILES)


def decide(paths):
    """('docs' | 'all', reason) for a list of changed paths."""
    paths = [p for p in paths if p]
    if not paths:
        return 'all', 'no changed path found: everything runs'
    other = [p for p in paths if not is_doc(p)]
    if other:
        return 'all', f'{len(other)} of {len(paths)} changed paths are not documents (first: {other[0]})'
    return 'docs', f'all {len(paths)} changed paths are documents'


def changed(base, repo='.'):
    """Changed paths between base and HEAD, or None when there is no usable base or the diff fails."""
    if not base or set(base) <= {'0'}:
        return None
    r = subprocess.run(['git', '-C', repo, 'diff', '--name-only', base, 'HEAD'], capture_output=True, text=True)
    return r.stdout.splitlines() if r.returncode == 0 else None


def main(argv):
    paths = changed(argv[1] if len(argv) > 1 else '')
    verdict, why = ('all', 'no base, or the diff against it failed: everything runs') if paths is None else decide(paths)
    print(verdict, why)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
