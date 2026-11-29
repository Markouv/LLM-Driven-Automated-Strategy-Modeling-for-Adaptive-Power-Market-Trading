"""Read-only model/data/settlement audit with three saved-input storage Gurobi replays."""
import sys as _workspace_sys
from pathlib import Path as _WorkspaceNativePath
_workspace_start = _WorkspaceNativePath(globals().get('__file__', '.')).resolve()
_workspace_candidates = (_workspace_start, *_workspace_start.parents, _WorkspaceNativePath.cwd(), *_WorkspaceNativePath.cwd().parents)
_workspace_code = next((p for base in _workspace_candidates for p in (base, base / 'code') if (p / 'rule_parsing').is_dir() and (p / 'attribution').is_dir() and (p / 'utils' / 'code' / 'workspace_paths.py').is_file()))
for _workspace_import_dir in (_workspace_start.parent, _workspace_code):
    if str(_workspace_import_dir) not in _workspace_sys.path:
        _workspace_sys.path.insert(0, str(_workspace_import_dir))
from utils.code import workspace_paths as _workspace
import contextlib, io, json
Path = _workspace.WorkspacePath
import numpy as np
from run import OUT, LEGACY, module, write, bc_battery

def check(a, b, tol=0.0001):
    err = float(np.max(np.abs(np.asarray(a) - np.asarray(b))))
    assert err <= tol, err
    return err

def main():
    global OUT
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--run-dir', type=Path, required=True)
    args = parser.parse_args()
    OUT = args.run_dir.resolve()
    counts = {}
    maxobj = 0.0
    maxcash = 0.0
    replays = []
    with _workspace.mapped_call(np.load, [0], OUT / 'aligned_inputs.npz') as data:
        for asset in ['battery']:
            n = 0
            for (i, date) in enumerate(data['dates']):
                if date < '2025-02-01':
                    continue
                d = OUT / asset / date
                r = json.loads((d / 'result.json').read_text())
                c = json.loads((d / 'settlement.json').read_text())
                done = json.loads((d / 'completed.json').read_text())
                with _workspace.mapped_call(np.load, [0], d / 'inputs.npz') as z:
                    for (key, val) in [('forecast_energy', data['forecast_energy'][i]), ('actual', data['actual'][i]), ('history_forecast', data['forecast_energy'][i - 7:i]), ('history_actual', data['actual'][i - 7:i])]:
                        check(z[key], val, 0)
                    assert np.array_equal(z['history_dates'], data['dates'][i - 7:i])
                    expected = z['forecast_energy'][None] + z['history_actual'][:, :, 0] - z['history_forecast']
                    check(expected, z['energy_scenarios'], 0)
                    check(z['weights'], np.full(7, 1 / 7), 0)
                    scenarios = z['energy_scenarios'].copy()
                    target = z['actual'].copy()
                assert r['solver']['status'] == 2 and r['solver']['gap'] <= 0.00010001
                (pd, pc, A, E, u) = [np.array(r[k]) for k in ['P_d', 'P_c', 'A', 'E', 'u']]
                assert (pd >= -1e-05).all() and (pc >= -1e-05).all() and (A >= -1e-05).all()
                assert (pd <= 50 * u + 0.0001).all() and (pc <= 50 * (1 - u) + 0.0001).all()
                raise_i = [0, 2, 4, 6, 8]
                lower_i = [1, 3, 5, 7, 9]
                assert (pd + A[:, raise_i].sum(1) <= 50 + 0.0001).all() and (pc + A[:, lower_i].sum(1) <= 50 + 0.0001).all()
                assert (A[:, raise_i] <= 50 - pd[:, None] + 0.0001).all() and (A[:, lower_i] <= pc[:, None] + 0.0001).all()
                tau = np.array([1 / 3600, 1 / 3600, 6 / 3600, 6 / 3600, 1 / 60, 1 / 60, 1 / 12, 1 / 12, 1 / 12, 1 / 12])
                check(E, np.r_[25, E[:-1]] + 0.5 * (0.93 * pc - pd / 0.93) - (A[:, raise_i] * tau[raise_i]).sum(1) / 0.93)
                assert E.min() >= 5 - 0.0001 and E.max() <= 50 + 0.0001
                cash = 0.5 * 0.9762 * np.dot(pd - pc, target[:, 0]) + 0.5 * np.sum(A * target[:, 1:]) - 10 * np.sum(pd + pc)
                maxcash = max(maxcash, check(cash, c['price_taker_objective']))
                exp = np.mean([0.5 * 0.9762 * np.dot(pd - pc, s) + 0.5 * np.sum(A * target[:, 1:]) - 10 * np.sum(pd + pc) for s in scenarios])
                maxobj = max(maxobj, check(exp, r['objective'], 0.02))
                assert (d / 'model.lp').exists()
                n += 1
                if date in ['2025-02-08', '2025-07-15', '2026-01-15']:
                    code = module('replay_battery', Path(__file__).parent / 'battery_model.py')
                    with contextlib.redirect_stdout(io.StringIO()):
                        new = code.solve_bess_bidding(bc_battery(scenarios.mean(0), target[:, 1:]))
                    err = max((check(new[k], r[k], 0.001) for k in ['P_d', 'P_c', 'A', 'E', 'u']))
                    objerr = check(new['objective'], r['objective'], 0.02)
                    replays.append(dict(asset=asset, date=date, max_action_error=err, objective_error=objerr))
            counts[asset] = n
    assert counts == {'battery': 365}
    report = dict(status='passed', days_checked=counts, max_objective_error_aud=maxobj, max_independent_cash_error_aud=maxcash, cold_replays=replays, actual_settlement='Original settlement of the fixed storage actions', external_api_calls=0, new_external_trajectories=0)
    write(OUT / 'audit.json', report)
    print(json.dumps(report, ensure_ascii=False, indent=2))
if __name__ == '__main__':
    main()
