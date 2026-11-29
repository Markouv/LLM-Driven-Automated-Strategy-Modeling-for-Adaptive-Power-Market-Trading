#!/usr/bin/env python3
"""Static release checks: no model calls, numerical solves or result writes."""
from __future__ import annotations

import argparse
import ast
from collections import Counter
import csv
import gzip
import importlib.util
import json
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import warnings

ROOT = Path(__file__).resolve().parents[2]
TOKEN = re.compile(r'(?:sk-|AIza|xai-)[A-Za-z0-9_-]{16,}')
warnings.simplefilter('ignore', SyntaxWarning)


def public_files():
    if not (ROOT/'.git').exists():
        manifest = ROOT/'PUBLIC_FILES.txt'
        return [ROOT/name for name in manifest.read_text().splitlines() if name]
    result = subprocess.run(
        ['git', '-C', str(ROOT), 'ls-files', '--cached', '--others', '--exclude-standard', '-z'],
        capture_output=True, check=True,
    )
    return [ROOT/name for name in sorted(set(result.stdout.decode().split('\0'))) if name]


def load_paths(root, name):
    source = root/'utils/code/workspace_paths.py'
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    # This helper has only path definitions; no experiment imports or file writes.
    exec(compile(source.read_text(), str(source), 'exec'), module.__dict__)
    return module


def check_portable_paths():
    local = load_paths(ROOT, 'local_release_paths')
    with tempfile.TemporaryDirectory(prefix='apen-path-check-') as temporary:
        clone = Path(temporary).resolve()/'arbitrary-repository-name'
        directory = clone/'utils/code'; directory.mkdir(parents=True)
        for name in ('workspace_paths.py', 'path_catalog.json'):
            shutil.copyfile(ROOT/'utils/code'/name, directory/name)
        paths = load_paths(clone, 'relocated_release_paths')
        samples = ['code/data/scenarios/PJM/storage_pv/scenario_review_v1/truth.npz',
                   'code/attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4',
                   'code/rule_parsing/code/paper_analysis/collect_parsing_results.py']
        for value in samples:
            expected = clone/value.removeprefix('code/')
            assert Path(paths.resolve_path(value)) == expected, value
            historic = local.catalog()['original_project_root'] + '/' + value
            assert Path(paths.resolve_path(historic)) == expected, historic
        for old, new in local.catalog()['anchors'].items():
            if new.startswith('code/') and '/others/' not in new:
                expected = clone/new.removeprefix('code/')
                assert Path(paths.resolve_path(old)) == expected, old
        for old, new in local.catalog().get('source_aliases', {}).items():
            if '/code/' not in old:
                continue
            assert Path(paths.resolve_path(new)) == clone/old.removeprefix('code/'), new
        sample = clone/'data/timestamp_example.txt'
        sample.parent.mkdir(); sample.write_text('static path test\n')
        database = sqlite3.connect(clone/'ARCHIVE_TIMESTAMPS.sqlite3')
        database.execute('CREATE TABLE files (path TEXT PRIMARY KEY, mtime_ns INTEGER, original_bytes INTEGER)')
        timestamp = 1_700_000_000_123_456_789
        database.execute('INSERT INTO files VALUES (?, ?, ?)',
                         ('data/timestamp_example.txt', timestamp, sample.stat().st_size))
        database.commit(); database.close()
        assert paths.recorded_mtime(sample) == timestamp / 1_000_000_000
        fresh = clone/'new_output.txt'; fresh.write_text('new file\n')
        assert paths.recorded_mtime(fresh) == fresh.stat().st_mtime
        paths._timestamp_database().close()
    return local


