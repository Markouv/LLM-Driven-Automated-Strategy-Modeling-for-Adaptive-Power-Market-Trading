"""Replay frozen proposal generator proposals using only Gurobi for executed decisions.

Enumeration is run AFTER each Gurobi solve solely for comparison. It never
supplies a start, warm start, fallback, selected decision or economic retry.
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
from concurrent.futures import ProcessPoolExecutor, as_completed
from contextlib import redirect_stdout
from datetime import datetime
import io
import json
Path = _workspace.WorkspacePath
import shutil
import time
from zoneinfo import ZoneInfo
import gurobipy as gp
import numpy as np
import pandas as pd

import policy_replay_support as enumeration
import gurobi_policy_replay_support as gurobi
from run_policy_replay import OUT as OLD, BRANCHES, HERE, data, jwrite
from scenarios import DEFAULT_RUN
from trading import ORIGINAL, load_strategy, parameters, validate_decision, settle, rolling_stochastic, dispose
from summarize_all import independent_profit

OUT = OLD.parent/'agent_gurobi_replay_v3'
FIXED_CODE = 'from gurobi_policy_replay_support import fixed\n\ndef solve_strategy(params):\n    return fixed(params)\n'


def folder(branch, sid, week):
    return OUT/branch/f'{sid:03d}'/f'week_{week:02d}'


def load_policy(path):
    namespace = {'__name__': 'frozen_gurobi_policy'}
    exec(compile(Path(path).read_text(), str(path), 'exec'), namespace)
    return namespace['solve_strategy']


def translate(source):
    return source.replace('from policy_replay_support import ', 'from gurobi_policy_replay_support import ')


def initialize():
    OUT.mkdir(exist_ok=True)
    prior = json.loads((OLD/'protocol.json').read_text())
    protocol = dict(prior,
        created_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),
        backend='Local Gurobi 12.0.1; frozen policies from agent_reasoned_replay_v2',
        replay_type='numerical backend replacement; no new reasoning or policy proposals',
        original_run=str(OLD), new_output=str(OUT), external_api_calls=0,
        only_strategy_source_change='policy_replay_support import replaced with gurobi_policy_replay_support',
        enumeration_role='post-solve reference only; never used to choose executed decisions',
        optimal_representatives='same price pairs and quantity hinges as old enumeration; cost modeled with Gurobi linear variables and hinge inequalities',
        tie_rule='lexicographic primary original monetary cost, secondary old price-pair order then original quantity-hinge order',
        gurobi_relative_gap_target=0., gurobi_absolute_gap_target_cny=1e-9,
        gurobi_feasibility_tolerance=1e-9, gurobi_integrality_tolerance=1e-9,
        gurobi_presolve=0, gurobi_tie_primary_cost_tolerance_cny=1e-7,
        tie_implementation='two sequential Gurobi optimizations, lock reconstructed physical primary cost before minimizing original tie rank',
        baseline_replay='original fixed Gurobi model and original rolling Gurobi SAA model, freshly recomputed',
        reasoning_history='Archived original reasoning inputs/reports retained as provenance, not regenerated or used for new proposals')
    jwrite(OUT/'protocol.json', protocol)
    (OUT/'initial_strategy.py').write_text(FIXED_CODE)
    snapshot = OUT/'source_snapshot'; snapshot.mkdir(exist_ok=True)
    for name in ['gurobi_policy_replay_support.py', 'run_gurobi_policy_replay.py', 'check_gurobi_policy_backend.py',
                 'policy_replay_support.py', 'trading.py', 'scenarios.py', 'summarize_all.py']:
        _workspace.mapped_call(shutil.copy2, [0, 1], HERE/name, snapshot/name)
    for name in ['strategy_old.py', 'settlement.py']:
        _workspace.mapped_call(shutil.copy2, [0, 1], ORIGINAL/name, snapshot/('original_'+name))
    for branch in BRANCHES:
        for sid in range(1, 51):
            for week in (1, 2, 3):
                source = OLD/branch/f'{sid:03d}'/f'week_{week:02d}'
                dest = folder(branch, sid, week); dest.mkdir(parents=True, exist_ok=True)
                original_code = (source/'proposal.py').read_text()
                changed = translate(original_code)
                target = dest/'proposal.py'
                if target.exists(): assert target.read_text() == changed
                else: target.write_text(changed)
                _workspace.mapped_call(shutil.copy2, [0, 1], source/'proposal.py', dest/'original_proposal.py')
                for name in ['agent_input.json', 'agent_decision.json', 'attribution_report.json', 'previous_strategy.py']:
                    if (source/name).exists(): _workspace.mapped_call(shutil.copy2, [0, 1], source/name, dest/('original_'+name))
                for name in ['proposal_inputs.npz', 'historical_validation_inputs.npz', 'strategy_modification.txt']:
                    _workspace.mapped_call(shutil.copy2, [0, 1], source/name, dest/name)
                jwrite(dest/'replay_provenance.json', dict(original_folder=str(source),
                    source_change='import backend only', strategy_body_unchanged=True,
                    new_policy_proposals=0, external_api_calls=0))


def execute(solver, params, dest, stage, date):
    captured = []
    def observe(current, upper, outcomes, weights, price_grid, capped, result):
        ref = enumeration.expected_cap(current, upper, outcomes, weights) if capped else enumeration.expected_two_price(current, upper, outcomes, weights, price_grid)
        objective_diff = float(result['obj_value']-ref['obj_value'])
        if abs(objective_diff) > 1e-4:
            raise RuntimeError(f'Gurobi/enumeration objective mismatch: {dest}, {stage}, {date}, {objective_diff}')
        stem = f'{stage}_{date}'
        _workspace.mapped_call(np.savez_compressed, [0], dest/f'{stem}_solver_inputs.npz', current=current, upper=upper, outcomes=outcomes,
            weights=np.array([]) if weights is None else weights,
            price_grid=np.array([]) if price_grid is None else price_grid,
            weights_are_default=weights is None, unrestricted_price_grid=price_grid is None, capped=capped)
        comparison = dict(date=date, stage=stage, solver='Gurobi',
            objective_difference_cny=objective_diff,
            max_quantity_difference=float(abs(result['Q_bid']-ref['Q_bid']).max()),
            max_price_difference=float(abs(result['P_bid']-ref['P_bid']).max()),
            changed_quantity_hours=int((abs(result['Q_bid']-ref['Q_bid']) > 1e-6).sum()),
            changed_price_hours=int((abs(result['P_bid']-ref['P_bid']) > 1e-6).any(axis=1).sum()))
        jwrite(dest/f'{stem}_solver_trace.json', dict(**comparison,
            gurobi_objective_cny=result['obj_value'], enumeration_objective_cny=ref['obj_value'],
            gurobi_Q_bid=result['Q_bid'], gurobi_P_bid=result['P_bid'],
            enumeration_Q_bid=ref['Q_bid'], enumeration_P_bid=ref['P_bid'],
            hourly=result['solver_trace']))
        captured.append((ref, comparison))
    gurobi.set_observer(observe)
    try: result = solver(params)
    finally: gurobi.set_observer(None)
    assert len(captured) == 1
    validate_decision(result, params)
    reference, comparison = captured[0]
    return result, reference, comparison


def baseline_models(sid, f, a, dates):
    path = OUT/'baselines'/f'{sid:03d}'; path.mkdir(parents=True, exist_ok=True)
    if (path/'completed.json').exists():
        df = _workspace.mapped_call(pd.read_csv, [0], path/'daily.csv')
        return df, {r.date: float(r.profit) for r in df[df.method == 'fixed'].itertuples()}
    original = load_strategy(ORIGINAL/'strategy_old.py', f'gurobi_baseline_{sid}')
    archived = _workspace.mapped_call(pd.read_csv, [0], DEFAULT_RUN/f'results/formal/baselines_{sid:03d}.csv')
    rows = []; bids = []; traces = []
    for d in range(3, 28):
        params = parameters(f[d])
        for method in (('fixed',) if d < 7 else ('fixed', 'rolling_stochastic')):
            result = original(params) if method == 'fixed' else rolling_stochastic(params, f[d-7:d], a[d-7:d])
            validate_decision(result, params)
            actual = settle(result, a[d])
            model = result.get('_model')
            trace = dict(date=str(dates[d]), method=method, solver='Gurobi', status=2, status_name='OPTIMAL', objective_cny=float(result['obj_value']))
            if model is not None:
                trace.update(status=int(model.Status), runtime_seconds=float(model.Runtime),
                    objective_bound_cny=float(model.ObjBound), mip_gap=float(model.MIPGap))
            if d >= 7:
                old_profit = archived.loc[(archived.date == str(dates[d])) & (archived.method == method), 'profit'].item()
                trace['profit_difference_from_archive_cny'] = actual['profit']-old_profit
                assert abs(actual['profit']-old_profit) < 1e-4
            rows.append(dict(scenario_id=sid, date=str(dates[d]), method=method, **actual))
            bids.append(dict(date=str(dates[d]), method=method, Q_bid=result['Q_bid'], P_bid=result['P_bid']))
            traces.append(trace); dispose(result)
    df = pd.DataFrame(rows); df.to_csv(path/'daily.csv', index=False)
    jwrite(path/'decisions.json', bids); jwrite(path/'solver_trace.json', traces)
    jwrite(path/'completed.json', dict(scenario_id=sid, solved_daily_models=len(rows), solver='Gurobi'))
    return df, {r.date: float(r.profit) for r in df[df.method == 'fixed'].itertuples()}


def one_scene(sid):
    started = time.perf_counter()
    # Suppress startup license banner; no credentials/configurations are read.
    with redirect_stdout(io.StringIO()): gp.setParam('OutputFlag', 0)
    f, a, dates = data(sid)
    _, fixed_profit = baseline_models(sid, f, a, dates)
    for branch in BRANCHES:
        for week in (1, 2, 3):
            dest = folder(branch, sid, week)
            if (dest/'completed.json').exists(): continue
            old = OLD/branch/f'{sid:03d}'/f'week_{week:02d}'
            start = 7*week; hf, ha, hd = f[start-7:start], a[start-7:start], dates[start-7:start]
            assert dest.joinpath('proposal.py').read_text() == translate(old.joinpath('proposal.py').read_text())
            previous = OUT/'initial_strategy.py' if week == 1 else folder(branch, sid, week-1)/'accepted_strategy.py'
            _workspace.mapped_call(shutil.copy2, [0, 1], previous, dest/'previous_strategy.py')
            candidate = load_policy(dest/'proposal.py'); validation = []; comparisons = []
            old_val = _workspace.mapped_call(pd.read_csv, [0], old/'validation_daily.csv').set_index('date')
            for d in range(3, 7):
                date = str(hd[d]); params = parameters(hf[d], hf[:d], ha[:d])
                result, reference, cmp = execute(candidate, params, dest, 'validation', date)
                value = settle(result, ha[d])['profit']; enum_value = settle(reference, ha[d])['profit']
                assert abs(enum_value-old_val.loc[date, 'candidate_profit']) < 1e-5
                cmp.update(profit_difference_cny=value-enum_value,
                    archived_profit_difference_cny=value-old_val.loc[date, 'candidate_profit'])
                comparisons.append(cmp)
                validation.append(dict(date=date, history_end=str(hd[d-1]), history_days=d,
                    candidate_profit=value, fixed_profit=fixed_profit[date],
                    gain_vs_fixed=value-fixed_profit[date], enumeration_candidate_profit=enum_value))
            gains = np.array([r['gain_vs_fixed'] for r in validation])
            passed = bool(gains.sum() > .01 and (gains >= -.01).sum() >= 3)
            original_gate = json.loads((old/'economic_acceptance.json').read_text())
            gate = dict(passed=passed, cumulative_gain_vs_fixed_cny=float(gains.sum()),
                noninferior_days=int((gains >= -.01).sum()), information_end=str(hd[-1]),
                proposal_end=str(hd[2]), candidate_count=1, daily=validation,
                original_passed=original_gate['passed'], acceptance_changed=passed != original_gate['passed'])
            jwrite(dest/'economic_acceptance.json', gate)
            pd.DataFrame(validation).to_csv(dest/'validation_daily.csv', index=False)
            (dest/'accepted_strategy.py').write_text((dest/'proposal.py').read_text() if passed else FIXED_CODE)
            solver = load_policy(dest/'accepted_strategy.py'); rows = []; decisions = []; independent_error = 0.
            old_realized = _workspace.mapped_call(pd.read_csv, [0], old/'realized_daily.csv').set_index('date')
            for d in range(start, start+7):
                date = str(dates[d]); params = parameters(f[d], f[d-7:d], a[d-7:d])
                result, reference, cmp = execute(solver, params, dest, 'deployment', date)
                actual = settle(result, a[d]); enum_value = settle(reference, a[d])['profit']
                q, seg, p = (np.asarray(result[k]) for k in ('Q_bid', 'Q_bid_segment', 'P_bid'))
                independent = independent_profit(q[None], seg[None], p[None], a[d:d+1])[0]
                independent_error = max(independent_error, abs(actual['profit']-independent)); assert independent_error < 1e-4
                cmp.update(profit_difference_cny=actual['profit']-enum_value,
                    archived_profit_difference_cny=actual['profit']-old_realized.loc[date, 'profit'])
                if passed == original_gate['passed']:
                    assert abs(enum_value-old_realized.loc[date, 'profit']) < 1e-5
                comparisons.append(cmp)
                rows.append(dict(scenario_id=sid, method=branch, week=week, date=date, history_end=str(dates[d-1]), **actual))
                decisions.append(dict(date=date, Q_bid=q, Q_bid_segment=seg, P_bid=p))
            pd.DataFrame(rows).to_csv(dest/'realized_daily.csv', index=False)
            pd.DataFrame(comparisons).to_csv(dest/'solver_comparison.csv', index=False)
            jwrite(dest/'decisions.json', decisions)
            jwrite(dest/'completed.json', dict(scenario_id=sid, branch=branch, week=week,
                accepted=passed, acceptance_changed=gate['acceptance_changed'], candidate_count=1,
                executed_solver='Gurobi', policy_evaluations=len(comparisons),
                gurobi_hour_models=len(comparisons)*24, external_api_calls=0,
                independent_settlement_max_error_cny=independent_error))
    return dict(scenario_id=sid, completed_updates=6, seconds=round(time.perf_counter()-started, 2))


def main():
    p = argparse.ArgumentParser(); p.add_argument('--workers', type=int, default=4)
    p.add_argument('--scenarios', type=int, nargs='*'); args = p.parse_args()
    initialize(); ids = args.scenarios or list(range(1, 51))
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        jobs = [pool.submit(one_scene, sid) for sid in ids]
        for future in as_completed(jobs): print(json.dumps(future.result()), flush=True)
    print(json.dumps(dict(completed_updates=len(list(OUT.glob('*/*/week_*/completed.json'))), output=str(OUT))), flush=True)


if __name__ == '__main__': main()
