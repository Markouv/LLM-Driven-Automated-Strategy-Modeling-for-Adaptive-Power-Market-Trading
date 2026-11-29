"""Independent read-only provenance and NumPy/SciPy statistics check; no optimizer."""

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
from datetime import datetime
from zoneinfo import ZoneInfo
import json
import itertools
import sys
import numpy as np
import pandas as pd
from scipy.stats import t

ROOT=Path(_workspace.resolve_path('code/..'))
CODE=(ROOT / _workspace.resolve_path('code/attribution/code/experiments/SHANXI/retailer/shanxi_retailor_50'))
BASE=(ROOT / _workspace.resolve_path('code/attribution/results/SHANXI/retailer/baseline_and_reference'))
OUT=BASE/'agent_fourteen_day_v1'
BRANCHES=('without_attribution','with_attribution')
METHODS=('with_attribution','without_attribution','fixed','rolling_stochastic')
PAIRS=(('with_attribution','without_attribution'),('with_attribution','fixed'),('with_attribution','rolling_stochastic'),('without_attribution','fixed'),('without_attribution','rolling_stochastic'),('rolling_stochastic','fixed'))
DATE_ARRAY=pd.date_range('2024-07-21','2025-07-09').strftime('%Y-%m-%d').to_numpy()
ERRORS={}

def read(path):return json.loads(path.read_text())
def require(ok,msg):
 if not ok:raise AssertionError(msg)
def close(a,b,key,tol=1e-6):
 a,b=np.asarray(a,dtype=float),np.asarray(b,dtype=float)
 require(a.shape==b.shape,key+': shape')
 require(np.isfinite(a).all() and np.isfinite(b).all(),key+': finite')
 error=float(np.max(abs(a-b))) if a.size else 0.
 ERRORS[key]=max(ERRORS.get(key,0),error)
 require(error<=tol,key+': numeric mismatch '+str(error))

def provenance():
 reg=read(OUT/'author_context_registry.json')
 require(reg['status']=='complete' and reg['contexts']==102 and reg['submitted_proposals']==5100,'registry totals')
 records={(r['branch'],r['completed_week']):r for r in reg['registry']}
 expected={(b,w) for b in BRANCHES for w in range(1,52)}
 require(len(reg['registry'])==len(records)==102 and set(records)==expected,'registry context coverage')
 handoffs=list((OUT/'author_context_handoffs').glob('*.json'))
 require(len(handoffs)==102,'handoff count')
 require({p.name for p in handoffs}=={f'{b}_week_{w:02d}.json' for b,w in expected},'handoff file identities')
 names=[];ids=[];submissions=0
 for b in BRANCHES:
  suffix='with' if b=='with_attribution' else 'without'
  for w in range(1,52):
   row=read(OUT/'author_context_handoffs'/f'{b}_week_{w:02d}.json')
   require(row==records[(b,w)],'registry/handoff equality')
   require(row['fork_turns']=='none' and row['same_inherited_configuration'] is True,'fresh inherited context configuration')
   require(row['scenario_ids']==list(range(1,51)) and row['external_api_calls']==0,'scope/calls')
   require(row['current_agent'].endswith(f'/fourteen_w{w:02d}_{suffix}'),'current agent identity')
   ids.append(row['current_agent'])
   if w==51: require(row['next_week'] is None and row['next_agent'] is None,'terminal null handoff')
   else:
    require(row['next_week']==w+1 and row['next_agent']==records[(b,w+1)]['current_agent'],'consecutive handoff link')
    require(row['next_agent'].startswith(row['current_agent']+'/'),'canonical child lineage')
   name=f'fourteen_day_w{w:02d}_{suffix}.py';names.append(name)
   require(_workspace.original_source_path(CODE/name).read_bytes()==(OUT/'author_source_snapshot'/name).read_bytes(),'author source byte equality '+name)
   for sid in range(1,51):
    folder=OUT/b/f'{sid:03d}'/f'week_{w:02d}'
    require(all((folder/n).is_file() for n in ('proposal.py','agent_decision.json','completed.json')),'proposal/completion inventory')
    submissions+=1
 require(len(set(ids))==102,'unique author context IDs')
 require(reg['source_scripts']==names,'registry source order')
 require({p.name for p in (OUT/'author_source_snapshot').iterdir()}==set(names),'author source exact inventory')
 require(submissions==5100,'full completed proposal count')
 source_matches=[];expected_docs=[]
 for p in sorted((OUT/'source_snapshot').iterdir()):
  if p.name.startswith('original_'):
   current=(ROOT / _workspace.resolve_path('code/attribution/code/strategies/SHANXI/retailer'))/p.name.removeprefix('original_')
  elif p.name=='FOURTEEN_DAY_AUTHOR_PROTOCOL_clarified_week15.txt':
   current=CODE/'FOURTEEN_DAY_AUTHOR_PROTOCOL.txt'
  else:current=CODE/p.name
  current = _workspace.original_source_path(current)
  require(current.exists(),'snapshot archived counterpart '+p.name)
  if p.read_bytes()==current.read_bytes():source_matches.append(p.name)
  else:
   require(p.name=='FOURTEEN_DAY_AUTHOR_PROTOCOL.txt','unexpected source difference '+p.name)
   before=p.read_text().splitlines();after=current.read_text().splitlines()
   require(len(before)==len(after),'protocol clarification changed line count')
   changed=[i for i,(a,b) in enumerate(zip(before,after)) if a!=b]
   require(len(changed)==1 and 'previous_accepted' in after[changed[0]] and '第15周' in after[changed[0]],'only week15 as-of-state clarification')
   expected_docs.append(dict(file=p.name,line=changed[0]+1,before=before[changed[0]],after=after[changed[0]],
    interpretation='Clarifies allowed w-2 previous_accepted versus forbidden w-1 acceptance/proposal; numerical code and packet construction are unchanged. Original and clarification snapshots both retained.'))
 require(len(expected_docs)==1,'expected original protocol snapshot retained')
 return dict(status='passed',contexts=102,handoffs=102,unique_context_ids=102,source_scripts=102,
  source_byte_matches=102,completed_proposal_inventory=5100,terminal_null_branches=list(BRANCHES),
  all_forks_none=True,same_inherited_configuration=True,all_registry_records_equal_handoffs=True,
  dependency_byte_matches=source_matches,expected_document_differences=expected_docs,
  limitation='Metadata, byte equality and saved lineage verify provenance records; they do not prove identical hidden reasoning effort or reconstruct private Agent contexts.')

