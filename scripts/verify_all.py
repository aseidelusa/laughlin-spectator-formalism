#!/usr/bin/env python3
"""Run selected exact checks in temporary, checksum-checked package copies."""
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
    'boson_cylinder': ('bosonic_v0/cylinder', [['-I', 'verify.py']]),
    'fermion_cylinder': ('fermionic_v1/cylinder', [
        ['verify.py'], ['asymptotic/verify_asymptotic.py'],
    ]),
    'fermion_cylinder_reduction': ('fermionic_v1/cylinder_hand_reduction', [
        ['printed.py'], ['checks/tail_bounds.py'], ['one/check.py'],
        ['pairs/check.py', 'compact.json'], ['pairs/check.py'],
    ]),
    'fermion_cylinder_zero_mode': ('fermionic_v1/cylinder_zero_mode', [['verify.py']]),
    'boson_sphere': ('bosonic_v0/spherical_half_gap', [['verify.py']]),
    'boson_half_gap': ('bosonic_v0/physical_half_gap', [
        ['root/exact_physical.py', 'gram_next/successor/eff14b.js', 'gram_next/successor/effHalf12a.js'],
        ['root/physical_staircase_refinement.py'],
        ['root/physical_two_slopes.py'],
    ]),
    'boson': ('bosonic_v0/computational', [['verify.py']]),
    'fermion10': ('fermionic_v1/computational', [['verify_compact.py', 'data/compact_M9_P7.json']]),
    'fermion11': ('fermionic_v1/computational', [['verify_compact.py', 'data/compact_M10_P8.json']]),
    'fermion_two_field': ('fermionic_v1/analytic/two_field', [
        ['-S', 'worksheet.py'], ['-S', 'grid128_boxes.py'],
        ['-S', 'jet_bound.py'], ['-S', 'contact_reserve.py'],
    ]),
    'fermion_seven_field': ('fermionic_v1/analytic/seven_field', [
        ['-I', '-S', 'verify.py'], ['-I', '-S', 'audit_slater.py'],
        ['-I', '-S', 'audit_hermite.py'],
    ]),
}
GROUPS = {
    'cylinder': [
        'boson_cylinder', 'fermion_cylinder', 'fermion_cylinder_reduction',
        'fermion_cylinder_zero_mode',
    ],
    'fermion_planar': ['fermion_two_field', 'fermion_seven_field'],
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
    parser.add_argument('target', choices=['all', *GROUPS, *JOBS], nargs='?', default='all')
    args = parser.parse_args()
    names = list(JOBS) if args.target == 'all' else GROUPS.get(args.target, [args.target])
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
    env.pop('PYTHONOPTIMIZE', None)
    with tempfile.TemporaryDirectory(prefix='laughlin_verify_') as work:
        for name in names:
            rel, commands = JOBS[name]
            source = ROOT / rel
            check_checksums(source)
            destination = Path(work) / name
            shutil.copytree(source, destination)
            print('Verifying ' + name + ' in a temporary copy', flush=True)
            for command in commands:
                subprocess.run([sys.executable, '-B', *command], cwd=destination, env=env, check=True)
            print(name + ': PASS', flush=True)
    print('All requested exact checks passed.', flush=True)

if __name__ == '__main__':
    main()
