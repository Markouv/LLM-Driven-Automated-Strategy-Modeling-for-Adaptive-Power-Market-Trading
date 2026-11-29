"""Static scientific figures plus a local, offline image browser for all 50 paths."""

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
import argparse
import json
import shutil
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
import matplotlib.dates as mdates

ROOT=_workspace.WorkspacePath(_workspace.PROJECT_ROOT)
parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,default=(ROOT / _workspace.resolve_path('code/data/scenarios/PJM/storage_pv/scenario_review_v1')))
OUT=parser.parse_args().out
REVIEW=OUT/'review'
KEYS=['da_price','rt_price','da_pv','rt_pv'];NAMES=['日前价格','实时价格','日前光伏','实时光伏']
plt.rcParams.update({'font.family':'Arial Unicode MS','axes.unicode_minus':False,
    'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white',
    'axes.labelcolor':'#26364a','text.color':'#26364a','axes.edgecolor':'#A4AFBB',
    'savefig.facecolor':'white'})
payload=json.loads((REVIEW/'review_payload.json').read_text())
truth=dict(_workspace.mapped_call(np.load, [0], OUT/'truth.npz'));dates=pd.to_datetime(truth['dates']);days=len(dates)
metrics=pd.DataFrame(payload['metrics']);sums=pd.DataFrame(payload['summary'])

# Achieved error scale by trajectory, without selecting on downstream profit.
fig,axs=plt.subplots(2,2,figsize=(14,8.5),layout='constrained')
for j,(ax,key) in enumerate(zip(axs.ravel(),KEYS)):
    m=metrics[(metrics.variable==key)&(metrics.scope=='全部153天')].sort_values('scenario_id')
    scale=100 if j>=2 else 1
    ax.plot(range(1,51),m.mae*scale,'o-',color='#2658A6',ms=3,lw=1,label='新场景 MAE')
    a=payload['anchors'][j]
    ax.axhline(a['reference_mae_all']*scale,color='#B87128',ls='--',lw=1.5,label='校正后旧预测 MAE')
    ax.set(title=NAMES[j],xlabel='场景编号',ylabel='容量因子百分点' if j>=2 else '美元/MWh')
    ax.set_xticks([1,10,20,30,40,50]);ax.grid(axis='y',alpha=.18);ax.legend(fontsize=9)
fig.suptitle('50条完整轨迹的预测误差规模',fontsize=16)
fig.savefig(REVIEW/'50场景误差规模.png',dpi=150);plt.close(fig)

# Calendar distinguishes event identities, not arbitrary scenario groups.
colors=['#CBD3DC','#2458A6','#66A1D2','#4E927C','#9FC3A7','#8867A7','#C88C4F','#C4656B']
calendar=np.zeros((50,days),int)
for s in payload['stages']:calendar[int(s['scenario_id'])-1,s['start_day']:s['end_day_exclusive']]=int(s['event'][1:])
fig,ax=plt.subplots(figsize=(15,12),layout='constrained')
im=ax.imshow(calendar,aspect='auto',interpolation='nearest',cmap=ListedColormap(colors),norm=BoundaryNorm(np.arange(-.5,8.5),8))
for p in payload['pulses']:
    ax.scatter(p['start_day']+(p['days']-1)/2,int(p['scenario_id'])-1,
        marker='o' if p['kind']=='bias' else 'x',c='black',s=12,lw=.7)
tick=[0,30,61,92,122,152];ax.set_xticks(tick,[dates[i].strftime('%m-%d') for i in tick])
ax.set_yticks(np.arange(0,50),[f'{i:03d}' for i in range(1,51)],fontsize=7)
ax.set(xlabel='2025年纽约当地日期',ylabel='场景编号',title='每条轨迹均覆盖 E1—E7；圆点为偏差冲击，叉号为波动冲击')
cb=fig.colorbar(im,ax=ax,ticks=range(8),fraction=.025,pad=.015)
cb.ax.set_yticklabels(['E0 稳定','E1 日前价偏差','E2 实时价偏差','E3 日前光伏偏差',
                        'E4 实时光伏波动','E5 双价格波动','E6 双光伏渐变','E7 四变量渐变'])
fig.savefig(REVIEW/'50场景事件日历.png',dpi=150);plt.close(fig)

