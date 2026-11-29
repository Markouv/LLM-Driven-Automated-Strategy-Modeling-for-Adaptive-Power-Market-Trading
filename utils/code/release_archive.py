#!/usr/bin/env python3
"""Package saved data/results or verify a ZIP. Never run an experiment."""
from __future__ import annotations

import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
import io
import json
import os
from pathlib import Path
import re
import sqlite3
import time
import zipfile

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE_ROOTS = ('data', 'rule_parsing/results', 'attribution/results')
SKIP_DIRS = {'.git', '.venv', '__pycache__', '.ipynb_checkpoints', 'node_modules', '__MACOSX'}
TEXT_SUFFIXES = {'.py', '.json', '.jsonl', '.md', '.txt', '.csv', '.tsv', '.log',
                 '.ipynb', '.sh', '.mjs', '.js', '.yaml', '.yml', '.toml', '.ini', '.cfg'}
TOKEN = re.compile(rb'(?:sk-|AIza|xai-)[A-Za-z0-9_-]{16,}')
TIMESTAMPS = 'ARCHIVE_TIMESTAMPS.sqlite3'


def timestamp_database(path):
    if path.exists():
        raise FileExistsError(path)
    connection = sqlite3.connect(path)
    connection.execute('CREATE TABLE files (path TEXT PRIMARY KEY, mtime_ns INTEGER NOT NULL, '
                       'original_bytes INTEGER NOT NULL) WITHOUT ROWID')
    return connection


def entries(directory, skipped):
    with os.scandir(directory) as scan:
        children = sorted(scan, key=lambda item: item.name)
    for item in children:
        path = Path(item.path)
        if (item.name in SKIP_DIRS or item.name == '.DS_Store'
                or item.name.startswith('._') or path.suffix in ('.pyc', '.pyo')):
            skipped['cache_or_system'] += 1
            continue
        if item.is_symlink():
            # These input trees must contain ordinary files, not machine-local dependencies.
            skipped['symlinks'] += 1
            continue
        if item.is_dir(follow_symlinks=False):
            yield from entries(path, skipped)
        elif item.is_file(follow_symlinks=False):
            if item.name in ('gurobi.lic', '.env', '.env.local', 'llm_config.local.json'):
                skipped['local_configuration'] += 1
                continue
            yield path


def write_text(archive, path, name):
    """Redact credential-shaped tokens only in the distributed copy."""
    count = 0
    # A 4096-byte tail keeps tokens crossing read boundaries together.
    tail = b''
    info = zipfile.ZipInfo.from_file(path, name, strict_timestamps=False)
    info.compress_type = zipfile.ZIP_DEFLATED
    info._compresslevel = 1  # ZipInfo's compatibility field on Python 3.11.
    with path.open('rb') as source, archive.open(info, 'w', force_zip64=True) as target:
        while True:
            block = source.read(2**20)
            if not block:
                replaced, n = TOKEN.subn(b'REDACTED_API_KEY', tail)
                target.write(replaced)
                count += n
                break
            data = tail + block
            cut = max(0, len(data) - 4096)
            # Never split a candidate token at the write boundary.
            for match in TOKEN.finditer(data):
                if match.start() < cut < match.end():
                    cut = match.start()
                    break
            head, tail = data[:cut], data[cut:]
            replaced, n = TOKEN.subn(b'REDACTED_API_KEY', head)
            target.write(replaced)
            count += n
    return count


def build(output):
    output = output.resolve()
    for name in ARCHIVE_ROOTS:
        if not (ROOT/name).is_dir():
            raise FileNotFoundError(ROOT/name)
        if output.is_relative_to(ROOT/name):
            raise ValueError('Write the ZIP outside its input trees.')
    if output.exists():
        raise FileExistsError(f'Archive already exists: {output}')
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix('.partial.zip')
    inventory = output.with_suffix('.contents.csv')
    timestamp_file = output.with_suffix('.timestamps.sqlite3')
    if temporary.exists() or inventory.exists():
        raise FileExistsError('An unfinished archive already exists; inspect it before rebuilding.')
    counts = Counter(); sizes = Counter(); skipped = Counter(); redactions = []
    started = time.monotonic(); last = started
    database = timestamp_database(timestamp_file)
    with zipfile.ZipFile(temporary, 'w', compression=zipfile.ZIP_DEFLATED,
                         compresslevel=1, allowZip64=True, strict_timestamps=False) as archive, \
            inventory.open('w', encoding='utf-8', newline='') as table:
        writer = csv.writer(table)
        writer.writerow(['archive_path', 'original_bytes', 'archive_bytes', 'credential_redactions'])
        for group in ARCHIVE_ROOTS:
            for path in entries(ROOT/group, skipped):
                before = path.stat()
                name = path.relative_to(ROOT).as_posix()
                redacted = 0
                if path.suffix.lower() in TEXT_SUFFIXES:
                    redacted = write_text(archive, path, name)
                else:
                    archive.write(path, name)
                after = path.stat()
                if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                    raise RuntimeError(f'Input changed while packaging: {name}')
                info = archive.getinfo(name)
                writer.writerow([name, before.st_size, info.file_size, redacted])
                database.execute('INSERT INTO files VALUES (?, ?, ?)',
                                 (name, before.st_mtime_ns, before.st_size))
                counts[group] += 1; sizes[group] += before.st_size
                if sum(counts.values()) % 10000 == 0:
                    database.commit()
                if redacted:
                    redactions.append({'path': name, 'tokens': redacted})
                now = time.monotonic()
                if now-last >= 20:
                    print(json.dumps({'files': sum(counts.values()),
                                      'source_GiB': round(sum(sizes.values())/2**30, 3),
                                      'minutes': round((now-started)/60, 1)}), flush=True)
                    last = now
        table.flush()
        manifest = {
            'archive': output.name,
            'created_utc': datetime.now(timezone.utc).isoformat(),
            'layout': 'Extract directly into the repository root (beside README.md).',
            'roots': list(ARCHIVE_ROOTS), 'files_by_root': dict(counts),
            'original_bytes_by_root': dict(sizes), 'total_files': sum(counts.values()),
            'skipped': dict(skipped), 'credential_redactions': redactions,
            'original_files_modified': False, 'experiments_run': False,
            'inventory': 'ARCHIVE_CONTENTS.csv',
            'timestamps': TIMESTAMPS,
        }
        database.commit(); database.close()
        archive.write(timestamp_file, TIMESTAMPS)
        archive.write(inventory, 'ARCHIVE_CONTENTS.csv')
        archive.writestr('ARCHIVE_MANIFEST.json', json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    inventory.unlink()
    timestamp_file.unlink()
    temporary.replace(output)
    manifest['zip_bytes'] = output.stat().st_size
    manifest['google_drive_url'] = None
    (ROOT/'data_archive.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'archive': str(output), 'files': manifest['total_files'],
                      'zip_GiB': round(manifest['zip_bytes']/2**30, 3),
                      'redacted_files': len(redactions)}), flush=True)


