"""Read only the authorized three-day packets for cases 026–050."""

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

import json, sys
Path = _workspace.WorkspacePath
import numpy as np
week=int(sys.argv[1]);root=Path(_workspace.resolve_path('code/attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4/with_attribution'))
ready=[sid for sid in range(26,51) if all((root/f'{sid:03d}'/f'week_{week:02d}'/name).exists() for name in ('agent_input.json','attribution_report.json'))]
print('READY',week,len(ready))
if len(ready)!=25:sys.exit()
for sid in range(26,51):
 d=root/f'{sid:03d}'/f'week_{week:02d}';a=json.loads((d/'agent_input.json').read_text());r=json.loads((d/'attribution_report.json').read_text());f=a['ordinary_forecast_feedback'];st=f['forecast_error_statistics'];c=r['current_policy_diagnostics']
 assert f['historical_days']==3 and r['historical_days']==3
 def rd(x):return np.round(x,2).tolist()
 print(sid,'A',a['previous_accepted'],'biasF-A',rd([v['bias'] for v in st.values()]),'mae',rd([v['mae'] for v in st.values()]),'ratio',rd(f['load_ratio_daily_means']),'std',round(f['load_ratio_std'],3),'dayA-F',rd(f['actual_minus_forecast_daily_means']),'block',rd(f['residual_6hour_block_means']))
 print('ref/cur',rd(list(r['monetary_contributions_cny'].values())),rd(c['contributions_cny']),'signerr',[v['spread_direction_error_hours'] for v in r['daily']],'qexdf',[[round(v['total_quantity_to_actual_load'],2),v['excess_hours'],v['deficit_hours']] for v in c['daily']],'costsum',rd(np.sum([[v[k] for k in ['profit','deficit_cost','excess_cost','dev_neg_cost','dev_pos_cost']] for v in a['realized_trading_feedback']],axis=0)))
 for kind in ([] if len(sys.argv)>2 and a['previous_accepted'] else ['previous_strategy.py','previous_proposal.py']):
  source=(d/kind).read_text()
  if kind=='previous_proposal.py' and source==deployed:continue
  print(kind,source[source.index('    d='):] if '    d=' in source else source)
  if kind=='previous_strategy.py':deployed=source
