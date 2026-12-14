#!/usr/bin/env python3
"""Verify and deliver the frozen source as data; never import application/tests."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys
import tarfile


ARCHIVE_SHA = '5b66f1d0e096796d3bb99f03672f0723b549d737e07ebe66c92e4815a9f4282e'
SEAL_SHA = 'e4a0ddc3536e0b597ad639b040ab3650674957d57911ff7f5bb2f183d282688b'
SEAL_NAME = 'tests/fw121-source.json'
SOURCE_BYTES = 23003907


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    require(len(sys.argv) == 2, 'Expected one fresh source destination')
    target = Path(sys.argv[1]).absolute()
    require(not target.exists() and not target.is_symlink(), 'Source destination exists')
    require(not any(p.is_symlink() for p in target.parents), 'Symlink in source ancestry')
    archive = Path(__file__).with_name('source.tar.gz')
    require(archive.is_file() and not archive.is_symlink(), 'Invalid source archive')
    require(archive.stat().st_size == 15621628, 'Archive size differs')
    require(digest(archive.read_bytes()) == ARCHIVE_SHA, 'Archive digest differs')
    with tarfile.open(archive, 'r:gz') as bundle:
        members = bundle.getmembers()
        require(len(members) == 578, 'Source member count differs')
        names = [m.name for m in members]
        require(len(set(names)) == 578, 'Duplicate source member')
        require(all(m.isfile() and not m.issym() and not m.islnk() for m in members),
                'Nonregular source member')
        require(all(not PurePosixPath(n).is_absolute() and
                    all(p not in ('', '.', '..') for p in n.split('/')) for n in names),
                'Unsafe member path')
        seal_member = bundle.getmember(SEAL_NAME)
        seal_bytes = bundle.extractfile(seal_member).read()
        require(digest(seal_bytes) == SEAL_SHA and seal_member.mode == 0o664,
                'Reviewed source seal differs')
        inventory = json.loads(seal_bytes)
        require(len(inventory) == 577 and set(names) == set(inventory) | {SEAL_NAME},
                'Source file set differs')
        inventory[SEAL_NAME] = {'sha256': SEAL_SHA, 'size': len(seal_bytes), 'mode': '0o664'}
        require(sum(m.size for m in members) == SOURCE_BYTES, 'Source total size differs')
        target.mkdir(mode=0o755)
        for member in members:
            expected = inventory[member.name]
            require(member.size == expected['size'] and oct(member.mode) == expected['mode'],
                    'Source size or mode differs')
            data = bundle.extractfile(member).read()
            require(digest(data) == expected['sha256'], 'Source member digest differs')
            path = target / member.name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as handle:
                handle.write(data)
            path.chmod(member.mode)
        actual = {str(p.relative_to(target)): p for p in target.rglob('*') if p.is_file()}
        require(set(actual) == set(inventory), 'Delivered file set differs')
        for name, path in actual.items():
            require(not path.is_symlink() and digest(path.read_bytes()) == inventory[name]['sha256']
                    and path.stat().st_size == inventory[name]['size']
                    and oct(path.stat().st_mode & 0o777) == inventory[name]['mode'],
                    'Delivered identity differs')
    selection = json.loads((target / 'tests/fw121-selection.json').read_text())
    require((selection['case_count'], selection['check_count'],
             selection['unchanged_method_count'], selection['top_level_unittest_method_count'])
            == (13, 32, 26, 39), 'Selected counts differ')
    require(len(selection['firmware_checks']) == 32 and len(selection['existing_methods']) == 26,
            'Selected inventory differs')
    print(json.dumps({'archive_sha256': ARCHIVE_SHA, 'source_seal_sha256': SEAL_SHA,
                      'file_count': 578, 'source_bytes': SOURCE_BYTES,
                      'firmware_cases': 13, 'firmware_checks': 32, 'unchanged_methods': 26,
                      'tests_executed_by_delivery': 0}, sort_keys=True))


if __name__ == '__main__':
    main()
