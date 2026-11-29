"""Audit all saved policies, causal windows, economic gates and settlements."""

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

import ast
from datetime import datetime
import json
import numpy as np
import pandas as pd
from run_policy_replay import OUT,BRANCHES,folder,data,load_policy,jwrite
from policy_replay_support import fixed
from trading import parameters,validate_decision,settle
from summarize_all import independent_profit


def main():
    max_profit=0.;max_bid=0.;max_gate=0.;gate_count=0;day_count=0;inputs_count=0
    for week in (1,2,3):
        no_times=[_workspace.recorded_mtime(folder('without_attribution',s,week)/'proposal.py') for s in range(1,51)]
        report_times=[_workspace.recorded_mtime(folder('with_attribution',s,week)/'attribution_report.json') for s in range(1,51)]
        assert max(no_times)<min(report_times),'Attribution prepared before all no-attribution proposals'
        all_times=no_times+[_workspace.recorded_mtime(folder('with_attribution',s,week)/'proposal.py') for s in range(1,51)]
        gates=[_workspace.recorded_mtime(folder(b,s,week)/'economic_acceptance.json') for b in BRANCHES for s in range(1,51)]
        assert max(all_times)<min(gates),'Proposal authored after gate evaluation'
        for branch in BRANCHES:
            for sid in range(1,51):
                dest=folder(branch,sid,week);start=week*7;f,a,dates=data(sid)
                packet=json.loads((dest/'agent_input.json').read_text())
                assert packet['proposal_information_end']==str(dates[start-5])
                assert packet['proposal_budget']==1 and packet['external_api_calls']==0
                if branch=='without_attribution':
                    assert 'additional_attribution_report' not in packet
                    assert not (dest/'attribution_report.json').exists()
                raw=_workspace.mapped_call(np.load, [0], dest/'proposal_inputs.npz')
                assert np.array_equal(raw['forecast'],f[start-7:start-4])
                assert np.array_equal(raw['actual'],a[start-7:start-4]);inputs_count+=1
                previous=OUT/'initial_strategy.py' if week==1 else folder(branch,sid,week-1)/'accepted_strategy.py'
                assert previous.read_text()==(dest/'previous_strategy.py').read_text()
                source=(dest/'proposal.py').read_text();tree=ast.parse(source)
                for node in ast.walk(tree):
                    if isinstance(node,ast.Import):assert all(n.name=='numpy' for n in node.names)
                    if isinstance(node,ast.ImportFrom):assert node.module=='policy_replay_support'
                    if isinstance(node,ast.Call) and isinstance(node.func,ast.Name):assert node.func.id not in ('open','eval','exec','__import__')
                solver=load_policy(dest/'proposal.py');gate=json.loads((dest/'economic_acceptance.json').read_text());gains=[]
                hf,ha=f[start-7:start],a[start-7:start]
                for j in range(3,7):
                    p=parameters(hf[j],hf[:j],ha[:j]);before={k:v.copy() for k,v in p.items() if isinstance(v,np.ndarray)}
                    r=solver(p);validate_decision(r,p);assert all(np.array_equal(p[k],v) for k,v in before.items())
                    value=settle(r,ha[j])['profit'];base=settle(fixed(p),ha[j])['profit']
                    max_gate=max(max_gate,abs(value-gate['daily'][j-3]['candidate_profit']))
                    gains.append(value-base)
                passed=bool(sum(gains)>.01 and sum(v>=-.01 for v in gains)>=3)
                assert passed==gate['passed'] and gate['candidate_count']==1
                expected=source if passed else (OUT/'initial_strategy.py').read_text()
                assert (dest/'accepted_strategy.py').read_text()==expected;gate_count+=1
                records=_workspace.mapped_call(pd.read_csv, [0], dest/'realized_daily.csv');saved=json.loads((dest/'decisions.json').read_text())
                deployed=load_policy(dest/'accepted_strategy.py')
                for i,j in enumerate(range(start,start+7)):
                    assert records.iloc[i]['date']==str(dates[j]) and records.iloc[i]['history_end']==str(dates[j-1])
                    p=parameters(f[j],f[j-7:j],a[j-7:j]);r=deployed(p);validate_decision(r,p)
                    for key in ('Q_bid','Q_bid_segment','P_bid'):
                        max_bid=max(max_bid,float(np.max(abs(np.asarray(r[key])-np.asarray(saved[i][key])))))
                    q,seg,price=(np.asarray(saved[i][k]) for k in ('Q_bid','Q_bid_segment','P_bid'))
                    independent=independent_profit(q[None],seg[None],price[None],a[j:j+1])[0]
                    max_profit=max(max_profit,abs(independent-records.iloc[i]['profit']));day_count+=1
                # Clarify that lack of score access is specific to this new run;
                # the same proposal generator had earlier seen old results on these scenarios.
                advice=json.loads((dest/'agent_decision.json').read_text())
                if 'validation_seen_before_submission' in advice:
                    advice['this_replay_validation_scores_seen_before_submission']=advice.pop('validation_seen_before_submission')
                    advice['this_replay_scoring_week_results_seen_before_submission']=advice.pop('scoring_week_seen_before_submission')
                advice['context_is_blinded']=False;jwrite(dest/'agent_decision.json',advice)
    assert max_bid<1e-8 and max_profit<1e-4 and max_gate<1e-4
    report=dict(status='passed',authored_proposals=inputs_count,policy_gates_replayed=gate_count,
        deployed_daily_decisions_replayed=day_count,independent_settlements=day_count,
        maximum_bid_difference=max_bid,maximum_profit_difference_cny=max_profit,maximum_gate_profit_difference_cny=max_gate,
        proposals_before_economic_gate=True,no_attribution_proposals_before_attribution_reports=True,
        proposal_window_days=3,validation_days=4,calibration_uses_strictly_prior_history=True,
        branch_continuation_from_actual_previous_deployed_source=True,external_api_calls=0,
        previous_experiment_outputs_written=False,context_is_blinded=False)
    jwrite(OUT/'saved_result_audit.json',report);print(json.dumps(report,indent=2))


if __name__=='__main__':main()
