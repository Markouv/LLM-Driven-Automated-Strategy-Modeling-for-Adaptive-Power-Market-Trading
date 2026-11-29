"""Paths for the classified workspace and read-only references in saved records.

This module performs no experiment, network, optimizer, or file-write operation.
The catalog translates saved historical references without editing their records.
WorkspacePath also handles code/data/result files separated during organization.
"""
from __future__ import annotations

import builtins
import fnmatch
import json
import os
from pathlib import Path as NativePath
import re
import sys
import sqlite3
from functools import lru_cache

CODE_ROOT = NativePath(__file__).resolve().parents[2]
PROJECT_ROOT = CODE_ROOT.parent
DATA_ROOT = CODE_ROOT / 'data' / 'market_data'


@lru_cache(maxsize=1)
def catalog():
    return json.loads((NativePath(__file__).parent / 'path_catalog.json').read_text())


def _prefix(value, key):
    return value == key or value.startswith(key + '/')


@lru_cache(maxsize=1)
def _routes():
    data = catalog()
    forward = dict(data['anchors'])
    forward.update(data['entries'])
    reverse = {dst: src for src, dst in data['anchors'].items()}
    reverse.update(data.get('local_directories', {}))
    # A code directory formerly containing results still provides an anchor
    # for its unchanged local data/result filenames.
    for src, dst in data['entries'].items():
        if '/code/' in dst and src.startswith(('code/experiments/', 'code/cot/')):
            if NativePath(dst).suffix == '.py':
                old_parent = src.rpartition('/')[0]
                new_parent = dst.rpartition('/')[0]
                if '/code/figures/' not in dst and '/code/prompts/' not in dst:
                    reverse.setdefault(new_parent, old_parent)
    return forward, reverse


def _forward(rel):
    # Canonical data paths share code/data with the former data root.
    if re.match(r'^code/data/(market_data|rules|scenarios|scenario_plans|provenance|other_datasets)(/|$)', rel):
        return rel
    rel = re.sub(r'^(code/model_result/code_result/code/rule_ner)/(results[^/]*)', r'\1/BW/\2', rel)
    forward, _ = _routes()
    key = rel
    while key:
        if key in forward:
            return forward[key] + rel[len(key):]
        key = key.rpartition('/')[0]
    return rel


def _relative(value):
    # A Git clone may have any directory name, not only "code".
    if value == str(CODE_ROOT):
        return 'code'
    if value.startswith(str(CODE_ROOT) + '/'):
        return 'code/' + value[len(str(CODE_ROOT)) + 1:]
    original = catalog()['original_project_root']
    for prefix in (str(PROJECT_ROOT), original):
        if value == prefix:
            return ''
        if value.startswith(prefix + '/'):
            return value[len(prefix) + 1:]
    if value.startswith('/'):
        return None
    return value


def resolve_path(value):
    """Resolve a path value; file objects, descriptors and other values pass through."""
    if not isinstance(value, (str, bytes, os.PathLike)):
        return value
    raw = os.fsdecode(value)
    if '://' in raw or '\n' in raw:
        return value
    rel = _relative(raw)
    if rel is None:
        return value
    # Saved records from the pre-organization output location remain unmodified.
    rel = re.sub(r'^outputs/[0-9a-f]{8}(?:-[0-9a-f]+){4}/', 'outputs/experiments/', rel)
    rel = rel.removeprefix('./')
    if rel.startswith('../model_result/'):
        rel = 'code/' + rel[3:]
    elif rel.startswith(('model_result/', 'cot/')):
        rel = 'code/' + rel
    elif rel.startswith('rules/'):
        rel = 'code/cot/' + rel
    # Early Australian thermal scripts omitted the BW component.
    rel = re.sub(r'^(code/model_result/code_result/code/rule_ner)/(results[^/]*)', r'\1/BW/\2', rel)
    direct = _forward(rel)
    if direct != rel:
        mapped = direct
    else:
        mapped = rel
        _, reverse = _routes()
        key = rel
        while key:
            if key in reverse:
                if rel == key:
                    break
                logical = reverse[key] + rel[len(key):]
                candidate = _forward(logical)
                if candidate != logical:
                    mapped = candidate
                break
            key = key.rpartition('/')[0]
    # New parsing batches use the same market/round hierarchy as saved batches.
    m = re.match(r'^code/rule_parsing/results/(result_((?:ner|pjm|shanxi)[^/]*))(.*)$', mapped)
    if m:
        name, tag, suffix = m.groups()
        market = tag.split('_')[0].upper()
        rnd = 1 + name.count('_refine_eval') + int(name.endswith('_refine'))
        mapped = f'code/rule_parsing/results/{market}/round_{rnd}/{name}{suffix}'
    known = mapped.startswith(('code/', 'APEN/')) or mapped == 'code'
    if known or mapped != rel or raw.startswith((str(PROJECT_ROOT), catalog()['original_project_root'])):
        if mapped == 'code':
            result = str(CODE_ROOT)
        elif mapped.startswith('code/'):
            result = str(CODE_ROOT / mapped[5:])
        else:
            result = str(PROJECT_ROOT / mapped)
        return os.fsencode(result) if isinstance(value, bytes) else result
    return value


def archived_source_name(name):
    """Return the filename used by an existing experiment's frozen snapshot."""
    for current, original in catalog().get('source_aliases', {}).items():
        if NativePath(current).name == name and NativePath(current).suffix:
            return NativePath(original).name
    return name


