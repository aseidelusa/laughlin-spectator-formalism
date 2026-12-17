#!/usr/bin/env python3
"""Replay finite algebra/sign checks and exact endpoint arithmetic.

Python standard library only. These checks do not prove uniform analytic constants.
"""
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise SystemExit('Assertions must be enabled. Omit -O and -OO.')
    for name in ('predecessor', 'continuation'):
        folder = ROOT / name
        result = subprocess.run(
            [sys.executable, '-B', '-E', 'check.py'], cwd=folder,
            stdout=subprocess.PIPE, check=True,
        )
        if result.stdout != (folder / 'check.txt').read_bytes():
            raise RuntimeError(name + '/check.py stdout differs from check.txt')
        print(name + ': PASS (finite algebra/sign checks; exact stdout match)', flush=True)

    x = F(29, 100)
    assert 1 + x + x**2 / 2 + x**3 / 6 == F(8016689, 6000000) > F(4, 3)
    assert x < F(961, 3200) == F(31, 10)**2 / 32
    print('PASS: exact range endpoint arithmetic (using the supplied fact pi > 31/10).', flush=True)
    print('Finite checks passed. This verifier does not prove uniform analytic constants.', flush=True)


if __name__ == '__main__':
    main()
