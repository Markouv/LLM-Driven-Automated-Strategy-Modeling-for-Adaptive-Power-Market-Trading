"""Independent cash-attribution checks; optional real Gurobi integration day."""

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

Path = _workspace.WorkspacePath
import argparse
import copy
import json
import tempfile

import numpy as np

from attribution.code.experiments.PJM.storage_pv.pjm_storage_pv_50.attribution import (KEYS, attribute_day, build_report, compare_null_replay,
                         exact_shapley, plain)
from policy_support import fixed_distribution


def fixture():
    f = {k: np.zeros(24 if k.startswith('da_') else 48) for k in KEYS}
    actual = {k: np.full_like(f[k], v) for k, v in zip(KEYS, [1., 2., .4, .6])}
    return f, actual, fixed_distribution(f)


def test_algebra_and_replay():
    f, actual, distribution = fixture()
    calls = []

    def runner(forecast, truth, d, overrides=None):
        overrides = overrides or {}
        calls.append(tuple(overrides))
        x = [float(np.asarray(overrides.get(k, d['center'][k])).mean()) for k in KEYS]
        da, rt, deg = 10*x[0]+6*x[0]*x[1], -3*x[1]+4*x[2], 2*x[3]
        cash = dict(da_revenue=da, rt_deviation_revenue=rt,
                    degradation_cost=deg, curtailment_cost=0., net_profit=da+rt-deg)
        actions = {k: np.zeros(48) for k in ('net_injection', 'charge', 'discharge', 'pv_used', 'curtailment')}
        actions.update(da_commitment=np.zeros(24), energy=np.zeros(49), soc=np.zeros(49))
        return dict(profit=cash['net_profit'], cash_components=cash, actions=actions)

    expected = runner(f, actual, distribution)
    calls.clear()
    with tempfile.TemporaryDirectory() as tmp:
        report = attribute_day(f, actual, distribution, expected, Path(tmp)/'day', runner)
        assert len(calls) == 16 and len(set(calls)) == 16
        np.testing.assert_allclose(list(report['monetary_contributions_usd'].values()), [16., 0., 1.6, -1.2], atol=1e-10)
        assert report['signed_profit_component_contributions_usd']['rt_pv']['degradation_cost'] < 0
        assert report['null_replay_check']['status'] == 'passed'
        attribute_day(f, actual, distribution, expected, Path(tmp)/'day', runner)
        assert len(calls) == 16, 'Exact persisted cache should not invoke runner'
        changed = copy.deepcopy(distribution)
        changed['center']['da_price'][0] = 1.
        try:
            attribute_day(f, actual, changed, expected, Path(tmp)/'day', runner)
        except ValueError:
            pass
        else:
            raise AssertionError('Changed inputs reused stale cache')
    bad = copy.deepcopy(expected)
    bad['actions']['soc'][1] = .1
    try:
        compare_null_replay(expected, bad)
    except AssertionError:
        pass
    else:
        raise AssertionError('Profit-only matching hid a state-path mismatch')
    days = [dict(date=f'2025-06-{i:02d}', forecast=f, actual=actual,
                 deployed_distribution=distribution, deployed_result=expected, fixed_result=expected)
            for i in (8, 9, 10)]
    calls.clear()
    both = build_report(days, runner=runner)
    assert len(calls) == 48, 'Identical layers require only one exact coalition set per day'
    assert both['fixed_reference']['monetary_contributions_usd'] == both['current_policy']['monetary_contributions_usd']
    assert all(x['reused_exactly_identical_reference_distribution'] for x in both['current_policy']['days'])
    try:
        exact_shapley(np.zeros(15))
    except ValueError:
        pass
    else:
        raise AssertionError('Missing coalition accepted')
    return dict(status='passed', exact_interaction_split=True, signed_costs=True,
                full_coalition_coverage=True, state_replay_mismatch_detected=True,
                persisted_cache_inputs_checked=True, identical_layers_reused=True)


def integration():
    from model import run_day, clear_caches
    root = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
    source = (root / _workspace.resolve_path('code/data/scenarios/PJM/storage_pv/scenario_review_v1'))
    out = (root / _workspace.resolve_path('code/attribution/results/PJM/storage_pv/supporting/model_validation/attribution_day_001_20250608'))
    fz, az = _workspace.mapped_call(np.load, [0], source/'scenarios/formal/formal_001.npz'), _workspace.mapped_call(np.load, [0], source/'truth.npz')
    index = 7
    forecast = {k: fz[k][index] for k in KEYS}
    actual = {k: az[k][index] for k in KEYS}
    distribution = fixed_distribution(forecast)
    expected = run_day(forecast, actual, distribution)
    clear_caches()
    report = attribute_day(forecast, actual, distribution, expected, out/'coalitions')
    out.mkdir(parents=True, exist_ok=True)
    (out/'integration_report.json').write_text(json.dumps(plain(report), ensure_ascii=False, indent=2)+'\n')
    return dict(status='passed', solver='Gurobi', coalition_count=report['coalition_count'],
                null_replay=report['null_replay_check'], output=str(out))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--integration', action='store_true')
    args = parser.parse_args()
    result = {'independent_algebra': test_algebra_and_replay()}
    if args.integration:
        result['gurobi_integration'] = integration()
    print(json.dumps(result, ensure_ascii=False, indent=2))