# Explicit input correction illustration for the first day.
source=_workspace.mapped_call(pd.read_csv, [0], (ROOT / _workspace.resolve_path('code/data/market_data/PJM/PV/202506/20250601_nasa_power_pv_estimate.csv')))
fig,axs=plt.subplots(1,2,figsize=(14,4.5),layout='constrained')
axs[0].plot(np.arange(48)/2,source.capacity_factor_ac*150,color='#A4AFBB',ls='--',label='旧按文件行号直接对应')
axs[0].plot(np.arange(48)/2,truth['rt_pv'][0]*150,color='#2658A6',label='UTC转纽约当地时间后')
axs[0].set(title='6月1日光伏时间对齐',xlabel='纽约当地小时',ylabel='估算出力 MW');axs[0].legend(fontsize=9)
axs[1].plot(np.arange(48)/2,truth['rt_pv'][0]*150,color='#2658A6',label='半小时基准')
axs[1].step(np.arange(24),truth['da_pv'][0]*150,where='post',color='#B87128',label='两个半小时平均的小时基准')
axs[1].set(title='统一小时与半小时能量口径',xlabel='纽约当地小时',ylabel='估算出力 MW');axs[1].legend(fontsize=9)
for ax in axs:ax.grid(alpha=.15)
fig.savefig(REVIEW/'时间轴与光伏聚合.png',dpi=150);plt.close(fig)

for sid in range(1,51):
    f=dict(_workspace.mapped_call(np.load, [0], OUT/f'scenarios/formal/formal_{sid:03d}.npz'))
    meta=json.loads((OUT/f'metadata/formal_{sid:03d}.json').read_text())
    fig,axs=plt.subplots(4,2,figsize=(16,11),layout='constrained',width_ratios=[1.2,1])
    for j,key in enumerate(KEYS):
        a,b=axs[j];scale=100 if j>=2 else 1
        e=(f[key]-truth[key])*scale
        a.plot(dates,np.abs(e).mean(1),color='#B87128',lw=1,label='日 MAE（全时段）')
        a.plot(dates,e.mean(1),color='#2658A6',lw=1,label='日平均误差')
        a.axhline(0,color='#7A8796',lw=.5)
        for stage in meta['stages'][1:]:
            a.axvline(dates[stage['start_day']],color='#ADB6C2',lw=.7,ls=':')
            if j==0:a.text(dates[stage['start_day']],1.01,stage['event'],transform=a.get_xaxis_transform(),fontsize=7,ha='left')
        a.set_ylabel(NAMES[j]+'\n'+('容量因子百分点' if j>=2 else '美元/MWh'))
        a.xaxis.set_major_locator(mdates.MonthLocator());a.xaxis.set_major_formatter(mdates.DateFormatter('%m-%d'))
        a.grid(axis='y',alpha=.15)
        pts=f[key].shape[1];start=int(np.where(truth['dates']=='2025-08-01')[0][0]);end=start+7
        ts=pd.date_range('2025-08-01',periods=7*pts,freq='h' if pts==24 else '30min')
        b.plot(ts,truth[key][start:end].ravel()*scale,color='#26364a',lw=1.1,label='共同基准')
        b.plot(ts,f[key][start:end].ravel()*scale,color='#387CBD',lw=.8,alpha=.85,label='预测')
        b.set_ylabel('容量因子（%）' if j>=2 else '美元/MWh')
        b.xaxis.set_major_locator(mdates.DayLocator(interval=2));b.xaxis.set_major_formatter(mdates.DateFormatter('%m-%d'))
        b.grid(axis='y',alpha=.15)
        if j==0:a.legend(fontsize=8,loc='upper left');b.legend(fontsize=8,loc='upper left')
        if j==3:a.set_xlabel('全153天');b.set_xlabel('统一示例周：2025-08-01—08-07')
    fig.suptitle(f'场景 {sid:03d}：误差变化与预测轨迹\n正误差表示高估；光伏基准为气象估计出力',fontsize=15)
    fig.savefig(REVIEW/f'scenario_{sid:03d}.png',dpi=130);plt.close(fig)
    if sid%10==0:print(f'Figures {sid}/50',flush=True)

# Offline viewer references only local figures and CSV files.
rows=[]
for r in payload['summary']:
    sid=r['scenario_id']
    rows.append(f'<tr><td>{sid}</td><td>{r["da_price_mae"]:.2f}</td><td>{r["rt_price_mae"]:.2f}</td><td>{100*r["da_pv_mae"]:.3f}</td><td>{100*r["rt_pv_mae"]:.3f}</td><td>{100*r["da_pv_clip_rate"]:.2f}%</td><td>{100*r["rt_pv_clip_rate"]:.2f}%</td></tr>')