def verify(path):
    started = time.monotonic(); last = started
    with zipfile.ZipFile(path) as archive:
        manifest = json.loads(archive.read('ARCHIVE_MANIFEST.json'))
        expected = manifest['total_files'] + 2 + int(TIMESTAMPS in archive.NameToInfo)
        if len(archive.infolist()) != expected or len(archive.NameToInfo) != expected:
            raise RuntimeError('Archive entry count differs from its manifest, or duplicate paths exist.')
        # Read every member: zipfile checks each member's stored CRC at EOF.
        for n, info in enumerate(archive.infolist(), 1):
            relative = Path(info.filename)
            if relative.is_absolute() or '..' in relative.parts:
                raise RuntimeError(f'Invalid extraction path: {info.filename}')
            with archive.open(info) as member:
                while member.read(2**20):
                    pass
            now = time.monotonic()
            if now-last >= 20:
                print(json.dumps({'checked': n, 'total': expected,
                                  'minutes': round((now-started)/60, 1)}), flush=True)
                last = now
        with archive.open('ARCHIVE_CONTENTS.csv') as source:
            rows = csv.DictReader(io.TextIOWrapper(source, encoding='utf-8', newline=''))
            count = 0
            for row in rows:
                if archive.getinfo(row['archive_path']).file_size != int(row['archive_bytes']):
                    raise RuntimeError(f"Inventory size mismatch: {row['archive_path']}")
                count += 1
        if count != manifest['total_files']:
            raise RuntimeError('Inventory row count differs from manifest.')
    print(json.dumps({'status': 'passed', 'files': count,
                      'all_zip_members_read': True, 'experiments_run': False}), flush=True)


def add_timestamps(path):
    """Add original chronology to a ZIP built before the timestamp index existed."""
    temporary = path.with_suffix('.timestamps.sqlite3')
    database = timestamp_database(temporary)
    count = 0; started = time.monotonic(); last = started
    with zipfile.ZipFile(path, 'a', compression=zipfile.ZIP_DEFLATED, compresslevel=1,
                         allowZip64=True) as archive:
        if TIMESTAMPS in archive.NameToInfo:
            raise FileExistsError('This archive already contains its timestamp index.')
        manifest = json.loads(archive.read('ARCHIVE_MANIFEST.json'))
        for info in archive.infolist():
            if info.filename in ('ARCHIVE_MANIFEST.json', 'ARCHIVE_CONTENTS.csv'):
                continue
            source = ROOT/info.filename
            stat = source.stat()
            database.execute('INSERT INTO files VALUES (?, ?, ?)',
                             (info.filename, stat.st_mtime_ns, stat.st_size))
            count += 1
            if count % 10000 == 0:
                database.commit()
            now = time.monotonic()
            if now-last >= 20:
                print(json.dumps({'timestamp_rows': count,
                                  'minutes': round((now-started)/60, 1)}), flush=True)
                last = now
        if count != manifest['total_files']:
            raise RuntimeError('Timestamp index file count differs from archive manifest.')
        database.commit(); database.close()
        archive.write(temporary, TIMESTAMPS)
    temporary.unlink()
    metadata = ROOT/'data_archive.json'
    public = json.loads(metadata.read_text())
    public.update(timestamps=TIMESTAMPS, zip_bytes=path.stat().st_size)
    metadata.write_text(json.dumps(public, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'timestamp_rows': count, 'zip_GiB': round(path.stat().st_size/2**30, 3)}), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    command = sub.add_parser('build')
    command.add_argument('--output', type=Path, required=True)
    command = sub.add_parser('verify')
    command.add_argument('archive', type=Path)
    command = sub.add_parser('add-timestamps')
    command.add_argument('archive', type=Path)
    args = parser.parse_args()
    if args.command == 'build':
        build(args.output)
    elif args.command == 'verify':
        verify(args.archive)
    else:
        add_timestamps(args.archive)
