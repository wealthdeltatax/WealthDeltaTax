"""Shared loaders for the second reading of run 9 (brief 408c).

No model run and no new number from the model: every figure comes from the stored outputs of run 49184342133 (brief 392c, commit fae72ed4),
branch `results/288c-49184342133-chunk-1000`, folder `results-out/headline-results-1000/` (the merged files), plus 397c's `cells.csv` for the M2 of
the schedule shapes (labelled where used). The inputs are checked against `INPUTS.sha256` before anything is read.

Get the data (once; nothing is committed to this branch):
    git fetch --depth=1 origin results/288c-49184342133-chunk-1000
    mkdir -p DIR && git archive FETCH_HEAD results-out/headline-results-1000 | tar -x -C DIR
Run:  python -I results/headline-second-reading/run_all.py DIR/results-out/headline-results-1000
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN_ID, BRIEF, COMMIT = '49184342133', '392c', 'fae72ed4'
XS = (5, 10, 20, 30, 40, 50, 70)
SITS = ('a', 'b')


def verify(data: Path) -> None:
    """Each line of INPUTS.sha256 is `sha256  file`; a missing or changed file stops the run (a wrong run's numbers must not look like run 9's)."""
    bad = []
    for line in (HERE / 'INPUTS.sha256').read_text().splitlines():
        digest, name = line.split(None, 1)
        p = data / name.strip()
        if not p.is_file():
            bad.append(f'missing {name}')
        elif hashlib.sha256(p.read_bytes()).hexdigest() != digest:
            bad.append(f'sha256 differs {name}')
    if bad:
        sys.exit('input check failed: ' + '; '.join(bad))


class Run9:
    """Lazy readers of the stored run 9 files."""

    def __init__(self, data: str | Path):
        self.dir = Path(data)
        verify(self.dir)
        self._c = {}

    def csv(self, name: str) -> pd.DataFrame:
        if name not in self._c:
            self._c[name] = pd.read_csv(self.dir / name)
        return self._c[name]

    @property
    def arms(self): return self.csv('arms.csv')
    @property
    def flows(self): return self.csv('flows.csv')
    @property
    def fan(self): return self.csv('fan.csv')
    @property
    def paths(self): return self.csv('paths.csv')
    @property
    def shortfall(self): return self.csv('shortfall_fan.csv')

    @property
    def headline(self) -> dict:
        if 'headline.json' not in self._c:
            self._c['headline.json'] = json.loads((self.dir / 'headline.json').read_text())
        return self._c['headline.json']

    def case(self, sit, x, levy='N1') -> dict:
        return self.headline['grid'][f'{sit}|{int(x)}|{levy}']

    def schedule_cells(self) -> pd.DataFrame:
        """397c's cells (run 8 settings, x 10): only for the M2 of a shape, never for a run 9 figure."""
        return pd.read_csv(ROOT / 'results/schedule-authority/cells.csv')


def council(arms: pd.DataFrame, lag: float = 1.0) -> pd.DataFrame:
    return arms[(arms.arm == 'council') & (arms.lag == lag)]


def cell_mean(df: pd.DataFrame, cols, by=('sit', 'x')) -> pd.DataFrame:
    """The mean of the three seeds of an arm cell (a quantile is the seeds' mean, as the run 9 report reads it)."""
    return df.groupby(list(by))[list(cols)].mean()


def md_table(df: pd.DataFrame, fmt: dict | None = None, index: bool = False) -> str:
    """A markdown table with no extra dependency. `fmt` maps a column to a format string or a callable; NaN prints as a dash."""
    fmt = fmt or {}
    d = df.reset_index() if index else df
    head = '| ' + ' | '.join(map(str, d.columns)) + ' |'
    rule = '|' + '|'.join('---' for _ in d.columns) + '|'
    rows = []
    for _, r in d.iterrows():
        cells = []
        for c in d.columns:
            v = r[c]
            if isinstance(v, float) and pd.isna(v):
                cells.append('-')
            elif c in fmt:
                cells.append(fmt[c](v) if callable(fmt[c]) else format(v, fmt[c]))
            elif isinstance(v, float):
                cells.append(f'{v:.1f}')
            else:
                cells.append(str(v))
        rows.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join([head, rule, *rows])


def decade_of(year: float) -> str:
    """'91-100' for year 95; None for a missing year."""
    if year is None or pd.isna(year):
        return '-'
    y = int(round(year))
    lo = ((y - 1) // 10) * 10 + 1
    return f'{lo}-{lo + 9}'


class Table:
    """One output table: a name (the csv file), a title, the stored files and columns it comes from, and a note."""

    def __init__(self, name, title, source, df, fmt=None, note='', index=False):
        self.name, self.title, self.source, self.df, self.fmt, self.note, self.index = name, title, source, df, fmt or {}, note, index

    def md(self) -> str:
        parts = [f'**{self.title}**', '', md_table(self.df, self.fmt, self.index)]
        parts += ['', f'Source: {self.source}.' + (f' {self.note}' if self.note else '')]
        return '\n'.join(parts)

    def write_csv(self, outdir: Path) -> None:
        (self.df.reset_index() if self.index else self.df).to_csv(outdir / f'{self.name}.csv', index=False, float_format='%.6g')
