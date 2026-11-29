"""Audit appended rolling baseline; preserve earlier results and replay nine days."""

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
import numpy as np
from run_experiment import OUT, data, read, jwrite, baseline_dir, day_values, history_values, plain
from policy_support import construct, rolling_distribution, KEYS
from model import run_day, clear_caches, validate_result, settle

DEST = OUT/'rolling_completion_v1'


def main():
    state=read(DEST/'run_state.json')
    for name in ('model.py','policy_support.py','run_experiment.py'):
        assert _workspace.original_source_path(Path(__file__).parent/name).read_bytes()==(DEST/'source_snapshot'/name).read_bytes()
    for rec in read(DEST/'existing_file_inventory.json'):
        st=(OUT/rec['path']).stat()
        assert st.st_size==rec['size'], rec['path']
    inventory_count=len(read(DEST/'existing_file_inventory.json'))
    count=0;worst_cash=0.;worst_gap=0.;retries=0;max_excess=-float('inf')
    for sid in range(1,51):
        f,a,dates=data(sid)
        for d in range(14,153):
            p=baseline_dir('rolling',sid,str(dates[d]))
            done=read(p/'completed.json');cal=read(p/'calibration.json');r=read(p/'result.json')
            assert done['optimizer']=='Gurobi' and done['external_api_calls']==0
            assert cal['history_days']==7 and cal['history_dates']==list(map(str,dates[d-7:d]))
            with _workspace.mapped_call(np.load, [0], p/'inputs.npz') as z:
                for k in KEYS:
                    assert np.array_equal(z['forecast_'+k],f[k][d])
                    assert np.array_equal(z['actual_'+k],a[k][d])
                    assert np.array_equal(z['history_forecast_'+k],f[k][d-7:d])
                    assert np.array_equal(z['history_actual_'+k],a[k][d-7:d])
            dist=construct(rolling_distribution,day_values(f,d),history_values(f,d),history_values(a,d))
            saved=read(p/'distribution.json')
            for field in ('center','residuals'):
                for k in KEYS: assert np.array_equal(dist[field][k],saved[field][k])
            assert np.array_equal(dist['weights'],saved['weights'])
            assert plain(dist['options'])==saved['options']
            actual=day_values(a,d);validate_result(r,actual);cash=settle(r['actions'],actual)
            worst_cash=max(worst_cash,abs(cash['net_profit']-r['profit']))
            for key,value in cash.items(): assert abs(value-r['cash_components'][key])<1e-5
            for ev in [r['solver']['da'],*r['solver']['rt']]:
                assert ev['backend']=='Gurobi' and ev['status_name']=='OPTIMAL' and ev['absolute_gap']<=1e-5
                worst_gap=max(worst_gap,ev['absolute_gap']);retries+=int('numerical_retry' in ev)
            gt=read(OUT/'groundtruth'/str(dates[d])/'result.json')
            excess=r['profit']-gt['solver']['joint']['objective_bound']
            assert excess<=1e-3;max_excess=max(max_excess,excess);count+=1
        if sid%10==0: print(f'Audited {count}/6950 rolling days',flush=True)
    assert count==6950
    samples=[]
    for sid in state['replay_scenarios']:
        f,a,dates=data(sid)
        for date in state['replay_dates']:
            d=int(np.where(dates==date)[0][0]);p=baseline_dir('rolling',sid,date)
            dist=construct(rolling_distribution,day_values(f,d),history_values(f,d),history_values(a,d))
            clear_caches();fresh=run_day(day_values(f,d),day_values(a,d),dist);saved=read(p/'result.json')
            cash_error=abs(fresh['profit']-saved['profit'])
            action_error=max(float(np.max(np.abs(np.asarray(v)-saved['actions'][k]))) for k,v in fresh['actions'].items())
            assert cash_error<1e-5 and action_error<1e-5
            samples.append(dict(scenario_id=sid,date=date,cash_error_usd=cash_error,max_action_error=action_error))
    result=dict(status='passed',rolling_days=count,distributions_reconstructed=count,
                old_file_sizes_checked=inventory_count,
                archive_timestamp_note="Filesystem timestamps are not portable through ZIP extraction",common_numerical_sources_unchanged=True,
                max_cash_error_usd=worst_cash,max_solver_absolute_gap=worst_gap,
                logical_solves_with_recorded_numerical_retry=retries,
                max_daily_profit_minus_oracle_bound_usd=max_excess,cold_gurobi_replays=samples,
                previous_adaptive_audit='../final_audit.json',external_api_calls=0)
    jwrite(DEST/'rolling_audit.json',result)
    print({'status':'passed','days':count,'cold_replays':len(samples)})


if __name__=='__main__': main()
