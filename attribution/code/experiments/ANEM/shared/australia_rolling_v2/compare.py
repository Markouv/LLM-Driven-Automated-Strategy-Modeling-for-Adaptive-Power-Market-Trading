"""Unfiltered signed cash comparison; never used by parameter selection."""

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
import pandas as pd
from models import ROOT,V1,LEGACY,COLS,FSET,BSET,write
OUT=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_rolling_v2'))

def adaptive_dir(asset,month):
 if month=='202502':return 'results_forcast'
 if asset=='thermal':
  if month<='202506':return 'results_forcast_improve1'
  if month<='202511':return 'results_forcast_improve3'
  return 'results_forcast_improve4'
 if month<='202505':return 'results_forcast_improve0'
 if month<='202511':return 'results_forcast_improve2'
 return 'results_forcast_improve3'

def main():
 global OUT
 import argparse
 parser=argparse.ArgumentParser();parser.add_argument('--run-dir',type=Path,default=OUT);args=parser.parse_args();OUT=args.run_dir.resolve()
 assert (OUT/'execution_completion.json').exists(),'Compare only once full run is complete'
 current=_workspace.mapped_call(pd.read_csv, [0], OUT/'daily_profit.csv');previous=_workspace.mapped_call(pd.read_csv, [0], V1/'daily_profit.csv');fixed=_workspace.mapped_call(pd.read_csv, [0], V1/'archived_fixed_resettled.csv')
 assert len(current)==730
 references=[];missing=[]
 with _workspace.mapped_call(np.load, [0], OUT/'aligned_inputs.npz') as z:
  for i,date in enumerate(z['dates']):
   if date<'2025-02-01':continue
   tag=date.replace('-','');month=tag[:6];actual=z['actual'][i];rows=[dict(zip(COLS,x),DATE_KEY=tag) for x in actual]
   for asset,kind in [('thermal','BW'),('battery','Battery')]:
    folder=adaptive_dir(asset,month);fn=f'BAYSWATER_PORTFOLIO_{tag}_results_adjusted.json' if kind=='BW' else f'BHB1_{tag}_results_adjusted.json'
    files=list((LEGACY/kind/folder).glob(f'*{month}/{fn}'));assert len(files)==1,(asset,date,files)
    p=files[0];r=json.loads(p.read_text())
    if ('units' if kind=='BW' else 'P_d') not in r:
     missing.append(dict(asset=asset,date=date,method='with_attribution',source=str(p),status=r.get('status')));profit=np.nan
    elif kind=='BW':profit=sum(FSET.settle_unit_price_taker(v,rows)['profit_price_taker_pwl'] for v in r['units'].values())
    else:profit=BSET.settle_bess_result_file(p,rows)['price_taker_objective']
    references.append(dict(asset=asset,date=date,with_attribution_profit_aud=profit,source=str(p),stage_strategy=folder))
 ref=pd.DataFrame(references);ref.to_csv(OUT/'with_attribution_resettled.csv',index=False);write(OUT/'missing_adaptive_records.json',missing)
 merged=current[['asset','date','profit_aud','selected_alpha']].rename(columns={'profit_aud':'rolling_v2_profit_aud'}).merge(previous[['asset','date','profit_aud']].rename(columns={'profit_aud':'rolling_v1_profit_aud'}),on=['asset','date'],validate='one_to_one').merge(fixed[['asset','date','archived_fixed_profit_aud']],on=['asset','date'],validate='one_to_one').merge(ref,on=['asset','date'],validate='one_to_one')
 methods=['rolling_v2_profit_aud','rolling_v1_profit_aud','archived_fixed_profit_aud','with_attribution_profit_aud']
 merged.to_csv(OUT/'comparison_daily.csv',index=False)
 sums=[];common=[]
 for asset,df in merged.groupby('asset'):
  for method in methods:sums.append(dict(asset=asset,method=method,valid_days=int(df[method].notna().sum()),profit_aud=df[method].sum()))
  valid=df.dropna(subset=methods)
  item=dict(asset=asset,days=len(valid),**{m:float(valid[m].sum()) for m in methods})
  item.update(v2_minus_fixed_aud=item['rolling_v2_profit_aud']-item['archived_fixed_profit_aud'],v2_minus_attribution_aud=item['rolling_v2_profit_aud']-item['with_attribution_profit_aud'],v2_minus_v1_aud=item['rolling_v2_profit_aud']-item['rolling_v1_profit_aud'])
  common.append(item)
 pd.DataFrame(sums).to_csv(OUT/'profit_by_method.csv',index=False);pd.DataFrame(common).to_csv(OUT/'common_period_comparison.csv',index=False)
 merged['month']=merged.date.str[:7];merged.groupby(['asset','month'])[methods].sum(min_count=1).to_csv(OUT/'comparison_monthly.csv')
 print(pd.DataFrame(common).to_string(index=False));print('Reference missing records',missing)
if __name__=='__main__':main()