options=''.join(f'<option value="{i:03d}">{i:03d}</option>' for i in range(1,51))
data=json.dumps({'stages':payload['stages'],'pulses':payload['pulses']},ensure_ascii=False)
html='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>PJM 50条预测场景审查</title><style>
body{font:16px/1.6 -apple-system,BlinkMacSystemFont,"PingFang SC",sans-serif;color:#25364a;background:#f4f6f9;margin:0}
main{max-width:1440px;margin:auto;padding:30px}h1{font-size:28px;margin:0}h2{font-size:21px}section{background:white;padding:24px;margin:20px 0;border-radius:10px}p{max-width:1100px}img{width:100%;height:auto}a{color:#2458a6}select,button{font:inherit;padding:5px 14px;border:1px solid #b9c3cf;border-radius:5px;background:white}table{border-collapse:collapse;width:100%;font-size:14px}th,td{padding:7px 12px;border-bottom:1px solid #e3e8ee;text-align:right}th{background:#eef2f6}td:first-child,th:first-child{text-align:left}.scroll{overflow:auto;max-height:550px}.note{color:#596a7d}nav a{margin-right:20px}.controls{display:flex;gap:12px;align-items:center;flex-wrap:wrap} .badge{color:#8a5b13;background:#fff2d6;padding:3px 9px;border-radius:5px}
</style><main><h1>PJM 储能＋光伏：50条预测场景审查</h1>
<p><span class="badge">等待Kov审查</span> 2025-06-01—10-31，153天，四变量联合预测。交易策略尚未运行。</p>
<nav><a href="PJM_50条预测场景审查.xlsx">下载审查表</a><a href="审查说明.txt">阅读说明</a><a href="review/50场景事件日历.png">查看完整事件日历</a></nav>
<section><h2>共同数据口径</h2><p>价格来自NYISO的PJM接口，光伏为NASA气象估算。全部数据按纽约当地时间对齐，小时光伏由两个半小时值平均得到。每条均含稳定期、七类变化和两次短时冲击。</p><img src="review/时间轴与光伏聚合.png" alt="时间对齐与光伏聚合"></section>
<section><h2>50条轨迹的误差规模</h2><p>下图使用全153天MAE。光伏单位为容量因子百分点，不是相对预测误差百分比。橙色虚线是校正后的旧预测参考。</p><img src="review/50场景误差规模.png" alt="50条误差规模"></section>
<section><h2>逐条审查</h2><div class="controls"><button id="prev">上一条</button><label>场景 <select id="sid">OPTIONS</select></label><button id="next">下一条</button><a id="da">日前明细CSV</a><a id="rt">实时明细CSV</a></div>
<img id="scene" src="review/scenario_001.png" alt="逐条预测轨迹"><p class="note">右侧统一显示8月1—7日，便于同日期比较；完整153天点值见CSV。左侧显示全期误差变化。</p>
<div class="scroll"><table><thead><tr><th>阶段</th><th>事件</th><th>开始</th><th>结束</th><th>天数</th><th>渐变天数</th></tr></thead><tbody id="events"></tbody></table></div><p id="pulses"></p></section>
<section><h2>误差与光伏边界投影</h2><p>光伏投影比例的分母仅为有辐照点，表示原始预测超出0—1后被修正的比例；不把夜间强制归零计入该比例。</p><div class="scroll"><table><thead><tr><th>场景</th><th>日前价格MAE<br>美元/MWh</th><th>实时价格MAE<br>美元/MWh</th><th>日前光伏MAE<br>百分点</th><th>实时光伏MAE<br>百分点</th><th>日前光伏投影</th><th>实时光伏投影</th></tr></thead><tbody>ROWS</tbody></table></div></section>
<section><h2>事件日历</h2><img src="review/50场景事件日历.png" alt="50条事件日历"><p class="note">事件标签供研究者审查，后续策略作者不能看到未来事件或生成参数。所有50条保留，没有依据利润筛选。</p></section>
</main><script>const data=DATA;const s=document.getElementById('sid');function render(){let id=s.value;document.getElementById('scene').src=`review/scenario_${id}.png`;document.getElementById('da').href=`forecast_csv/${id}_da.csv`;document.getElementById('rt').href=`forecast_csv/${id}_rt.csv`;document.getElementById('events').innerHTML=data.stages.filter(x=>x.scenario_id===id).map(x=>`<tr><td>${x.stage}</td><td>${x.event}</td><td>${x.start_date}</td><td>${x.end_date}</td><td>${x.days}</td><td>${x.ramp_days}</td></tr>`).join('');document.getElementById('pulses').textContent=data.pulses.filter(x=>x.scenario_id===id).map(x=>`${x.kind==='bias'?'偏差':'波动'}冲击：${x.variable}，${x.start_date}—${x.end_date}`).join('；');}s.addEventListener('change',render);document.getElementById('prev').onclick=()=>{s.selectedIndex=(s.selectedIndex+49)%50;render()};document.getElementById('next').onclick=()=>{s.selectedIndex=(s.selectedIndex+1)%50;render()};render();</script></html>'''
(OUT/'审查页.html').write_text(html.replace('OPTIONS',options).replace('ROWS',''.join(rows)).replace('DATA',data))
_workspace.mapped_call(shutil.copy2, [0, 1], Path(__file__),OUT/'source_snapshot/plot_review.py')
print('Saved 53 figures and offline review page')
