"""Read-only view of permitted WITH packets; never chooses or writes a strategy."""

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
import sys,json,numpy as np
week=int(sys.argv[1])
base=Path(_workspace.resolve_path('code/attribution/results/SHANXI/retailer/lookback_7d/agent_full_period_v4/with_attribution'))
ready=sum((base/f"{i:03d}/week_{week:02d}/agent_input.json").exists() and (base/f"{i:03d}/week_{week:02d}/attribution_report.json").exists() for i in range(1,51))
if ready<50:
 print("PACKETS_READY",ready);sys.exit(0)
for sid in range(1,26 if week>=10 else 51):
 p=base/f'{sid:03d}/week_{week:02d}'
 a=json.loads((p/'agent_input.json').read_text());r=json.loads((p/'attribution_report.json').read_text())
 v=_workspace.mapped_call(np.load, [0], p/'proposal_inputs.npz');f=v['forecast'];y=v['actual'];assert f.shape==(3,24,3) and y.shape==(3,24,3)
 old=(p/'previous_strategy.py').read_text();pr=(p/'previous_proposal.py').read_text()
 e=a['ordinary_forecast_feedback'];d=y-f
 ratio=np.divide(y[:,:,0],f[:,:,0],out=np.ones((3,24)),where=f[:,:,0]>1e-9)
 out={'id':sid,'R':np.round(ratio.mean(1),3).tolist(),'D':np.round(d[:,:,0].mean(1),1).tolist(),'Lsd':round(ratio.std(),3),'LT':np.round(d[:,:,1].mean(1),1).tolist(),'DA':np.round(d[:,:,2].mean(1),1).tolist(),'A':[round(r['monetary_contributions_cny'][k]/1000,1) for k in ('load','lt_price','da_price')],'C':np.round(np.array(r['current_policy_diagnostics']['contributions_cny'])/1000,1).tolist(),'ok':a['previous_accepted']}
 print(json.dumps(out,separators=(',',':')))
 if old!=pr: print('DEPLOYED_SOURCE',sid,repr(old))