def check_sources(paths):
    counts = Counter(); failures = []
    for path in paths:
        relative = path.relative_to(ROOT)
        if not path.is_file():
            failures.append(f'Non-file Git entry: {relative}'); continue
        if path.stat().st_size > 100*2**20:
            failures.append(f'File exceeds ordinary Git size limit: {relative}')
        if path.suffix not in ('.py', '.ipynb', '.json', '.md', '.txt', '.sh', '.mjs', '.cff'):
            continue
        text = path.read_text(errors='replace')
        if TOKEN.search(text):
            failures.append(f'Credential-shaped value: {relative}')
        if path.suffix == '.py':
            ast.parse(text, filename=str(relative)); counts['python_files'] += 1
        elif path.suffix == '.ipynb':
            notebook = json.loads(text)
            for index, cell in enumerate(notebook.get('cells', [])):
                if cell.get('cell_type') == 'code':
                    ast.parse(''.join(cell.get('source', [])), filename=f'{relative}:cell{index}')
                    if cell.get('outputs'):
                        failures.append(f'Notebook has saved output: {relative}:cell{index}')
            counts['notebooks'] += 1
        elif path.suffix == '.json':
            json.loads(text); counts['json_files'] += 1
        elif path.suffix == '.sh':
            subprocess.run(['bash', '-n', str(path)], check=True, capture_output=True)
            counts['shell_files'] += 1
        if path.suffix == '.py':
            for node in ast.walk(ast.parse(text)):
                if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                        and node.func.attr == 'mapped_call'
                        and (len(node.args) < 2 or not isinstance(node.args[1], (ast.List, ast.Tuple)))):
                    failures.append(f'Incomplete path adapter: {relative}:{node.lineno}')
        if ('code' in relative.parts and 'results' not in relative.parts
                and path.name != 'path_catalog.json'):
            if re.search(r'/(?:Users|home)/[^/]+/', text):
                failures.append(f'Personal absolute source path: {relative}')
        if path.name in ('llm_config.local.json', 'config.json', '.env', 'gurobi.lic'):
            failures.append(f'Private configuration in public file set: {relative}')
    if failures:
        raise RuntimeError('\n'.join(failures))
    return dict(counts)


def check_data(paths):
    checked = set(); failures = []
    def require(relative):
        if relative and relative not in checked:
            checked.add(relative)
            # Extracting the original ZIP can restore an index with old source
            # names. Resolve those names through the same catalog as the code.
            if not Path(paths.resolve_path(ROOT/relative)).exists(): failures.append(relative)
    parsing = ROOT/'rule_parsing/results/paper/PARSING_SOURCES.csv'
    with parsing.open(encoding='utf-8-sig', newline='') as source:
        rows = list(csv.DictReader(source))
    assert len(rows) == 39, 'Expected the 39 paper annotation sources.'
    for row in rows:
        require(row['annotated_outputs']); require(row['evaluations_directory'])
    count = 0
    with gzip.open(ROOT/'attribution/results/STRATEGY_CASES.csv.gz', 'rt', encoding='utf-8-sig', newline='') as source:
        for row in csv.DictReader(source):
            for key in ('case_directory', 'proposal', 'deployed_strategy', 'acceptance', 'completed'):
                require(row[key])
            count += 1
    with (ROOT/'attribution/results/STRATEGY_RUNS.csv').open(encoding='utf-8-sig', newline='') as source:
        for row in csv.DictReader(source):
            require(row['result_path']); require(row['code_path'])
    for relative in ('data/scenarios/PJM/storage_pv/scenario_review_v1/truth.npz',
                     'attribution/results/ANEM/shared/australia_adaptive_v1/aligned_inputs.npz',
                     'rule_parsing/results/coverage/evidence/source_instances.json'):
        require(relative)
    if failures:
        raise RuntimeError('Missing indexed files/directories:\n'+'\n'.join(failures[:100]))
    # Compare original frozen sources, not portable release text, with saved snapshots.
    code = ROOT/'attribution/code/experiments/SHANXI/retailer/shanxi_retailor_50'
    original = ROOT/'attribution/code/strategies/SHANXI/retailer'
    saved = ROOT/'attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4/source_snapshot'
    comparisons = 0
    for snapshot in saved.iterdir():
        if snapshot.suffix not in ('.py', '.mjs'): continue
        live = (original/snapshot.name.removeprefix('original_') if snapshot.name.startswith('original_')
                else code/snapshot.name)
        if not Path(paths.resolve_path(live)).is_file():
            continue  # Submission scripts are not part of the numerical runtime.
        assert paths.original_source_path(live).read_bytes() == snapshot.read_bytes(), snapshot.name
        comparisons += 1
    for window, folder in (('3d', 'agent_three_day_v1'), ('14d', 'agent_fourteen_day_v1')):
        runner = code/('replay_three_day_saved.py' if window == '3d' else 'replay_fourteen_day_saved.py')
        tree = ast.parse(runner.read_text())
        names = next(ast.literal_eval(node.value) for node in tree.body
                     if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'RUNTIME_SOURCES' for t in node.targets))
        saved = ROOT/f'attribution/results/SHANXI/retailer/lookback_{window}'/folder/'source_snapshot'
        for name in names:
            assert paths.original_source_path(code/name).read_bytes() == (saved/paths.archived_source_name(name)).read_bytes(), name
            comparisons += 1
        for name in ('strategy_old.py', 'settlement.py'):
            assert paths.original_source_path(original/name).read_bytes() == (saved/('original_'+name)).read_bytes(), name
            comparisons += 1
    code = ROOT/'attribution/code/experiments/PJM/storage_pv/pjm_storage_pv_50'
    saved = ROOT/'attribution/results/PJM/storage_pv/lookback_7d/agent_seven_day_v1/rolling_completion_v1/source_snapshot'
    for name in ('model.py', 'policy_support.py', 'run_experiment.py'):
        assert paths.original_source_path(code/name).read_bytes() == (saved/paths.archived_source_name(name)).read_bytes(), name
        comparisons += 1
    for relative, function_name in [
        ('attribution/code/experiments/ANEM/shared/market_models.py', 'thermal'),
        ('attribution/code/experiments/ANEM/storage/rolling_stochastic/battery_model.py', 'solve_bess_bidding'),
    ]:
        live = ROOT/relative
        frozen = paths.original_source_path(live)
        def function_tree(path):
            return ast.dump(next(node for node in ast.parse(path.read_text()).body
                                 if isinstance(node, ast.FunctionDef) and node.name == function_name))
        assert function_tree(live) == function_tree(frozen), relative
    return {'parsing_sources': len(rows), 'strategy_cases': count,
            'indexed_paths_checked': len(checked), 'frozen_source_comparisons': comparisons,
            'anem_model_function_comparisons': 2}


