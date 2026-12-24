"""361c: 350c's tables (results/350c-fund-middle-path/tables.py) for one job, also written as tables_fix.md so the workflow prints one name. Usage: python -I results/361c-fund-cap-fix/tables.py out"""
import sys, glob, shutil, runpy

out = sys.argv[1]
sys.argv = ['tables.py', out]
runpy.run_path('results/350c-fund-middle-path/tables.py', run_name='__main__')
shutil.copy(sorted(glob.glob(f'{out}/tables_*.md'))[0], f'{out}/tables_fix.md')
