"""Read-only audit of archived 14/7-day experiments. Never imports a solver.

Outputs only to a separate diagnosis directory. Source strategies are parsed,
never executed; all profits and decisions come from the completed archives.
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
from collections import Counter
import ast
import json
import numpy as np
import pandas as pd

ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)
BASE = (ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/retailer/baseline_and_reference'))
OUT = BASE/'fourteen_vs_seven_readonly_diagnosis_v1'
GROUPS = {'seven': BASE/'agent_full_period_v4', 'fourteen': BASE/'agent_fourteen_day_v1'}
BRANCHES = ('with_attribution', 'without_attribution')
COSTS = ['spread_cost','deficit_cost','excess_cost','dev_neg_cost','dev_pos_cost']

def read(path): return json.loads(path.read_text())
def original_or_current(path, name):
    return path/name if (path/name).exists() else path/('original_'+name)
def write(name, obj):
    (OUT/name).write_text(json.dumps(obj, ensure_ascii=False, indent=2, default=lambda x:x.item() if hasattr(x,'item') else str(x)))

def family(source):
    tree = ast.parse(source)
    calls = {n.func.id for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name)}
    return 'two_price' if 'expected_two_price' in calls else 'cap' if 'expected_cap' in calls else 'fixed' if 'fixed' in calls else 'other'

def main():
    OUT.mkdir(exist_ok=True)
    daily=[]; records=[]; attr=[]; price=[]
    for group, path in GROUPS.items():
        df=_workspace.mapped_call(pd.read_csv, [0], path/'comparison_daily.csv')
        df=df[df.date>='2024-07-21'].copy();df['group']=group
        df['aligned_week']=((pd.to_datetime(df.date)-pd.Timestamp('2024-07-21')).dt.days//7+1)
        daily.append(df)
        for branch in BRANCHES:
            for sid in range(1,51):
                for aw in range(1,52):
                    w=aw+(group=='seven');p=path/branch/f'{sid:03d}'/f'week_{w:02d}'
                    gate=read(p/'economic_acceptance.json');dec=read(original_or_current(p,'agent_decision.json'));packet=read(original_or_current(p,'agent_input.json'))
                    proposal=(p/'proposal.py').read_text();accepted=(p/'accepted_strategy.py').read_text();previous=(p/'previous_strategy.py').read_text()
                    days=gate['daily'];n=len(days);gain=np.array([r['gain_vs_fixed'] for r in days]);noninf=int((gain>=-.01).sum())
                    tail=gain[-4:]
                    row=dict(group=group,branch=branch,scenario_id=sid,aligned_week=aw,source_week=w,
                        accepted=gate['passed'],proposal_family=family(proposal),accepted_family=family(accepted),previous_family=family(previous),
                        source_kind=dec.get('source_kind','previous_strategy.py'),proposal_end=packet['proposal_information_end'],
                        proposal_uses_roll='np.roll' in proposal,proposal_uses_clip='np.clip' in proposal,
                        gate_days=n,gate_gain_cny=float(gain.sum()),gate_gain_daily_cny=float(gain.mean()),noninferior_days=noninf,
                        gate_fail_sum=bool(gain.sum()<=.01),gate_fail_day_fraction=bool(noninf<(.75*n)),
                        last_four_gain_cny=float(tail.sum()),last_four_noninferior=int((tail>=-.01).sum()),
                        same_proposal_last_four_pass=bool(tail.sum()>.01 and (tail>=-.01).sum()>=3),
                        relative_folder=str(p.relative_to(BASE)))
                    records.append(row)
                    if branch=='with_attribution':
                        r=read(original_or_current(p,'attribution_report.json'))
                        attr.append(dict(group=group,scenario_id=sid,aligned_week=aw,historical_days=r['historical_days'],
                            **{k:r['monetary_contributions_cny'][k]/r['historical_days'] for k in ('load','lt_price','da_price')},
                            current_load=r['current_policy_diagnostics']['contributions_cny'][0]/r['historical_days'],
                            current_lt=r['current_policy_diagnostics']['contributions_cny'][1]/r['historical_days'],
                            current_da=r['current_policy_diagnostics']['contributions_cny'][2]/r['historical_days']))
                    for d in read(p/'decisions.json'):
                        prices=np.asarray(d['P_bid']);q=np.asarray(d['Q_bid'])
                        price.append(dict(group=group,branch=branch,scenario_id=sid,aligned_week=aw,date=d['date'],
                            below_cap_hours=int((prices<2000-1e-7).any(axis=1).sum()),
                            mixed_price_hours=int((np.abs(prices[:,0]-prices[:,1])>1e-7).sum()),
                            mean_quantity=float(q.mean()),min_price=float(prices.min())))
        print('read',group,flush=True)
    d=pd.concat(daily,ignore_index=True);r=pd.DataFrame(records);a=pd.DataFrame(attr);p=pd.DataFrame(price)
    d.to_csv(OUT/'daily_records.csv',index=False);r.to_csv(OUT/'policy_and_gate_records.csv',index=False)
    a.to_csv(OUT/'attribution_daily_average_records.csv',index=False);p.to_csv(OUT/'bid_behavior_daily.csv',index=False)
    totals=d.groupby(['group','method'])[COSTS+['profit','partial_clear_hours','cleared_segments']].sum()/50
    totals.to_csv(OUT/'mean_trajectory_costs_cny.csv')
    r.groupby(['group','branch','proposal_family','accepted']).size().rename('count').to_csv(OUT/'proposal_family_counts.csv')
    r.groupby(['group','branch','accepted_family']).size().rename('count').to_csv(OUT/'deployed_family_counts.csv')
    r.groupby(['group','branch']).agg(updates=('accepted','size'),accepted=('accepted','sum'),gate_gain_daily_cny=('gate_gain_daily_cny','mean'),
        rolling_residual_proposals=('proposal_uses_roll','sum'),last_four_pass=('same_proposal_last_four_pass','sum')).to_csv(OUT/'gate_summary.csv')
    r.groupby(['group','branch','aligned_week','proposal_family']).size().rename('count').to_csv(OUT/'weekly_policy_family_counts.csv')
    p.groupby(['group','branch'])[['below_cap_hours','mixed_price_hours']].sum().div(50).to_csv(OUT/'mean_trajectory_bid_behavior.csv')
    # Compare matching scene/week gates and actual deployment profit without any counterfactual trading.
    w=d[d.method.isin(BRANCHES)].groupby(['group','method','scenario_id','aligned_week'])[COSTS+['profit']].sum().reset_index()
    wr=w.merge(r,left_on=['group','method','scenario_id','aligned_week'],right_on=['group','branch','scenario_id','aligned_week'],validate='one_to_one')
    merged=wr[wr.group=='fourteen'].merge(wr[wr.group=='seven'],on=['method','scenario_id','aligned_week'],suffixes=('_14','_7'),validate='one_to_one')
    merged['profit_drop_cny']=merged.profit_7-merged.profit_14
    merged.to_csv(OUT/'matched_week_records.csv',index=False)
    merged.groupby(['method','accepted_7','accepted_14']).agg(count=('profit_drop_cny','size'),total_loss_cny=('profit_drop_cny','sum')).assign(mean_trajectory_loss_cny=lambda x:x.total_loss_cny/50).to_csv(OUT/'loss_by_gate_pair.csv')
    merged.groupby(['method','accepted_family_7','accepted_family_14']).agg(count=('profit_drop_cny','size'),total_loss_cny=('profit_drop_cny','sum')).assign(mean_trajectory_loss_cny=lambda x:x.total_loss_cny/50).to_csv(OUT/'loss_by_policy_pair.csv')
    merged.groupby(['method','aligned_week']).profit_drop_cny.mean().to_csv(OUT/'mean_weekly_profit_drop.csv')
    d.assign(month=d.date.str[:7]).groupby(['group','method','month']).profit.sum().div(50).to_csv(OUT/'mean_monthly_profit.csv')
    summaries={}
    for b in BRANCHES:
        x=r[(r.group=='fourteen')&(r.branch==b)]
        summaries[b]=dict(total=len(x),full_pass=int(x.accepted.sum()),
            full_fail_last4_pass=int((~x.accepted & x.same_proposal_last_four_pass).sum()),
            full_pass_last4_fail=int((x.accepted & ~x.same_proposal_last_four_pass).sum()),
            fail_sum_only=int((x.gate_fail_sum & ~x.gate_fail_day_fraction).sum()),
            fail_fraction_only=int((~x.gate_fail_sum & x.gate_fail_day_fraction).sum()),
            fail_both=int((x.gate_fail_sum & x.gate_fail_day_fraction).sum()))
    write('existing_gate_subperiod_check.json',summaries)
    baseline_check=[]
    for b in ['fixed','rolling_stochastic']:
        x=d[d.method==b].pivot(index=['scenario_id','date'],columns='group',values='profit')
        if len(x):baseline_check.append(dict(method=b,rows=len(x),max_abs_diff=float((x.fourteen-x.seven).abs().max())))
    write('read_only_audit_metadata.json',dict(mode='read existing records only; no policy execution, solver, API or source-result mutation',
        rows=len(d),policy_rows=len(r),attribution_reports=len(a),decision_day_records=len(p),baseline_check=baseline_check))
    print(totals[['profit']].to_string());print(r.groupby(['group','branch','accepted_family']).size().to_string())
    print('OUTPUT',OUT)

if __name__=='__main__':main()