def check_paper_entries(files):
    """Check the public layout and selected assets without importing experiments."""
    names = {path.relative_to(ROOT).as_posix() for path in files}
    assert not any(re.search(r'_v\d+(?=[_.\-/]|$)', name) for name in names), 'Versioned public path'
    root = 'attribution/code/experiments/ANEM/'
    for asset, recorded_asset in [('storage', 'battery'), ('thermal', 'thermal')]:
        name = root + asset + '/rolling_stochastic/run.py'
        assert name in names
        tree = ast.parse((ROOT/name).read_text())
        main = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == 'main')
        selected = [node for node in ast.walk(main) if isinstance(node, ast.List)
                    and node.elts and all(isinstance(x, ast.Constant) and x.value in ('thermal', 'battery') for x in node.elts)]
        assert selected and all([x.value for x in node.elts] == [recorded_asset] for node in selected), name
        assert any(isinstance(node, ast.Call) and node.args
                   and isinstance(node.args[0], ast.Constant) and node.args[0].value == '--output'
                   and any(k.arg == 'required' and isinstance(k.value, ast.Constant) and k.value.value is True for k in node.keywords)
                   for node in ast.walk(main)), name
    assert root+'shared/market_models.py' in names
    assert root+'shared/market_audit.py' in names
    return 'passed'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--with-data', action='store_true', help='Also check extracted archive references and source snapshots')
    args = parser.parse_args()
    files = public_files()
    result = {'public_files': len(files), **check_sources(files)}
    result['paper_entry_checks'] = check_paper_entries(files)
    paths = check_portable_paths()
    result['relocated_path_checks'] = 'passed'
    if args.with_data:
        result.update(check_data(paths))
    result.update(status='passed', model_calls=0, solver_calls=0, experiment_results_written=0)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
