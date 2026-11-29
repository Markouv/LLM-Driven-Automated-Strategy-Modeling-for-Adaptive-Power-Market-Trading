"""ANEM storage rolling stochastic strategy used in the paper."""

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
import argparse, contextlib, json, shutil
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
from utils.code.anem_support import ROOT, LEGACY, COLS, DATES, plain, write, module, bc_battery, prepare_inputs
OUT = Path(_workspace.CODE_ROOT / 'outputs/ANEM/storage/rolling_stochastic')

def prepare():
    prepare_inputs(OUT)
    snapshot = OUT / 'source_snapshot'
    snapshot.mkdir(exist_ok=True)
    for source in _WorkspaceNativePath(__file__).parent.iterdir():
        if source.is_file() and source.suffix in ('.py', '.txt'):
            shutil.copy2(source, snapshot / source.name)
    shutil.copy2(_workspace.CODE_ROOT / 'utils/code/anem_support.py', snapshot / 'anem_support.py')
    for name in ('strategy_old.py', 'settlement.py'):
        shutil.copy2(LEGACY / 'Battery' / name, snapshot / ('Battery_' + name))
    write(OUT / 'protocol.json', dict(asset='battery', history_days=7,
          method='Seven equally weighted historical residual scenarios; no calibration selection.',
          paper_archive='australia_rolling_v1', external_api_calls=0))

def solve(case):
    global OUT
    (asset, index, output) = case
    if asset != 'battery':
        raise ValueError('This entry runs the paper storage method only.')
    OUT = Path(output)
    date = DATES[index].strftime('%Y-%m-%d')
    dest = OUT / asset / date
    if (dest / 'completed.json').exists():
        return dict(asset=asset, date=date, reused=True)
    dest.mkdir(parents=True, exist_ok=True)
    with _workspace.mapped_call(np.load, [0], OUT / 'aligned_inputs.npz') as z:
        f = z['forecast_energy']
        actual = z['actual']
        dates = z['dates']
        history = np.arange(index - 7, index)
        scenarios = f[index][None] + actual[history, :, 0] - f[history]
        target = actual[index]
        base_forecast = f[index]
    assert len(history) == 7 and dates[history[-1]] < date
    _workspace.mapped_call(np.savez_compressed, [0], dest / 'inputs.npz', forecast_energy=base_forecast, actual=target, history_forecast=f[history], history_actual=actual[history], energy_scenarios=scenarios, weights=np.full(7, 1 / 7), history_dates=dates[history])
    write(dest / 'history.json', dict(dates=dates[history], raw_january_days=int(sum((d < '2025-02-01' for d in dates[history]))), fcas_known_actual=True))
    mean = scenarios.mean(0)
    code = module('battery_daily', Path(__file__).parent / 'battery_model.py')
    settle = module('battery_settle', LEGACY / 'Battery/settlement.py')
    bc = bc_battery(mean, target[:, 1:])
    bc['model_path'] = str(dest / 'model.lp')
    with (dest / 'solver_stdout.txt').open('w') as log, contextlib.redirect_stdout(log):
        result = code.solve_bess_bidding(bc)
    rp = dest / f"BHB1_{date.replace('-', '')}_results_adjusted.json"
    write(rp, result)
    rows = [dict(zip(COLS, row), DATE_KEY=date.replace('-', '')) for row in target]
    cash = settle.settle_bess_result_file(rp, rows)
    profit = cash['price_taker_objective']
    exp = np.mean([0.5 * 0.9762 * np.dot(result['P_d'] - result['P_c'], x) + 0.5 * np.sum(result['A'] * target[:, 1:]) - 20 * 0.5 * np.sum(result['P_d'] + result['P_c']) for x in scenarios])
    assert cash['max_soc_balance_residual'] < 0.0001 and cash['max_soc_lb_violation'] < 0.0001 and (cash['max_soc_ub_violation'] < 0.0001)
    error = abs(exp - result['objective'])
    assert error < 0.02, (date, error)
    write(dest / 'result.json', result)
    write(dest / 'settlement.json', cash)
    done = dict(asset=asset, date=date, profit_aud=profit, expected_profit_aud=result['objective'], objective_reconstruction_error_aud=error, solver=result['solver'], history_days=7, external_api_calls=0)
    write(dest / 'completed.json', done)
    return done

def summarize():
 rows=[]
 for asset in ['battery']:
  for p in sorted((OUT/asset).glob('*/completed.json')):rows.append(json.loads(p.read_text()))
 frame=pd.DataFrame([{k:v for k,v in r.items() if k!='solver'} for r in rows]);frame.to_csv(OUT/'daily_profit.csv',index=False)
 summary=frame.groupby('asset').agg(days=('date','count'),profit_aud=('profit_aud','sum'),max_objective_error_aud=('objective_reconstruction_error_aud','max')).reset_index()
 summary.to_csv(OUT/'profit_summary.csv',index=False)
 write(OUT/'progress.json',dict(completed=len(rows),expected=365,by_asset=summary.to_dict('records')))
 print(summary.to_string(index=False),flush=True)
 if len(rows)==365:write(OUT/'completion.json',dict(status='complete',days=365,assets=1,solves=365,external_api_calls=0,original_results_preserved=True))

def main():
 global OUT
 p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','run','summarize']);p.add_argument('--start',default='2025-02-01');p.add_argument('--end',default='2026-01-31');p.add_argument('--workers',type=int,default=4);p.add_argument('--output',type=Path,required=True);a=p.parse_args();OUT=a.output.resolve();OUT.mkdir(parents=True,exist_ok=True)
 if a.action=='prepare':prepare();return
 if a.action=='summarize':summarize();return
 ids=[i for i,d in enumerate(DATES) if a.start<=d.strftime('%Y-%m-%d')<=a.end];assets=['battery']
 cases=[(asset,i,str(OUT)) for i in ids for asset in assets]
 with ProcessPoolExecutor(max_workers=a.workers) as pool:
  for n,row in enumerate(pool.map(solve,cases),1):
   if n%20==0 or n==len(cases):print(json.dumps(dict(completed_in_batch=n,total=len(cases),last_date=row['date']),ensure_ascii=False),flush=True)
 summarize()

if __name__ == '__main__': main()
