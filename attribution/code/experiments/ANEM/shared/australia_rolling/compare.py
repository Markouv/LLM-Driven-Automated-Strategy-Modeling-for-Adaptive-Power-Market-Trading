"""Resettle archived actions; compare the same 365 observed dates without new policies."""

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
from run import OUT,LEGACY,COLS,module,plain,write

def main():
 global OUT
 import argparse
 parser=argparse.ArgumentParser();parser.add_argument('--run-dir',type=Path,default=OUT);args=parser.parse_args();OUT=args.run_dir.resolve()
 records=[];versions=[];missing=[]
 with _workspace.mapped_call(np.load, [0], OUT/'aligned_inputs.npz') as z:
  for i,date in enumerate(z['dates']):
   if date<'2025-02-01':continue
   tag=date.replace('-','');month=tag[:6];actual=z['actual'][i]
   rows=[dict(zip(COLS,row),DATE_KEY=tag) for row in actual]
   for asset,dn in [('thermal','BW'),('battery','Battery')]:
    module_=module(f'settle_archive_{asset}',LEGACY/dn/'settlement.py')
    root=LEGACY/dn/'results_forcast'/f'results_forcast_bias_corrected_{month}'
    p=root/(f'BAYSWATER_PORTFOLIO_{tag}_results_adjusted.json' if dn=='BW' else f'BHB1_{tag}_results_adjusted.json')
    d=json.loads(p.read_text())
    if ('units' if asset=='thermal' else 'P_d') not in d:
     missing.append(dict(asset=asset,date=date,source=str(p),status=d.get('status')))
     records.append(dict(asset=asset,date=date,archived_fixed_profit_aud=float('nan'),source=str(p)))
     continue
    if asset=='thermal':
     c=[module_.settle_unit_price_taker(u,rows) for u in d['units'].values()]
     profit=sum(x['profit_price_taker_pwl'] for x in c)
     versions.append(dict(date=date,source=str(p),contains_P_E_tilde='P_E_tilde' in d))
    else:
     c=module_.settle_bess_result_file(p,rows);profit=c['price_taker_objective']
    records.append(dict(asset=asset,date=date,archived_fixed_profit_aud=profit,source=str(p)))
 archived=pd.DataFrame(records);archived.to_csv(OUT/'archived_fixed_resettled.csv',index=False)
 write(OUT/'archive_missing_decisions.json',missing)
 write(OUT/'thermal_archive_version_inventory.json',dict(days=365,modified_energy_valuation_days=sum(v['contains_P_E_tilde'] for v in versions),dates=versions))
 current=_workspace.mapped_call(pd.read_csv, [0], OUT/'daily_profit.csv');merged=current.merge(archived,on=['asset','date'],validate='one_to_one')
 merged['rolling_minus_archived_aud']=merged['profit_aud']-merged['archived_fixed_profit_aud'];merged.to_csv(OUT/'comparison_daily.csv',index=False)
 totals=[]
 for asset,df in merged.groupby('asset'):
  matched=df.dropna(subset=['archived_fixed_profit_aud'])
  totals.append(dict(asset=asset,rolling_days=len(df),rolling_full_profit_aud=df['profit_aud'].sum(),archived_valid_days=len(matched),rolling_on_matched_dates_aud=matched['profit_aud'].sum(),archived_fixed_matched_profit_aud=matched['archived_fixed_profit_aud'].sum(),matched_difference_aud=matched['rolling_minus_archived_aud'].sum()))
 total=pd.DataFrame(totals)
 total.to_csv(OUT/'comparison_full_period.csv',index=False)
 merged['month']=merged['date'].str[:7]
 merged.groupby(['asset','month'])[['profit_aud','archived_fixed_profit_aud','rolling_minus_archived_aud']].sum().to_csv(OUT/'comparison_monthly.csv')
 print(total.to_string(index=False));print('Missing archived decisions:',missing)
if __name__=='__main__':main()
