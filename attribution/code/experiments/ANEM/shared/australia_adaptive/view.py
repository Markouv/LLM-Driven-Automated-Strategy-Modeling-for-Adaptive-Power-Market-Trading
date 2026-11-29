"""Compact author packets only. No current-week validation or deployment reads."""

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
from common import *

def main():
    p=argparse.ArgumentParser();p.add_argument('week',type=int);p.add_argument('branch',choices=BRANCHES);args=p.parse_args()
    for asset in ASSETS:
        dest=folder(asset,args.branch,args.week);d=read(dest/'agent_input.json')
        r=dict(asset=asset,week=args.week,dates=d['reasoning_dates'],previous_accepted=d['previous_accepted'])
        r['errors_rawbias_effectivebias_mae']={b:[round(d['block_errors'][b][k],2) for k in ['raw_bias','effective_bias','effective_mae']] for b in BLOCKS}
        r['daily_raw_bias']={b:np.round(d['block_errors'][b]['raw_daily_bias'],2).tolist() for b in BLOCKS}
        r['profit']=[round(v['cash']['profit'],2) for v in d['realized_feedback']]
        r['components']={k:round(sum(v['cash'][k] for v in d['realized_feedback']),2) for k in ('energy','fcas','operating_cost','startup_cost')}
        r['baseline_alpha']=[v['baseline_alpha'] for v in d['realized_feedback']]
        r['previous_source']=(dest/'previous_strategy.py').read_text()
        if args.branch=='with_attribution':r[_workspace.resolve_path('code/attribution/code/llm/attribution')]={b:{k:round(v,2) for k,v in c.items()} for b,c in read(dest/'attribution_report.json')['contributions'].items()}
        print(json.dumps(r,ensure_ascii=False,separators=(',',':')))
if __name__=='__main__':main()
