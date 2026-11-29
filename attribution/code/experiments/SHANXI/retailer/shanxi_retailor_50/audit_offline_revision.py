"""Audit saved revised decisions, exported policies and historical acceptance."""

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
from trading import load_strategy, parameters, settle
from economic_gate import validate_generated_economics


def main():
    out=DEFAULT_RUN/'offline_revision_v1'
    data=_workspace.mapped_call(np.load, [0], DEFAULT_RUN/'truth.npz');actual,dates=data['actual'],data['dates']
    checked_days=0;checked_codes=0;checked_gates=0;maximum_difference=0.
    details=[]
    for sid in range(1,51):
        forecast=_workspace.mapped_call(np.load, [0], DEFAULT_RUN/f'scenarios/formal/formal_{sid:03d}.npz')['forecast']
        for start in (7,14,21):
            path=out/f'formal/{sid:03d}/week_{start:03d}'
            recorded=json.loads((path/'decisions.json').read_text())
            rows=_workspace.mapped_call(pd.read_csv, [0], path/'realized_daily.csv')
            q=np.array([r['Q_bid'] for r in recorded]);seg=np.array([r['Q_bid_segment'] for r in recorded]);prices=np.array([r['P_bid'] for r in recorded])
            check_decisions(q,seg,prices,forecast[start:start+7])
            profit=independent_profit(q,seg,prices,actual[start:start+7])
            error=float(np.max(abs(profit-rows.profit.to_numpy())));maximum_difference=max(maximum_difference,error)
            assert error<1e-4;checked_days+=7
            solver=load_strategy((path/'accepted_strategy.py').read_text())
            result=solver(parameters(forecast[start],forecast[start-7:start],actual[start-7:start]))
            assert np.allclose(result['Q_bid'],q[0],atol=1e-6,rtol=0)
            assert abs(settle(result,actual[start])['profit']-rows.profit.iloc[0])<1e-4
            checked_codes+=1
            acceptance=json.loads((path/'economic_acceptance.json').read_text())
            params=parameters(forecast[start-1],forecast[start-7:start],actual[start-7:start])
            gate=validate_generated_economics(solver,params)
            assert gate['passed']==acceptance['accepted_new_policy']
            if gate['passed']:
                chosen=next(c for c in acceptance['candidates'] if c['spec']==acceptance['selected_spec'])
                assert abs(gate['gain_vs_fixed']-chosen['gain_vs_fixed_cny'])<1e-4
            checked_gates+=1
            assert acceptance['proposal_end']==str(dates[start-5])
            assert acceptance['validation_start']==str(dates[start-4])
            assert acceptance['information_end']==str(dates[start-1])
            assert all(r['last_history_date']<r['date'] for r in acceptance['daily_validation'])
            details.append(dict(scenario_id=sid,week=start//7,information_end=str(dates[start-1]),
                focus=json.loads((path/'agent_advice.json').read_text())['priority_variables'],
                selected=acceptance['selected_spec']['name'],passed=gate['passed'],
                validation_gain_vs_fixed=gate.get('gain_vs_fixed',0.),
                noninferior_days=gate.get('noninferior_days',0),
                candidate_count=len(acceptance['candidates']),passing_candidates=sum(c['passed'] for c in acceptance['candidates'])))
    report=dict(status='passed',saved_revised_days_independently_settled=checked_days,
        exported_weekly_policies_replayed=checked_codes,economic_acceptance_decisions_rechecked=checked_gates,
        maximum_settlement_difference_cny=maximum_difference,strict_history_chronology=True,external_api_calls=0)
    (out/'saved_result_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    (out/'weekly_selection_details.json').write_text(json.dumps(details,ensure_ascii=False,indent=2))
    print(json.dumps(report,ensure_ascii=False))


if __name__=='__main__':main()