def original_source_path(value):
    """Locate frozen experiment sources included in the downloadable archive."""
    p = NativePath(resolve_path(value))
    try:
        rel = p.relative_to(CODE_ROOT)
    except ValueError:
        return p
    # The ZIP retains the source names used when the experiments were recorded.
    logical = 'code/' + rel.as_posix()
    for current, original in sorted(catalog().get('source_aliases', {}).items(),
                                    key=lambda item: -len(item[0])):
        if _prefix(logical, current):
            logical = original + logical[len(current):]
            break
    candidate = NativePath(resolve_path(catalog()['original_sources_directory'])) / logical.removeprefix('code/')
    if not candidate.is_file():
        current = 'code/' + rel.as_posix()
        for key, archived in sorted(catalog().get('frozen_source_paths', {}).items(),
                                    key=lambda item: -len(item[0])):
            if _prefix(current, key):
                candidate = NativePath(resolve_path(archived + current[len(key):]))
                break
    if not candidate.is_file():
        raise FileNotFoundError(
            f'Missing frozen experiment source: {candidate}. '
            'Extract APEN_data_and_experiments.zip into the repository root; see DATA_DOWNLOAD.md.'
        )
    return candidate


@lru_cache(maxsize=1)
def _timestamp_database():
    index = CODE_ROOT / 'ARCHIVE_TIMESTAMPS.sqlite3'
    if not index.is_file():
        return None
    return sqlite3.connect(index.resolve().as_uri() + '?mode=ro', uri=True,
                           check_same_thread=False)


def recorded_mtime(value):
    """Read original archive chronology; new outputs use their filesystem time.

    This is provenance metadata, not a content-integrity or tamper-detection test.
    ZIP extraction cannot preserve the original nanosecond modification times.
    """
    physical = NativePath(value)
    if physical.is_absolute() and physical.is_relative_to(CODE_ROOT) and physical.is_file():
        path = physical
    else:
        path = NativePath(resolve_path(value))
    connection = _timestamp_database()
    if connection is not None:
        try:
            relative = path.relative_to(CODE_ROOT).as_posix()
        except ValueError:
            relative = None
        if relative is not None:
            row = connection.execute('SELECT mtime_ns FROM files WHERE path = ?',
                                     (relative,)).fetchone()
            if row is not None:
                return row[0] / 1_000_000_000
    return path.stat().st_mtime


def open_file(file, *args, **kwargs):
    return builtins.open(resolve_path(file), *args, **kwargs)


def join(*parts):
    return resolve_path(os.path.join(*parts))


def _logical_directory(path):
    rel = _relative(str(path))
    if rel is None:
        return None
    _, reverse = _routes()
    key = rel
    while key:
        if key in reverse:
            return reverse[key] + rel[len(key):]
        key = key.rpartition('/')[0]
    return None


@lru_cache(maxsize=1)
def _virtual_children():
    children = {}
    forward, _ = _routes()
    for src in forward:
        parts = src.split('/')
        for count in range(1, len(parts)):
            parent = '/'.join(parts[:count])
            children.setdefault(parent, set()).add(parts[count])
    return children


def _virtual_directory(path):
    return bool(_virtual_children().get(_logical_directory(path)))


def _children(path):
    logical = _logical_directory(path)
    pairs = {}
    for name in sorted(_virtual_children().get(logical, ())):
        pairs[name] = WorkspacePath(resolve_path(logical + '/' + name))
    physical = NativePath(str(path))
    if not pairs or physical.exists():
        for p in physical.iterdir():
            pairs.setdefault(p.name, WorkspacePath(p))
    return pairs


class WorkspacePath(type(NativePath())):
    """A pathlib path resolving relocated artifacts when a complete path is formed."""
    def __new__(cls, *args, **kwargs):
        if sys.version_info < (3, 12):
            value = os.path.join(*(os.fspath(a) for a in args)) if args else '.'
            return super().__new__(cls, resolve_path(value), **kwargs)
        return super().__new__(cls)

    def __init__(self, *args, **kwargs):
        if sys.version_info >= (3, 12):
            value = os.path.join(*(os.fspath(a) for a in args)) if args else '.'
            super().__init__(resolve_path(value), **kwargs)

    def __truediv__(self, key):
        return type(self)(os.path.join(str(self), os.fspath(key)))

    def __rtruediv__(self, key):
        return type(self)(os.path.join(os.fspath(key), str(self)))

    def joinpath(self, *parts):
        return type(self)(os.path.join(str(self), *(os.fspath(p) for p in parts)))

    def iterdir(self):
        yield from _children(self).values()

    def glob(self, pattern, **kwargs):
        if not _virtual_directory(self):
            yield from (type(self)(p) for p in NativePath(str(self)).glob(pattern, **kwargs))
            return
        parts = str(pattern).split('/')
        def visit(path, remaining):
            if not remaining:
                if path.exists() or _virtual_directory(path):
                    yield path
                return
            token, *tail = remaining
            if token == '**':
                yield from visit(path, tail)
                for child in _children(path).values():
                    if (child.is_dir() or _virtual_directory(child)) and not child.is_symlink():
                        yield from visit(child, remaining)
                return
            for name, child in _children(path).items():
                if fnmatch.fnmatchcase(name, token):
                    yield from visit(child, tail)
        seen = set()
        for p in visit(self, parts):
            if str(p) not in seen:
                seen.add(str(p))
                yield p

    def rglob(self, pattern, **kwargs):
        yield from self.glob('**/' + str(pattern), **kwargs)


def mapped_call(function, positions, *args, **kwargs):
    """Resolve only declared filesystem arguments; numerical arguments are unchanged."""
    values = list(args)
    for index in positions:
        if index < len(values):
            values[index] = resolve_path(values[index])
    for key in ('path', 'io', 'filepath_or_buffer', 'path_or_buf', 'fname', 'filename', 'file', 'src', 'dst'):
        if key in kwargs:
            kwargs[key] = resolve_path(kwargs[key])
    return function(*values, **kwargs)
