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
import json
import numpy as np
from attribution.code.experiments.ANEM.shared.market_models import PARAMS,write,solve,settle
from attribution.code.experiments.ANEM.shared.market_audit import eq,verify
from run import OUT, GRID

def main():
    global OUT
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--through')
    parser.add_argument('--run-dir', type=Path, required=True)
    args = parser.parse_args()
    OUT = args.run_dir.resolve()
    if not args.through:
        assert (OUT / 'execution_completion.json').exists()
    count = 0
    validation_count = 0
    max_obj = 0.0
    max_cash = 0.0
    replays = []
    with _workspace.mapped_call(np.load, [0], OUT / 'aligned_inputs.npz') as data:
        f = data['forecast_energy']
        a = data['actual']
        dates = data['dates']
        for asset in ['thermal']:
            for (i, date) in enumerate(dates):
                if date < '2025-02-01' or (args.through and date > args.through):
                    continue
                dest = OUT / asset / date
                sel = json.loads((dest / 'selection.json').read_text())
                start = i - 7
                assert sel['history_dates'] == list(dates[start:i]) and sel['validation_dates'] == list(dates[i - 4:i])
                scores = []
                for strength in GRID:
                    vals = []
                    for j in range(i - 4, i):
                        p = dest / 'validation' / dates[j] / ('alpha_' + str(strength))
                        with _workspace.mapped_call(np.load, [0], p / 'inputs.npz') as z:
                            eq(z['forecast'], f[j], 0)
                            eq(z['history_forecast'], f[start:j], 0)
                            eq(z['history_actual'], a[start:j], 0)
                            eq(z['actual'], a[j], 0)
                            assert np.array_equal(z['history_dates'], dates[start:j])
                            assert dates[j] < date
                            raw = f[j][None] + strength * (a[start:j, :, 0] - f[start:j])
                            eq(z['raw_energy_scenarios'], raw, 0)
                            sc = np.clip(raw, -1000, 20300)
                            eq(z['energy_scenarios'], sc, 0)
                            eq(z['weights'], np.full(len(sc), 1 / len(sc)), 0)
                        r = json.loads((p / 'result.json').read_text())
                        cash = json.loads((p / 'settlement.json').read_text())
                        (e, c) = verify(asset, r, sc, a[j], cash)
                        max_obj = max(max_obj, e)
                        max_cash = max(max_cash, c)
                        vals.append(cash['profit_aud'])
                        assert (p / 'model.lp').exists()
                        validation_count += 1
                    expected = sel['candidates'][len(scores)]
                    assert expected['alpha'] == strength
                    eq(expected['profits_aud'], vals, 1e-07)
                    eq(expected['sum_profit_aud'], sum(vals), 1e-06)
                    scores.append(sum(vals))
                selected = next((alpha for (alpha, s) in zip(GRID, scores) if s >= max(scores) - 0.01))
                assert selected == sel['selected_alpha']
                with _workspace.mapped_call(np.load, [0], dest / 'inputs.npz') as z:
                    assert float(z['alpha']) == selected
                    eq(z['forecast_energy'], f[i], 0)
                    eq(z['actual'], a[i], 0)
                    eq(z['history_forecast'], f[start:i], 0)
                    eq(z['history_actual'], a[start:i], 0)
                    assert np.array_equal(z['history_dates'], dates[start:i])
                    eq(z['weights'], np.full(7, 1 / 7), 0)
                    raw = f[i][None] + selected * (a[start:i, :, 0] - f[start:i])
                    sc = np.clip(raw, -1000, 20300)
                    eq(z['raw_energy_scenarios'], raw, 0)
                    eq(z['energy_scenarios'], sc, 0)
                r = json.loads((dest / 'result.json').read_text())
                cash = json.loads((dest / 'settlement.json').read_text())
                (e, c) = verify(asset, r, sc, a[i], cash)
                max_obj = max(max_obj, e)
                max_cash = max(max_cash, c)
                assert (dest / 'model.lp').exists()
                count += 1
                done = json.loads((dest / 'completed.json').read_text())
                eq(done['profit_aud'], cash['profit_aud'])
                assert done['selected_alpha'] == selected
                if date in ['2025-02-08', '2025-07-15', '2026-01-15']:
                    new = solve(asset, sc, a[i, :, 1:])
                    new_cash = settle(asset, new, a[i])
                    err = 0.0
                    for uid in PARAMS:
                        for k in ['Q_E', 'Q_AS', 'u', 'v', 'w']:
                            err = max(err, eq(new['units'][uid][k], r['units'][uid][k], 0.001))
                    replays.append(dict(asset=asset, date=str(date), action_error=err, profit_error_aud=eq(new_cash['profit_aud'], cash['profit_aud'], 0.001), objective_error_aud=eq(new['objective'], r['objective'], 0.02)))
                if count % 100 == 0:
                    print('Audited deployments', count, 'validation', validation_count, flush=True)
    expected = sum((d >= '2025-02-01' and (not args.through or d <= args.through) for d in dates))
    assert count == expected and validation_count == 16 * expected
    result = dict(status='passed', deployment_days=count, validation_solves=validation_count, selection_cases=count, max_objective_reconstruction_error_aud=max_obj, max_independent_cash_error_aud=max_cash, saved_cost_objective_tolerance_aud=0.001, independent_objective_tolerance='max(0.02 AUD, 1e-7 times sum of absolute energy/FCAS revenues, variable cost, and startup cost)', cold_replays=replays, history_only_parameter_selection=True, ranking_used_for_selection=False, external_api_calls=0)
    write(OUT / ('partial_audit_' + args.through + '.json' if args.through else 'audit.json'), result)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__': main()
