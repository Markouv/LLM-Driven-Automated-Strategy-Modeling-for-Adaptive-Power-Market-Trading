"""Only aggregate the complete experiment, after all proposals are fixed."""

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

import shutil
import pandas as pd
from common import *

def main():
    rows=[];gates=[]
    for asset in ASSETS:
        for branch in BRANCHES:
            for week in range(1,54):
                dest=folder(asset,branch,week);done=read(dest/'completed.json');gate=read(dest/'economic_acceptance.json')
                gates.append(dict(asset=asset,method=branch,week=week,accepted=gate['accepted'],validation_gain_aud=gate['total_gain_aud']))
                for p in sorted((dest/'deployment').iterdir()):
                    cash=read(p/'settlement.json');rows.append(dict(asset=asset,method=branch,week=week,date=p.name,accepted=done['accepted'],profit_aud=cash['profit_aud'],**components(asset,cash)))
    df=pd.DataFrame(rows);assert len(df)==1460
    assert not df.duplicated(['asset','method','date']).any()
    df.to_csv(OUT/'adaptive_daily_profit.csv',index=False);pd.DataFrame(gates).to_csv(OUT/'acceptance_summary.csv',index=False)
    rolling = _workspace.mapped_call(pd.read_csv, [0], ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/paper_rolling.csv'))
    table = df.pivot(index=['asset','date'], columns='method', values='profit_aud').reset_index().merge(rolling, on=['asset','date'], validate='one_to_one')
    table.to_csv(OUT/'comparison_daily.csv', index=False)
    methods = ['with_attribution','without_attribution','rolling_stochastic_profit_aud']
    totals = []
    for asset, group in table.groupby('asset'):
        assert len(group) == 365 and not group[methods].isna().any().any()
        for method in methods:
            totals.append(dict(asset=asset, method=method, days=365, profit_aud=group[method].sum()))
    pd.DataFrame(totals).to_csv(OUT/'profit_summary_full_period.csv', index=False)
    pd.DataFrame(totals).to_csv(OUT/'profit_summary_common_period.csv', index=False)
    write(OUT/'completion.json', dict(status='complete', proposals=212, deployments=1460, weeks=53))
    print(pd.DataFrame(totals).to_string(index=False))

if __name__ == '__main__':
    main()
