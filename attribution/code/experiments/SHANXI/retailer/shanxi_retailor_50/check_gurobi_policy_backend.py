"""Preflight: continuous Gurobi reference, enumeration, and frozen policies."""

# Locate the repository from this file or the notebook working directory.
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get("__file__", ".")).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents,
                         _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next(p for base in _workspace_candidates for p in (base, base / "code")
                       if (p / "rule_parsing").is_dir() and (p / "attribution").is_dir()
                       and (p / "utils" / "code" / "workspace_paths.py").is_file())
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace

import json
Path = _workspace.WorkspacePath
import time
import numpy as np
from check_policy_replay import independent_milp
import policy_replay_support as enumeration
import gurobi_policy_replay_support as gurobi
from run_policy_replay import OUT as OLD, data
from trading import parameters, validate_decision


def main():
    rng = np.random.default_rng(20261122)
    tests = []; started = time.perf_counter()
    for i in range(12):
        obs = np.column_stack([rng.uniform(70, 140, 4), rng.uniform(200, 500, 4), rng.uniform(200, 500, 4)])
        if i == 0: obs[:, 1] = [0., 300., 2000., 2100.]
        if i == 1: obs[:, 2] = obs[:, 1]
        upper = 0. if i == 2 else float(rng.uniform(80, 170))
        w = rng.uniform(.2, 1, 4); w /= w.sum()
        if i == 3: w = np.array([1., 0., 0., 0.])
        x = np.repeat(obs[:, None, :], 24, axis=1); current = x.mean(0); bounds = np.full(24, upper)
        for mode in ('free', 'cap', 'boundary'):
            if mode == 'cap':
                actual = gurobi.expected_cap(current, bounds, x, w)
                old = enumeration.expected_cap(current, bounds, x, w)
                reference = independent_milp(obs, upper, w, [2000, 2000])
            else:
                grid = None if mode == 'free' else [0., 2000.]
                actual = gurobi.expected_two_price(current, bounds, x, w, grid)
                old = enumeration.expected_two_price(current, bounds, x, w, grid)
                reference = independent_milp(obs, upper, w) if grid is None else min(independent_milp(obs, upper, w, p) for p in ([0, 0], [0, 2000], [2000, 2000]))
            error = abs(actual['obj_value']/24-reference)
            enum_error = abs(actual['obj_value']-old['obj_value'])
            assert error < 1e-4 and enum_error < 1e-4, (i, mode, error, enum_error)
            tests.append(dict(case=i, mode=mode, continuous_reference_error_cny=error,
                enumeration_objective_error_cny=enum_error,
                max_quantity_difference=float(abs(actual['Q_bid']-old['Q_bid']).max()),
                max_price_difference=float(abs(actual['P_bid']-old['P_bid']).max())))
    policies = []
    policy_cases = [(1, 1, 7), (26, 1, 7), (35, 2, 14), (43, 3, 21),
        (6, 1, 6), (15, 1, 7), (4, 1, 11), (41, 1, 11)]
    for sid, week, day, branch in [(s, w, d, b) for s, w, d in policy_cases for b in ('without_attribution', 'with_attribution')]:
        source = (OLD/branch/f'{sid:03d}'/f'week_{week:02d}'/'proposal.py').read_text()
        original = {}; changed = {}
        exec(source, original)
        exec(source.replace('from policy_replay_support import ', 'from gurobi_policy_replay_support import '), changed)
        f, a, dates = data(sid)
        params = parameters(f[day], f[max(0, day-7):day], a[max(0, day-7):day])
        r = changed['solve_strategy'](params); e = original['solve_strategy'](params)
        validate_decision(r, params)
        assert abs(r['obj_value']-e['obj_value']) < 1e-4
        assert np.max(abs(r['Q_bid']-e['Q_bid'])) < 1e-6
        assert np.max(abs(r['P_bid']-e['P_bid'])) < 1e-6
        policies.append(dict(scenario_id=sid, week=week, branch=branch, date=str(dates[day]),
            objective_error_cny=abs(r['obj_value']-e['obj_value']),
            max_quantity_difference=float(abs(r['Q_bid']-e['Q_bid']).max()),
            max_price_difference=float(abs(r['P_bid']-e['P_bid']).max())))
    report = dict(status='passed', continuous_reference_comparisons=tests,
        frozen_policy_checks=policies, elapsed_seconds=time.perf_counter()-started)
    out = OLD.parent/'agent_gurobi_replay_v3'; out.mkdir(exist_ok=True)
    (out/'backend_preflight.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps(dict(status='passed', reference_checks=len(tests), frozen_policy_checks=len(policies),
        maximum_reference_error_cny=max(x['continuous_reference_error_cny'] for x in tests),
        maximum_policy_quantity_difference=max(x['max_quantity_difference'] for x in policies),
        seconds=report['elapsed_seconds'])))


if __name__ == '__main__': main()
