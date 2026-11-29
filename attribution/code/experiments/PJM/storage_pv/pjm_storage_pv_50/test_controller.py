"""Controller-only integration tests with a fake cash engine in a temporary directory.

These are not market experiments and never write mock results to the formal run.
The Gurobi model and attribution engine have separate technical tests.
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

Path = _workspace.WorkspacePath
import tempfile
import types
import sys
from unittest.mock import patch
import numpy as np

import run_experiment as run
import record_proposal as recorder
import summarize as summary


def main():
    dates=np.arange(np.datetime64('2025-06-01'),np.datetime64('2025-11-01')).astype(str)
    f={k:np.zeros((153,24 if k.startswith('da_') else 48)) for k in run.KEYS}
    a={k:v.copy() for k,v in f.items()}
    observed=[]
    def synthetic_data(sid): return f,a,dates
    def fake_run(forecast,actual,distribution):
        value=float(np.asarray(distribution['center']['da_price']).sum())
        observed.append(value)
        return dict(profit=value,cash_components=dict(da_revenue=value,rt_deviation_revenue=0.,
                    degradation_cost=0.,curtailment_cost=0.,net_profit=value),actions={},solver={})
    def fake_report(days,cache_dir=None):
        assert len(days)==3
        return {'test_double':True,'dates':[d['date'] for d in days]}
    module=types.SimpleNamespace(run_day=fake_run)
    attr=types.SimpleNamespace(build_report=fake_report)
    with tempfile.TemporaryDirectory(prefix='pjm_controller_test_') as temp:
        root=Path(temp)
        with patch.object(run,'OUT',root),patch.object(run,'data',synthetic_data),\
             patch.object(recorder,'OUT',root),patch.object(recorder,'data',synthetic_data),\
             patch.object(summary,'OUT',root),patch.object(summary,'data',synthetic_data),\
             patch.dict(sys.modules,{'model':module,'attribution':attr}):
            (root/'initial_strategy.py').write_text(run.FIXED_CODE)
            # Freeze is impossible with any of the 100 weekly submissions absent.
            try: run.freeze(1)
            except RuntimeError: pass
            else: raise AssertionError('Incomplete week was frozen')
            for branch in run.BRANCHES:
                run.prepare_one((branch,1,1))
                dest=run.folder(branch,1,1);packet=run.read(dest/'agent_input.json')
                assert packet['reasoning_dates']==['2025-06-08','2025-06-09','2025-06-10']
                z=_workspace.mapped_call(np.load, [0], dest/'proposal_inputs.npz');assert len(z['dates'])==3
                assert (dest/'attribution_report.json').exists()==(branch=='with_attribution')
                direction=1 if branch=='with_attribution' else -1
                source=('from policy_support import fixed_distribution\n'
                    'def build_distribution(forecast,history_forecasts,history_actuals):\n'
                    '    d=fixed_distribution(forecast)\n'
                    f'    d["center"]["da_price"] += {direction}\n'
                    '    return d\n')
                recorder.record(branch,1,1,'Synthetic integration fixture only',source,
                    expected_effect='Test acceptance gate wiring',uncertainty='Not a scientific trading result')
                try:
                    recorder.record(branch,1,1,'Repeated economic source',source+'\nx=1\n',
                        expected_effect='Should reject',uncertainty='Test')
                except RuntimeError: pass
                else: raise AssertionError('Economic re-proposal accepted')
            # Populate remaining entries only for the global freeze barrier check.
            for b in run.BRANCHES:
                for s in range(2,51):
                    d=run.folder(b,s,1);d.mkdir(parents=True)
                    for n in ('proposal.py','agent_decision.json','agent_input.json'):
                        (d/n).write_bytes((run.folder(b,1,1)/n).read_bytes())
            run.freeze(1);run.verify_frozen(1)
            run.evaluate_one((1,1))
            yes=run.read(run.folder('with_attribution',1,1)/'economic_acceptance.json')
            no=run.read(run.folder('without_attribution',1,1)/'economic_acceptance.json')
            assert yes['passed'] and not no['passed']
            assert [d['date'] for d in yes['daily']]==list(dates[10:14])
            assert all(d['history_days']==7 for d in yes['daily'])
            assert (run.folder('without_attribution',1,1)/'accepted_strategy.py').read_text()==run.FIXED_CODE
            for b in run.BRANCHES:
                run.prepare_one((b,1,2))
                packet=run.read(run.folder(b,1,2)/'agent_input.json')
                assert packet['reasoning_dates']==list(dates[14:17])
                assert packet['previous_accepted']==(b=='with_attribution')
                histories=run.read(run.folder(b,1,2)/'historical_calibration_state.json')
                assert all(x['history_days']==7 for x in histories)
                assert [x['history_end'] for x in histories]==list(dates[13:16])
            # Tampering with a proposal after global freezing is detected by full source comparison.
            p=run.folder('with_attribution',2,1)/'proposal.py';p.write_text(p.read_text()+'\n# changed\n')
            try: run.verify_frozen(1)
            except AssertionError: pass
            else: raise AssertionError('Frozen source modification accepted')
            ci=summary.mean_ci(np.arange(50,dtype=float))
            assert ci['n_scenarios']==50 and ci['mean_usd']==24.5
            zero=summary.mean_ci(np.full(50,2.))
            assert zero['ci95_low_usd']==zero['ci95_high_usd']==2.
            assert run.week_bounds(20)==(147,153)
    print('Controller technical tests passed: chronology, seven-day history, branch packet isolation, 100-proposal freeze, one-proposal gate, acceptance/fallback, carry-over state, 50-trajectory CI.')


if __name__=='__main__': main()
