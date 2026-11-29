"""Read-only final bound check against the existing common-constraint oracle.

This does not regenerate strategies, select results, or publish a fifth method.
Run only after the complete four-method daily table has been audited/exported.
"""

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
import numpy as np
import pandas as pd
from scenarios import DEFAULT_RUN
from summarize_all import independent_profit, check_decisions


def verify():
    out = DEFAULT_RUN/'agent_full_period_v4'
    daily = _workspace.mapped_call(pd.read_csv, [0], out/'comparison_daily.csv')
    assert len(daily) == 72200 and not daily.duplicated(['scenario_id','method','date']).any()
    oracle = _workspace.mapped_call(pd.read_csv, [0], DEFAULT_RUN/'groundtruth_reference_daily.csv')
    assert len(oracle) == 18050 and not oracle.duplicated(['scenario_id','date']).any()
    with _workspace.mapped_call(np.load, [0], DEFAULT_RUN/'truth.npz') as z:
        actual, dates = z['actual'][7:], z['dates'][7:]
    max_settlement_error = 0.
    for sid in range(1,51):
        with _workspace.mapped_call(np.load, [0], DEFAULT_RUN/f'scenarios/formal/formal_{sid:03d}.npz') as z:
            forecast = z['forecast'][7:]
        with _workspace.mapped_call(np.load, [0], DEFAULT_RUN/f'results/groundtruth/groundtruth_{sid:03d}.npz') as z:
            q, seg, prices = (z[k] for k in ('Q_bid','Q_bid_segment','P_bid'))
        check_decisions(q,seg,prices,forecast)
        saved = oracle[oracle.scenario_id == sid].sort_values('date')
        assert saved.date.tolist() == dates.tolist()
        error = float(abs(independent_profit(q,seg,prices,actual)-saved.profit.to_numpy()).max())
        assert error < 1e-4
        max_settlement_error = max(max_settlement_error,error)
    joined = daily.merge(oracle.rename(columns={'profit':'oracle_profit'}),on=['scenario_id','date'],validate='many_to_one')
    assert len(joined) == len(daily)
    headroom = joined.oracle_profit-joined.profit
    assert (headroom >= -1e-4).all(), 'A method exceeded the common-constraint perfect-information bound'
    report = dict(status='passed',scored_method_days=72200,oracle_scenario_days=18050,
        oracle_independent_settlement_max_error_cny=max_settlement_error,
        minimum_daily_headroom_cny=float(headroom.min()),
        previous_results_modified=False,optimizer_calls=0,external_api_calls=0,
        interpretation='Common-bound existing perfect-information reference only; not an attainable forecast-based strategy.')
    (out/'groundtruth_bound_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    print(json.dumps(report,ensure_ascii=False))


if __name__ == '__main__': verify()