def totals(frame,label):
 require(set(frame.method)==set(METHODS),label+': method coverage')
 require(sorted(frame.scenario_id.unique())==list(range(1,51)),label+': scenario coverage')
 require(len(frame)==70800 and not frame.duplicated(['scenario_id','method','date']).any(),label+': unique daily coverage')
 values=np.empty((50,4))
 for i,sid in enumerate(range(1,51)):
  for j,m in enumerate(METHODS):
   part=frame[(frame.scenario_id==sid)&(frame.method==m)].sort_values('date')
   require(np.array_equal(part.date.to_numpy(),DATE_ARRAY),label+': full calendar')
   a=part.profit.to_numpy(float);require(np.isfinite(a).all(),label+': finite daily profits')
   values[i,j]=np.sum(a,dtype=np.float64)
 return values

def stats(v,paired=False):
 require(v.shape==(50,), '50 trajectory totals')
 mean=float(np.mean(v));sd=float(np.std(v,ddof=1));se=sd/np.sqrt(50);half=float(t.ppf(.975,49)*se)
 r=dict(n=50,degrees_of_freedom=49,mean_profit=mean,ci95_low=mean-half,ci95_high=mean+half,
  sample_sd=sd,standard_error=float(se),median=float(np.median(v)),q25=float(np.quantile(v,.25)),q75=float(np.quantile(v,.75)))
 if paired:r.update(mean_difference_cny=mean,paired_two_sided_p_value=float(2*t.sf(abs(mean/se),49)) if se else (1. if abs(mean)<1e-12 else 0.),
  wins=int((v>.01).sum()),losses=int((v<-.01).sum()),ties=int((abs(v)<=.01).sum()),tie_tolerance_cny=.01)
 return r

def check_row(row,expected,label):
 for key,value in expected.items():close(row[key],value,label+'/'+key,tol=1e-12 if key=='paired_two_sided_p_value' else 1e-6)


