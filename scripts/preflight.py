#!/usr/bin/env python3
"""Check access to the repository-owned backup test fixture before verification."""
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def check_fixture_access(root):
    parent = root / 'tests'
    if parent.is_symlink() or not parent.is_dir():
        raise ValueError(f'fixture parent must be an existing non-symlink directory: {parent}')
    sandbox = parent / '.mo-backup-sandbox'
    directories = [parent]
    if sandbox.is_symlink():
        raise ValueError(f'fixture must be a directory, not a symlink: {sandbox}')
    if sandbox.exists():
        if not sandbox.is_dir():
            raise ValueError(f'fixture must be a directory: {sandbox}')
        directories.append(sandbox)
    for directory in directories:
        with tempfile.TemporaryFile(prefix='.devnorm-preflight-', dir=directory) as probe:
            probe.write(b'fixture access probe')
            probe.flush()


def main():
    try:
        check_fixture_access(ROOT)
    except (OSError, ValueError) as error:
        print(f'FAIL: backup test fixture is unavailable: {error}', file=sys.stderr)
        return 1
    print('PASS: backup test fixture is writable')
    return 0


if __name__ == '__main__':
    sys.exit(main())
