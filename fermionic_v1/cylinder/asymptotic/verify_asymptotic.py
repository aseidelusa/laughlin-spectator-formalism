"""Replay the unchanged F11 witness and the elementary transfer sizes.

Python 3.10+ (the frozen checker uses int.bit_count).
"""
from fractions import Fraction as F
import hashlib
import json
from frame import results
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

BASE = Path(__file__).resolve().parent
WITNESS = BASE / 'f11' / 'data' / 'compact_M10_P8.json'
EXPECTED = 'cdb748c1319045b100111f53b37d133bd7de965534baeac9ae017e054ed58cd8'
GAMMA = F(5551146202284447291653469132724395266029559236172221183281973983045852935474459396467689775549948129,
          22971256056156249508730095752607842865102963749622516116221689494629831269607078562630294527016960000)


def check():
    if not __debug__ or not hasattr(int, 'bit_count'):
        raise SystemExit('Run Python 3.10+ with assertions enabled.')
    assert hashlib.sha256(WITNESS.read_bytes()).hexdigest() == EXPECTED
    doc = json.loads(WITNESS.read_text())
    assert (doc['M'], doc['P']) == (10, 8)
    with TemporaryDirectory() as work:
        scratch = Path(work)
        (scratch / 'data').mkdir()
        local = Path('data') / WITNESS.name
        (scratch/local).write_bytes(WITNESS.read_bytes())
        subprocess.run([sys.executable, '-B', str(BASE/'f11'/'verify_compact.py'), str(local)], cwd=scratch, check=True)
        record = json.loads((scratch/'data'/'verified_M10_P8.json').read_text())
    assert F(record['gamma']) == GAMMA and F(6,25)<GAMMA<F(242,1000)
    assert F(record['local_margin']) == F(1, 2**21)
    assert F(record['h_cost']) < 1 and F(record['tail']) < 1
    assert record['nonzero_local_blocks'] == 190 and record['four_blocks'] == 22
    assert record['source_kernel_blocks'] == 23

    # Check the transitions in the all-width analytic lower bound.
    from math import factorial
    def E(y):
        return sum(y**n/factorial(n) for n in range(5))
    y=F(357,1000)**2
    assert 7*(E(y)-1)>F(95,100)
    assert 7*(E(y)-1+y**5/120/(1-y/6))<1
    assert 7*(E(F(773,2000)**2)-1)>F(112,100)
    assert F(99,100)*F(2,7)**80 < (GAMMA-F(1,100))/2
    assert F(1001,100000)+F(232,1000)/(1+F(95,100)**80)<F(6,25)
    assert F(1,4)/(1+F(112,100)**80)<F(3,100000)
    assert (1-F(13,32)**2)**200 < F(1,100000)
    assert (1-F(3,20)**2)**200 < F(1,80)
    assert F(1001+3,100000)<F(102,10000)
    assert F(1,100)+F(1,80)+F(3,100000)<F(1,30)
    assert F(99,100)*F(79,80)/F(3,20)**2-F(1,4)*F(3,20)**78>43
    print("PASS for the analytic gap function at all widths.")
    results(F(record['h_cost']), F(record['tail']), F(record['local_margin']), GAMMA)
    print('PASS: physical and normalized gap >= exact F11 for kappa <= .357, >= 6/25 for kappa <= .3865')


if __name__ == '__main__':
    check()
