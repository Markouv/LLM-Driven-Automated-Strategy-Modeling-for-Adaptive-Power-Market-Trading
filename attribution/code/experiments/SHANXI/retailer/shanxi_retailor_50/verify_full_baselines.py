"""Re-solve both unchanged 361-day Gurobi baselines and retain quality traces.

Outputs only enter v4/baseline_solver_verification. Existing formal archives are
never edited, and stdout exposes coverage/status rather than future profits.
"""
from __future__ import annotations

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


import argparse
import ast
from concurrent.futures import ProcessPoolExecutor, as_completed
from contextlib import redirect_stdout
from datetime import datetime
import inspect
import io
import json
Path = _workspace.WorkspacePath
import shutil
import time
from zoneinfo import ZoneInfo

import gurobipy as gp
from gurobipy import GRB
import numpy as np
import pandas as pd

from audit_full_policy_replay import OUT, MONEY_TOL, QUALITY_TOL, require, close, same, settlement_components, read_json, write_json
from scenarios import DEFAULT_RUN
from trading import ORIGINAL, load_strategy, parameters, validate_decision, settle, dispose, solve_sample_average

METHODS = ('fixed', 'rolling_stochastic')


def solve_sample_average_with_trace(params, outcomes):
    outcomes=np.asarray(outcomes);K=len(outcomes);T=24
    m=gp.Model('retailor_fixed_model_rolling_saa');m.Params.OutputFlag=0;m.Params.Threads=1
    upper=np.asarray(params['bid_quantity_upper_bound'])
    q=m.addVars(T,lb=0,ub={h:float(upper[h]) for h in range(T)},name='Q_bid')
    d=m.addVars(K,T,lb=0,name='Q_def');e=m.addVars(K,T,lb=0,name='Q_exc')
    dn=m.addVars(K,T,lb=0,name='Q_dev_neg');dp=m.addVars(K,T,lb=0,name='Q_dev_pos')
    cost=gp.LinExpr()
    for k in range(K):
        for h in range(T):
            load,lt,da=outcomes[k,h];delta=lt-da
            cleared=int(lt<=2000)*q[h]
            m.addConstr(d[k,h]>=.30*load-q[h]);m.addConstr(e[k,h]>=q[h]-1.08*load)
            m.addConstr(dn[k,h]>=.20*load-cleared);m.addConstr(dp[k,h]>=cleared-.55*load)
            cost+=(delta*cleared+1.5*max(delta,0)*d[k,h]+1.2*max(-delta,0)*e[k,h]
                   +1.1*max(delta,0)*dn[k,h]+.9*max(-delta,0)*dp[k,h])/K
    m.setObjective(cost,GRB.MINIMIZE);m.optimize()
    if m.Status!=GRB.OPTIMAL:raise RuntimeError(f'SAA optimization status {m.Status}')
    bid=np.array([q[h].X for h in range(T)])
    result=dict(Q_bid=bid,Q_bid_segment=np.repeat((bid/2)[:,None],2,axis=1),P_bid=np.full((T,2),2000.),
                Q_LT_clear=bid*(np.asarray(params['lt_price'])<=2000),obj_value=float(m.ObjVal),internal_scenarios=K)
    result['_model']=m
    return result


def check_rolling_expression_copy():
    """Only keep the solved model alive; the entire model-building AST is equal."""
    original = ast.parse(inspect.getsource(solve_sample_average)).body[0]
    copied = ast.parse(inspect.getsource(solve_sample_average_with_trace)).body[0]
    # Original ends with m.dispose(); return result. Copy ends with
    # result['_model']=m; return result. Everything preceding them is identical.
    require(ast.dump(ast.Module(body=original.body[:-2], type_ignores=[])) ==
        ast.dump(ast.Module(body=copied.body[:-2], type_ignores=[])), 'Rolling baseline algebra differs from trading.solve_sample_average')


def model_trace(model):
    require(model is not None and model.Status == GRB.OPTIMAL, 'Original baseline did not return an OPTIMAL model')
    integer = bool(model.IsMIP)
    quality = dict(max_constraint_violation=float(model.ConstrVio), max_bound_violation=float(model.BoundVio),
        max_integer_violation=float(model.IntVio) if integer else 0.)
    require(max(quality.values()) <= QUALITY_TOL, 'Baseline Gurobi solution-quality threshold exceeded')
    return dict(solver='Gurobi', gurobi_version='.'.join(map(str, gp.gurobi.version())),
        status=int(model.Status), status_name='OPTIMAL', is_mip=integer,
        objective_cny=float(model.ObjVal), objective_bound_cny=float(model.ObjBound) if integer else float(model.ObjVal),
        mip_gap=float(model.MIPGap) if integer else 0., runtime_seconds=float(model.Runtime),
        variables=int(model.NumVars), constraints=int(model.NumConstrs),
        feasibility_tolerance=float(model.Params.FeasibilityTol),
        integrality_tolerance=float(model.Params.IntFeasTol), relative_mip_gap_target=float(model.Params.MIPGap),
        **quality)