def final_statistics(prov):
 complete=read(OUT/'completion.json');require(complete['status']=='completed' and complete['completed_updates']==5100,'completed full experiment')
 daily=_workspace.mapped_call(pd.read_csv, [0], OUT/'comparison_daily.csv')
 new=totals(daily,'fourteen-day')
 old_daily=_workspace.mapped_call(pd.read_csv, [0], BASE/'agent_full_period_v4/comparison_daily.csv')
 old_daily=old_daily[old_daily.date.isin(DATE_ARRAY)]
 old=totals(old_daily,'archived seven-day same dates')
 summary=_workspace.mapped_call(pd.read_csv, [0], OUT/'full_period_profit_summary.csv').set_index('method')
 pairs=_workspace.mapped_call(pd.read_csv, [0], OUT/'full_period_paired_profit_comparisons.csv').set_index(['left','right'])
 historical_summary=_workspace.mapped_call(pd.read_csv, [0], OUT/'historical_seven_day_same_dates_summary.csv').set_index('method')
 historical_pairs=_workspace.mapped_call(pd.read_csv, [0], OUT/'historical_fourteen_day_minus_seven_day.csv').set_index('method')
 saved_scenes=_workspace.mapped_call(pd.read_csv, [0], OUT/'full_period_profit_by_scenario.csv').set_index('scenario_id')
 require(len(summary)==len(historical_summary)==4 and set(summary.index)==set(METHODS) and set(historical_summary.index)==set(METHODS),'four summary rows')
 require(len(pairs)==6 and set(pairs.index)==set(PAIRS),'six paired rows')
 require(len(historical_pairs)==2 and set(historical_pairs.index)==set(BRANCHES),'two historical pair rows')
 require(len(saved_scenes)==50 and set(saved_scenes.index)==set(range(1,51)),'50 saved scenario totals')
 all_stats={};old_stats={};pair_stats={};hist_stats={}
 for j,m in enumerate(METHODS):
  all_stats[m]=stats(new[:,j]);old_stats[m]=stats(old[:,j])
  check_row(summary.loc[m],all_stats[m],'fourteen_summary/'+m)
  check_row(historical_summary.loc[m],old_stats[m],'historical_seven_summary/'+m)
  close(saved_scenes.loc[list(range(1,51)),m].to_numpy(),new[:,j],'scenario_totals/'+m)
 for l,r in PAIRS:
  expected=stats(new[:,METHODS.index(l)]-new[:,METHODS.index(r)],paired=True)
  check_row(pairs.loc[(l,r)],expected,'paired/'+l+'-'+r);pair_stats[l+'-minus-'+r]=expected
 for b in BRANCHES:
  j=METHODS.index(b);expected=stats(new[:,j]-old[:,j],paired=True)
  check_row(historical_pairs.loc[b],expected,'historical_difference/'+b);hist_stats[b]=expected
 for m in ('fixed','rolling_stochastic'):
  left=daily[daily.method==m].sort_values(['scenario_id','date']);right=old_daily[old_daily.method==m].sort_values(['scenario_id','date'])
  require(left[['scenario_id','date']].reset_index(drop=True).equals(right[['scenario_id','date']].reset_index(drop=True)),'same baseline identities')
  close(left.profit.to_numpy(),right.profit.to_numpy(),'unchanged_baseline/'+m)
 return dict(schema='fourteen_day_final_independent_crosscheck_v1',status='passed',
  checked_at=datetime.now(ZoneInfo('Asia/Hong_Kong')).isoformat(),provenance=prov,
  input='comparison_daily.csv; independently read archived seven-day comparison_daily.csv',
  sample_unit='One complete synthetic forecast trajectory; 50 matched trajectory totals per method',
  scored_dates=[str(DATE_ARRAY[0]),str(DATE_ARRAY[-1])],scored_days=354,daily_rows_per_group=70800,
  method='Independent NumPy sums and mean/sample SD; SciPy t quantile at 0.975 with 49 degrees of freedom. Subtract matched scenario totals before paired inference.',
  unit='CNY',full_period_profit_stats=all_stats,full_period_paired_stats=pair_stats,
  archived_seven_day_same_dates_stats=old_stats,fourteen_minus_archived_seven_day_stats=hist_stats,
  maximum_absolute_field_difference=max(ERRORS.values(),default=0),differences_by_field=ERRORS,
  numerical_tolerance_cny=1e-6,p_value_tolerance=1e-12,
  historical_comparison='Descriptive same-date historical reference; adaptive initial state, authoring paths and as-of-cutoff inheritance differ. Not an isolated causal window-length comparison.',
  original_execution_files_modified=False,author_contexts_read_or_modified=False,new_proposals=0,
  optimizer_calls=0,external_api_calls=0)

if __name__=='__main__':
 prov=provenance()
 if not (OUT/'completion.json').exists():
  Path('/tmp/fourteen_final_provenance_check.json').write_text(json.dumps(prov,ensure_ascii=False,indent=2))
  print(json.dumps(dict(status='provenance_passed_waiting_for_completion',contexts=102,scripts=102,dependencies=len(prov['dependency_byte_matches']),expected_document_differences=len(prov['expected_document_differences'])),ensure_ascii=False))
 else:
  result=final_statistics(prov)
  (OUT/'final_statistics_crosscheck.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False))
  print(json.dumps(dict(status=result['status'],maximum_difference=result['maximum_absolute_field_difference'],contexts=102,scenario_count=50,four_method_checks=4,paired_checks=6,historical_difference_checks=2,optimizer_calls=0),ensure_ascii=False))
