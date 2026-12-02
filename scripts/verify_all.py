#!/usr/bin/env python3
"""Run the supplied exact verifiers in temporary, checksum-checked copies."""
from pathlib import Path
import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
JOBS = {
    'boson': ('bosonic_v0/computational', ['verify.py']),
    'fermion10': ('fermionic_v1/computational', ['verify_compact.py', 'data/compact_M9_P7.json']),
    'fermion11': ('fermionic_v1/computational', ['verify_compact.py', 'data/compact_M10_P8.json']),
}

def check_checksums(folder):
    for line in (folder / 'SHA256SUMS').read_text().splitlines():
        if not line.strip():
            continue
        expected, name = line.split(maxsplit=1)
        path = (folder / name.lstrip(' *')).resolve()
        if not path.is_relative_to(folder.resolve()):
            raise RuntimeError('Checksum path escapes its package')
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise RuntimeError('Checksum mismatch: ' + str(path))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', choices=['all', *JOBS], nargs='?', default='all')
    args = parser.parse_args()
    names = list(JOBS) if args.target == 'all' else [args.target]
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
    env.pop('PYTHONOPTIMIZE', None)
    with tempfile.TemporaryDirectory(prefix='laughlin_verify_') as work:
        for name in names:
            rel, command = JOBS[name]
            source = ROOT / rel
            check_checksums(source)
            destination = Path(work) / name
            shutil.copytree(source, destination)
            print('Verifying ' + name + ' in a temporary copy', flush=True)
            subprocess.run([sys.executable, '-B', *command], cwd=destination, env=env, check=True)
            print(name + ': PASS', flush=True)
    print('All requested computational certificates passed.', flush=True)

if __name__ == '__main__':
    main()
