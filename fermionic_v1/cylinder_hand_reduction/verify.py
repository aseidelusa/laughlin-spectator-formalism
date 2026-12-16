"""Replay new proofs using only the Python standard library."""
import subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Enable assertions')
tasks=[
    ('checks/tail_bounds.py',),
    ('one/check.py',),
    ('pairs/check.py','compact.json'),
    ('pairs/check.py',),
    ('pairs/cubic.py',),
    ('pairs/constant.py',),
    ('blocks/separation.py',),
    ('blocks/odd.py',),
    ('blocks/schur.py',),
    ('dual/check.py',),
    ('local/worksheet.py',),
    ('local/independent.py',),
    ('angular/escape.py','..'),
    ('angular/obstruction.py','..'),
]
for file,*args in tasks:
    path=root/file
    print('---',file,*args,flush=True)
    subprocess.run([sys.executable,'-B','-E',path.name,*args],check=True,cwd=path.parent)
print('All new comparisons and obstructions passed.')