def one_scene(task):
    run, base_run, sid = task
    run, base_run = Path(run), Path(base_run)
    dest = run/'baseline_solver_verification'/f'{sid:03d}'
    if (dest/'completed.json').exists():
        info = read_json(dest/'completed.json')
        require(info['status'] == 'passed' and info['solved_days'] == 722, f'{sid}: invalid existing verification marker')
        return dict(scenario_id=sid, solved_days=722, status='already_verified', profit_output_suppressed=True)
    dest.mkdir(parents=True, exist_ok=True)
    start_clock = time.perf_counter()
    with redirect_stdout(io.StringIO()): gp.setParam('OutputFlag', 0)
    check_rolling_expression_copy()
    with _workspace.mapped_call(np.load, [0], base_run/'truth.npz', allow_pickle=False) as z: actual, dates = z['actual'], z['dates'].astype(str)
    with _workspace.mapped_call(np.load, [0], base_run/f'scenarios/formal/formal_{sid:03d}.npz', allow_pickle=False) as z: forecast = z['forecast']
    require(actual.shape == forecast.shape == (368, 24, 3), 'Full baseline input arrays')
    same(dates, pd.date_range('2024-07-07', '2025-07-09').strftime('%Y-%m-%d').to_numpy(), 'Baseline calendar')
    archived = _workspace.mapped_call(pd.read_csv, [0], base_run/f'results/formal/baselines_{sid:03d}.csv').set_index(['method', 'date'])
    require(len(archived) == 722 and archived.index.is_unique, f'{sid}: archived baseline row coverage')
    original = load_strategy(ORIGINAL/'strategy_old.py', f'full_baseline_verification_{sid}')
    rows, traces = [], []
    bids = {f'{method}_{key}': [] for method in METHODS for key in ('Q_bid', 'Q_bid_segment', 'P_bid')}
    maximum_archive_error = maximum_settlement_error = maximum_objective_error = 0.
    with _workspace.mapped_call(np.load, [0], base_run/f'results/formal/baseline_bids_{sid:03d}.npz', allow_pickle=False) as z:
        archived_bids = {method: z[method] for method in METHODS}
    for day in range(7, len(dates)):
        params = parameters(forecast[day])
        for method in METHODS:
            outcomes = forecast[day:day+1] if method == 'fixed' else np.maximum(forecast[day][None]-(forecast[day-7:day]-actual[day-7:day]), 0.)
            result = original(params) if method == 'fixed' else solve_sample_average_with_trace(params, outcomes)
            try:
                validate_decision(result, params)
                trace = model_trace(result.get('_model'))
                q, segments, prices = (np.asarray(result[key]) for key in ('Q_bid', 'Q_bid_segment', 'P_bid'))
                same(prices, np.full((24, 2), 2000.), 'Unchanged baseline price cap')
                settlement = settle(result, actual[day])
                independent = settlement_components(q, segments, prices, actual[day])
                archive = archived.loc[(method, str(dates[day]))]
                for key in independent:
                    maximum_settlement_error = max(maximum_settlement_error, close(settlement[key], independent[key], f'{sid}/{method}/{dates[day]}: independent {key}'))
                    maximum_archive_error = max(maximum_archive_error, close(settlement[key], archive[key], f'{sid}/{method}/{dates[day]}: archived {key}'))
                physical_objective = float(settlement_components(q, segments, prices, outcomes)['total_settlement'].mean())
                maximum_objective_error = max(maximum_objective_error, close(trace['objective_cny'], physical_objective, f'{sid}/{method}/{dates[day]}: model/physical objective'))
                trace.update(scenario_id=sid, method=method, date=str(dates[day]),
                    current_forecast_date=str(dates[day]),
                    history_start=None if method == 'fixed' else str(dates[day-7]),
                    history_end=None if method == 'fixed' else str(dates[day-1]), history_days=0 if method == 'fixed' else 7,
                    internal_scenarios=len(outcomes), common_quantity_bound='1.2 times unchanged current forecast load',
                    reconstructed_objective_cny=physical_objective,
                    profit_difference_from_archive_cny=float(settlement['profit']-archive.profit),
                    maximum_quantity_difference_from_archive=float(abs(q-archived_bids[method][day-7]).max()),
                    independent_settlement_error_cny=float(abs(settlement['profit']-independent['profit'])))
                traces.append(trace)
                rows.append(dict(scenario_id=sid, method=method, date=str(dates[day]), **settlement))
                for key in ('Q_bid', 'Q_bid_segment', 'P_bid'): bids[f'{method}_{key}'].append(np.asarray(result[key]).copy())
            finally:
                dispose(result)
    require(len(traces) == 722 and all(row['status'] == 2 for row in traces), f'{sid}: incomplete solver verification')
    pd.DataFrame(rows).to_csv(dest/'daily.csv', index=False)
    write_json(dest/'solver_trace.json', traces)
    _workspace.mapped_call(np.savez_compressed, [0], dest/'decisions.npz', **{key: np.stack(value) for key, value in bids.items()})
    _workspace.mapped_call(np.savez_compressed, [0], dest/'solver_inputs.npz', forecast=forecast, actual=actual, dates=dates)
    write_json(dest/'completed.json', dict(status='passed', scenario_id=sid, solved_days=722,
        scored_days_per_method=361, methods=list(METHODS), solver='Gurobi', all_statuses_optimal=True,
        maximum_gurobi_violation=max(max(row[key] for key in ('max_constraint_violation', 'max_bound_violation', 'max_integer_violation')) for row in traces),
        maximum_absolute_archive_settlement_difference_cny=maximum_archive_error,
        maximum_independent_settlement_difference_cny=maximum_settlement_error,
        maximum_model_physical_objective_difference_cny=maximum_objective_error,
        previous_results_modified=False, external_api_calls=0,
        completed_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat()))
    return dict(scenario_id=sid, solved_days=722, status='passed', seconds=round(time.perf_counter()-start_clock, 2), profit_output_suppressed=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, default=OUT)
    parser.add_argument('--base-run', type=Path, default=DEFAULT_RUN)
    parser.add_argument('--scenarios', type=int, nargs='*')
    parser.add_argument('--workers', type=int, default=2)
    args = parser.parse_args()
    ids = args.scenarios or list(range(1, 51))
    require(len(set(ids)) == len(ids) and all(1 <= sid <= 50 for sid in ids), 'Scenarios must be unique IDs in 1..50')
    require(args.workers >= 1, 'workers must be positive')
    check_rolling_expression_copy()
    output = args.run/'baseline_solver_verification'; output.mkdir(parents=True, exist_ok=True)
    snapshot = output/'source_snapshot'; snapshot.mkdir(exist_ok=True)
    for path in (Path(__file__), Path(__file__).with_name('trading.py'), ORIGINAL/'strategy_old.py'):
        target = snapshot/path.name
        if target.exists(): require(target.read_text() == path.read_text(), f'Baseline verification source changed: {path.name}')
        else: _workspace.mapped_call(shutil.copy2, [0, 1], path, target)
    protocol = dict(scenario_count=50, scored_days=361, scored_dates=['2024-07-14', '2025-07-09'],
        methods=list(METHODS), expected_day_solves=36100, solver='Gurobi', fixed_source='original strategy_old.py, model exposed only',
        rolling_source='trading.solve_sample_average algebra copied exactly; AST equality checked before retaining solved model',
        historical_days=7, outcome_rule='maximum(current_forecast minus each preceding joint forecast-minus-actual residual block, zero)',
        archived_result_role='read-only comparison; never used to choose solve results or settings',
        status_requirement='OPTIMAL', quality_tolerance=QUALITY_TOL, monetary_comparison_tolerance_cny=MONEY_TOL,
        external_api_calls=0, previous_results_modified=False, profit_output_suppressed=True)
    if not (output/'protocol.json').exists(): write_json(output/'protocol.json', protocol)
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(one_scene, (str(args.run), str(args.base_run), sid)) for sid in ids]
        for future in as_completed(futures): print(json.dumps(future.result()), flush=True)
    completed = [read_json(output/f'{sid:03d}'/'completed.json') for sid in range(1, 51) if (output/f'{sid:03d}'/'completed.json').exists()]
    info = dict(status='completed' if len(completed) == 50 else 'partial', completed_scenarios=len(completed),
        verified_day_solves=sum(row['solved_days'] for row in completed), external_api_calls=0, previous_results_modified=False,
        updated_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat())
    write_json(output/('completion.json' if len(completed) == 50 else 'progress.json'), info)
    print(json.dumps(info), flush=True)


if __name__ == '__main__':
    main()
