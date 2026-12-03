#!/usr/bin/env python3
"""Refresh MANIFEST.json's file inventory and the root SHA256SUMS.

Run from any directory after changing repository files. This updates only
inventory entries, file counts, and SHA256SUMS; it does not set release dates,
publish a release, or assign a DOI. Original package manifests are unchanged.
"""
from pathlib import Path
import argparse
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
OMIT_DIRS = {'.git', '__pycache__', '.pytest_cache'}


def snapshot_files():
    # Historical .log files inside imported packages are evidence, not build debris.
    for path in sorted(ROOT.rglob('*')):
        rel = path.relative_to(ROOT)
        if any(part in OMIT_DIRS for part in rel.parts):
            continue
        if path.is_symlink():
            raise RuntimeError('Unexpected symbolic link: ' + rel.as_posix())
        if not path.is_file() or path.name == '.DS_Store':
            continue
        if path.suffix in {'.pyc', '.pyo'}:
            continue
        # Do not silently omit evidence based on an extension such as .log.
        yield rel.as_posix(), path


def render():
    manifest_path = ROOT / 'MANIFEST.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    records = []
    for name, path in snapshot_files():
        if name in {'MANIFEST.json', 'SHA256SUMS'}:
            continue
        data = path.read_bytes()
        records.append({'path': name, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()})
    manifest['file_inventory'] = records
    manifest['files_including_manifest_and_checksums'] = len(records) + 2
    manifest['file_inventory_excludes'] = ['MANIFEST.json', 'SHA256SUMS']
    manifest['checksum_manifest'] = 'SHA256SUMS (covers all files except itself, including MANIFEST.json)'
    manifest_data = (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    hashes = {item['path']: item['sha256'] for item in records}
    hashes['MANIFEST.json'] = hashlib.sha256(manifest_data).hexdigest()
    checksum_data = ''.join(f'{digest}  {name}\n' for name, digest in sorted(hashes.items())).encode('utf-8')
    return manifest_data, checksum_data, len(records) + 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check consistency without changing files.')
    args = parser.parse_args()
    manifest_data, checksum_data, count = render()
    expected = [('MANIFEST.json', manifest_data), ('SHA256SUMS', checksum_data)]
    if args.check:
        stale = [name for name, data in expected if not (ROOT / name).exists() or (ROOT / name).read_bytes() != data]
        if stale:
            print('Inventory/checksums need refresh: ' + ', '.join(stale), file=sys.stderr)
            return 1
        print(f'Inventory and checksums match all {count} snapshot files.')
        return 0
    for name, data in expected:
        (ROOT / name).write_bytes(data)
    print(f'Refreshed inventory and checksums for {count} snapshot files.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
