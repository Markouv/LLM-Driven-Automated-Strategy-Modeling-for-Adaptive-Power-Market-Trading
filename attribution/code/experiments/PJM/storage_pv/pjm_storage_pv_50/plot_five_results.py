"""Five-method cash curves and paired intervals; no changes to earlier figures."""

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

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from summarize_five_methods import DEST, METHODS, NAMES


def main():
    p=DEST/'summary';daily=_workspace.mapped_call(pd.read_csv, [0], p/'daily_profit.csv',parse_dates=['date'])
    pairs=_workspace.mapped_call(pd.read_csv, [0], p/'paired_profit_comparisons.csv')
    gt=_workspace.mapped_call(pd.read_csv, [0], p/'groundtruth_daily.csv',parse_dates=['date'])
    colors=dict(with_attribution='#2463A4',without_attribution='#D98037',rolling='#31856A',fixed='#7E848B')
    plt.rcParams.update({'font.family':'Arial Unicode MS','axes.unicode_minus':False,
                         'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
    fig,axes=plt.subplots(2,1,figsize=(12,8),gridspec_kw={'height_ratios':[2,1]},layout='constrained')
    dates=pd.DatetimeIndex(sorted(daily.date.unique()))
    for method in METHODS:
        table=daily[daily.method==method].pivot(index='scenario_id',columns='date',values='profit').reindex(index=range(1,51),columns=dates)
        assert table.shape==(50,139) and table.notna().all().all()
        axes[0].plot(dates,table.to_numpy().cumsum(1).mean(0)/1e4,color=colors[method],lw=1.8,label=NAMES[method])
    axes[0].plot(gt.date,gt.profit.cumsum()/1e4,color='#273345',ls='--',lw=1.6,label='Groundtruth（共同最优上界）')
    axes[0].set(ylabel='累计利润（万美元）',title='50条预测轨迹的平均累计交易利润')
    axes[0].xaxis.set_major_locator(mdates.MonthLocator());axes[0].xaxis.set_major_formatter(mdates.DateFormatter('%m-%d'))
    axes[0].legend(ncol=3,fontsize=10);axes[0].grid(axis='y',alpha=.18)
    references=['without_attribution','rolling','fixed']
    for y,method in enumerate(references):
        row=pairs[(pairs.method_a=='with_attribution')&(pairs.method_b==method)].iloc[0]
        m=row.mean_usd/1e4;lo=row.ci95_low_usd/1e4;hi=row.ci95_high_usd/1e4
        axes[1].errorbar(m,y,xerr=np.array([[m-lo],[hi-m]]),fmt='o',color=colors[method],capsize=5,lw=2)
        axes[1].annotate(f'{m:.2f} [{lo:.2f}, {hi:.2f}]',(hi,y),xytext=(8,0),textcoords='offset points',va='center',fontsize=10)
    axes[1].set_yticks(range(3),['有归因－'+NAMES[m] for m in references])
    axes[1].invert_yaxis();axes[1].axvline(0,color='#60666D',ls='--',lw=.9)
    axes[1].set(xlabel='全期配对利润差（万美元）：均值及95%区间',title='同编号轨迹的累计利润差（50对）')
    axes[1].margins(x=.35,y=.5);axes[1].grid(axis='x',alpha=.18)
    fig.suptitle('PJM接口价格＋估算光伏：五方法完整比较',fontsize=16)
    fig.savefig(p/'五方法利润与配对区间.png',dpi=160);fig.savefig(p/'五方法利润与配对区间.pdf');plt.close(fig)
    (p/'图表说明.txt').write_text('Kov：上图比较139天累计现金利润；四种预测驱动方法为50条轨迹的均值，Groundtruth是一条共同真值最优路径。\n下图先在同编号场景内计算有归因减各参照的全期累计利润差，再计算50对的均值及95% Student t区间。各区间不是多重比较同时置信区间。\n全部图表基于保存结果，原两自适应图表不覆盖。\n')
    print(p/'五方法利润与配对区间.png')


if __name__=='__main__': main()
