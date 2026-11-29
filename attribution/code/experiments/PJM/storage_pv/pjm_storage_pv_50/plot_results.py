"""Plot completed cash results; uncertainty uses paired full scenario trajectories."""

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
from scipy.stats import t
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from run_experiment import OUT


def main():
    dest=OUT/'summary'
    payload=json.loads((dest/'result_payload.json').read_text())
    assert payload['days']==139 and payload['n_scenarios']==50
    daily=_workspace.mapped_call(pd.read_csv, [0], dest/'daily_profit.csv',parse_dates=['date'])
    dates=pd.DatetimeIndex(sorted(daily.date.unique()))
    curves={}
    for method in ['with_attribution','without_attribution','fixed']:
        table=daily[daily.method==method].pivot(index='scenario_id',columns='date',values='profit')
        table=table.reindex(index=range(1,51),columns=dates)
        assert table.shape==(50,139) and table.notna().all().all()
        curves[method]=table.to_numpy().cumsum(axis=1)
    gt=_workspace.mapped_call(pd.read_csv, [0], dest/'groundtruth_daily.csv',parse_dates=['date']).set_index('date').reindex(dates)
    assert len(gt)==139 and gt.profit.notna().all()
    plt.rcParams.update({'font.family':'Arial Unicode MS','axes.unicode_minus':False,
        'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
    fig,axes=plt.subplots(2,1,figsize=(12,8),sharex=True,layout='constrained')
    names={'with_attribution':'有归因自适应','without_attribution':'无归因自适应','fixed':'固定策略'}
    colors={'with_attribution':'#2463A4','without_attribution':'#D98037','fixed':'#7E848B'}
    for method,values in curves.items():
        axes[0].plot(dates,values.mean(axis=0)/1e4,label=names[method],color=colors[method],lw=1.8)
    axes[0].plot(dates,gt.profit.to_numpy().cumsum()/1e4,label='Groundtruth（共同最优上界）',color='#273345',ls='--',lw=1.6)
    axes[0].set(ylabel='累计利润（万美元）',title='50条预测轨迹的平均累计交易利润')
    axes[0].legend(ncol=2,fontsize=10);axes[0].grid(axis='y',alpha=.18)
    difference=curves['with_attribution']-curves['without_attribution']
    mean=difference.mean(axis=0);half=t.ppf(.975,49)*difference.std(axis=0,ddof=1)/np.sqrt(50)
    axes[1].plot(dates,mean/1e4,color='#2463A4',label='有归因减无归因：配对均值',lw=1.8)
    axes[1].fill_between(dates,(mean-half)/1e4,(mean+half)/1e4,color='#2463A4',alpha=.18,label='点位95%均值置信区间')
    axes[1].axhline(0,color='#60666D',lw=.9,ls='--')
    axes[1].set(ylabel='配对累计利润差（万美元）',xlabel='2025年交付日期',title='同编号轨迹内的累计利润差')
    axes[1].legend(fontsize=10);axes[1].grid(axis='y',alpha=.18)
    axes[1].xaxis.set_major_locator(mdates.MonthLocator());axes[1].xaxis.set_major_formatter(mdates.DateFormatter('%m-%d'))
    fig.suptitle('PJM接口价格＋估算光伏：7天窗口自适应实验',fontsize=16)
    fig.savefig(dest/'累计利润与配对差.png',dpi=160)
    fig.savefig(dest/'累计利润与配对差.pdf')
    plt.close(fig)
    (dest/'图表说明.txt').write_text('Kov：上图是50条完整预测轨迹的平均累计现金利润；Groundtruth只含一条共同真值最优路径。\n下图先在同编号轨迹内取有归因减无归因，再随日期累计；每日期区间为50条配对累计差的均值95% Student t区间。它不是整个日期范围的同时置信带，也不是139个独立交易日的置信区间。\n总体比较以最后一日的全期配对区间为主。滚动基线未完整，未纳入本图。\n')
    print(str(dest/'累计利润与配对差.png'))

if __name__=='__main__': main()
