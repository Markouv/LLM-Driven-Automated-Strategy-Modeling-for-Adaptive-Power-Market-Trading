"""Information isolation and saved-policy audit for the no-attribution run."""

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
import json
Path = _workspace.WorkspacePath
import numpy as np
import pandas as pd

import economic_revision as engine
from without_attribution_revision import build_week_without,policy_source_without
from scenarios import DEFAULT_RUN
from trading import load_strategy,parameters,validate_decision,settle
from economic_gate import validate_generated_economics
from summarize_all import independent_profit,check_decisions


def check_isolation():
    truth=_workspace.mapped_call(np.load, [0], DEFAULT_RUN/'truth.npz');a,d=truth['actual'][:7],truth['dates'][:7]
    source=DEFAULT_RUN/'offline_revision_v1/source_snapshot/economic_revision.py'
    assert source.read_text()==Path(engine.__file__).read_text()
    originals={name:getattr(engine,name) for name in ('monetary_attribution','propose_candidates','build_week')}
    def prohibited(*args,**kwargs):raise AssertionError('No-attribution branch called attribution logic')
    for name in originals:setattr(engine,name,prohibited)
    checked=0
    try:
        for sid in (1,21,41):
            f=_workspace.mapped_call(np.load, [0], DEFAULT_RUN/f'scenarios/formal/formal_{sid:03d}.npz')['forecast'][:7]
            f_before,a_before=f.copy(),a.copy()
            bundle=build_week_without(f,a,d)
            changed=a.copy();changed[3:]*=1.2
            altered=build_week_without(f,changed,d)
            assert altered['candidates']==bundle['candidates']
            assert altered['proposal_feedback']==bundle['proposal_feedback']
            assert np.array_equal(f,f_before) and np.array_equal(a,a_before)
            for spec in bundle['candidates']:
                code=policy_source_without(spec)
                assert 'monetary_attribution' not in code and 'propose_candidates' not in code
                solver=load_strategy(code)
                p=parameters(f[6],f[:6],a[:6]);saved=solver(p)
                validate_decision(saved,p)
                original=engine.solve_policy(spec,f[6],f[:6],a[:6])
                assert np.allclose(saved['Q_bid'],original['Q_bid'],atol=1e-8,rtol=0)
                assert abs(settle(saved,a[6])['profit']-settle(original,a[6])['profit'])<1e-4
                checked+=1
            assert all(r['last_history_date']<r['date'] for r in bundle['acceptance']['daily_validation'])
    finally:
        for name,value in originals.items():setattr(engine,name,value)
    result=dict(status='passed',reference_decision_engine_unchanged=True,
        forbidden_attribution_functions_not_called=True,validation_outcomes_excluded_from_proposals=True,
        input_arrays_unchanged=True,exported_candidate_policies_checked=checked,
        chronological_validation=True,external_api_calls=0)
    (DEFAULT_RUN/'without_attribution_isolation_check.json').write_text(json.dumps(result,indent=2))
    return result


def audit_saved(out):
    out=Path(out);truth=_workspace.mapped_call(np.load, [0], DEFAULT_RUN/'truth.npz');a,d=truth['actual'],truth['dates']
    days=0;codes=0;gates=0;maximum=0.;shared_validation=0.;shared_checks=0
    for sid in range(1,51):
        f=_workspace.mapped_call(np.load, [0], DEFAULT_RUN/f'scenarios/formal/formal_{sid:03d}.npz')['forecast']
        for start in (7,14,21):
            folder=out/f'without_attribution/formal/{sid:03d}/week_{start:03d}'
            decision=json.loads((folder/'decisions.json').read_text())
            q=np.array([r['Q_bid'] for r in decision]);seg=np.array([r['Q_bid_segment'] for r in decision]);prices=np.array([r['P_bid'] for r in decision])
            check_decisions(q,seg,prices,f[start:start+7])
            frame=_workspace.mapped_call(pd.read_csv, [0], folder/'realized_daily.csv')
            profit=independent_profit(q,seg,prices,a[start:start+7])
            error=float(np.max(abs(profit-frame.profit.to_numpy())));maximum=max(maximum,error)
            assert error<1e-4;days+=7
            solver=load_strategy((folder/'accepted_strategy.py').read_text())
            replay=solver(parameters(f[start],f[start-7:start],a[start-7:start]))
            assert np.allclose(q[0],replay['Q_bid'],atol=1e-6,rtol=0);codes+=1
            gate=validate_generated_economics(solver,parameters(f[start-1],f[start-7:start],a[start-7:start]))
            saved=json.loads((folder/'economic_acceptance.json').read_text())
            assert gate['passed']==saved['accepted_new_policy'];gates+=1
            reference=DEFAULT_RUN/f'offline_revision_v1/formal/{sid:03d}/week_{start:03d}'
            old=json.loads((reference/'economic_acceptance.json').read_text())
            lookup={(r['candidate'],r['date']):r['profit'] for r in old['daily_validation']}
            for row in saved['daily_validation']:
                if row['candidate'] in ('fixed','joint_saa','pooled_joint_saa'):
                    difference=abs(row['profit']-lookup[(row['candidate'],row['date'])])
                    assert difference<1e-6;shared_validation=max(shared_validation,difference);shared_checks+=1
            if gate['passed']:
                chosen=next(r for r in saved['candidates'] if r['spec']==saved['selected_spec'])
                assert abs(gate['gain_vs_fixed']-chosen['gain_vs_fixed_cny'])<1e-4
            packet=json.loads((folder/'agent_input.json').read_text())
            assert packet['proposal_information_end']==str(d[start-5])
            assert packet['ordinary_forecast_feedback']['historical_days']==3
            assert not packet['ordinary_forecast_feedback']['included_attribution_information']
            assert all(row['date']<=str(d[start-5]) for row in packet['ordinary_trading_feedback'])
            assert not (folder/'attribution_report.json').exists()
    result=dict(status='passed',independently_settled_new_days=days,exported_weekly_codes_replayed=codes,
        economic_acceptance_decisions_rechecked=gates,maximum_settlement_difference_cny=maximum,
        common_candidate_validation_profit_checks=shared_checks,
        maximum_shared_validation_profit_difference_cny=shared_validation,
        attribution_branch_rerun=False,external_api_calls=0)
    (out/'saved_result_audit.json').write_text(json.dumps(result,indent=2))
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--audit-saved',action='store_true')
    parser.add_argument('--out',type=Path,default=DEFAULT_RUN/'offline_attribution_ablation_v1');args=parser.parse_args()
    print(json.dumps(audit_saved(args.out) if args.audit_saved else check_isolation(),indent=2))
