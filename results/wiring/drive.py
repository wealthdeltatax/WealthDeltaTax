"""Demonstration driver (brief 216c): run.main with the closure rule of the schedule choice set to 0, because the manifest's 75 percent closure rule names no schedule when the waterfall is on (see report.md).
The file is a labelled demonstration, never an acceptance run. Usage: python -I results/wiring/drive.py <run.main arguments>"""
import sys
sys.path.insert(0, 'model')
from model_v3 import run
from model_v3.runner import sweeps as S

choose = S.choose
S.choose = lambda points, rule: choose(points, {**rule, 'closure_share_pct': 0})
run.main(sys.argv[1:])
