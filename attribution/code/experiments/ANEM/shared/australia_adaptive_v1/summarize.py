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
    base=_workspace.mapped_call(pd.read_csv, [0], BASE/'comparison_daily.csv')
    table=df.pivot(index=['asset','date'],columns='method',values='profit_aud').reset_index().merge(base,on=['asset','date'],validate='one_to_one')
    table.to_csv(OUT/'comparison_daily.csv',index=False)
    methods=['with_attribution','without_attribution','rolling_v2_profit_aud','archived_fixed_profit_aud','with_attribution_profit_aud','rolling_v1_profit_aud']
    full=[];common=[];diff=[]
    for asset,g in table.groupby('asset'):
        valid=g.dropna(subset=methods)
        for m in methods:
            full.append(dict(asset=asset,method=m,days=int(g[m].notna().sum()),profit_aud=g[m].sum()))
            common.append(dict(asset=asset,method=m,days=len(valid),profit_aud=valid[m].sum()))
        for left,right in [('with_attribution','without_attribution'),('with_attribution','rolling_v2_profit_aud'),('without_attribution','rolling_v2_profit_aud')]:
            delta=g[left]-g[right]
            diff.append(dict(asset=asset,method_a=left,method_b=right,paired_days=len(delta),paired_total_difference_aud=delta.sum(),positive_days=int((delta>.01).sum()),negative_days=int((delta<-.01).sum()),equal_days=int((abs(delta)<=.01).sum())))
    pd.DataFrame(full).to_csv(OUT/'profit_summary_full_period.csv',index=False)
    pd.DataFrame(common).to_csv(OUT/'profit_summary_common_period.csv',index=False)
    pd.DataFrame(diff).to_csv(OUT/'paired_differences.csv',index=False)
    audit=read(OUT/'audit.json');assert audit['status']=='passed' and audit['through_week']==53
    totals=pd.DataFrame(full).set_index(['asset','method']);accepted=pd.DataFrame(gates).groupby(['asset','method']).accepted.sum()
    names=dict(with_attribution='新有归因自适应',without_attribution='新无归因自适应',rolling_v2_profit_aud='滚动随机v2',archived_fixed_profit_aud='旧固定策略',with_attribution_profit_aud='旧有归因自适应',rolling_v1_profit_aud='滚动随机v1')
    lines=['Kov：澳大利亚自适应重跑结果','',
        '按确认设置完成两案例365天、53周、212份单次提案，使用Gurobi，没有外部API调用。',
        '全年结果仅在全部周次提案和执行完成后汇总，不依据目标利润排序补提、删除失败周或更换验收规则。','',
        '完整评价期2025-02-01—2026-01-31，单位澳元AUD：']
    for asset,label in [('thermal','火电'),('battery','储能')]:
        lines.append(label)
        for m in methods:
            r=totals.loc[(asset,m)];lines.append(f'{names[m]}：{r.profit_aud:,.2f}，有效{int(r.days)}天')
        for m in BRANCHES:
            delta=totals.loc[(asset,m),'profit_aud']-totals.loc[(asset,'rolling_v2_profit_aud'),'profit_aud']
            lines.append(f'{names[m]}减滚动v2：{delta:+,.2f}；验收通过{int(accepted.loc[(asset,m)])}/53周。')
    lines+=['','火电旧固定缺2025-03-06、03-07有效决策，不能将其363天总利润直接与365天总利润比较；共同日期表另存profit_summary_common_period.csv。旧固定另有57天估值版本混用。',
        '两种新自适应与滚动v2均为相同365天，paired_differences.csv保存直接配对差额。仅一个实际年度路径，不把内部7情景当成独立年度样本构造场景置信区间。','',
        '两分支均以滚动v2为起点，作者每周仅看前3天普通误差/利润成本及本分支既有策略；有归因增加4时段精确现金Shapley。执行校准均用运行日前7天。',
        '后4天验收要求总利润超过滚动v2至少0.01澳元，且至少3天不低于其减0.01澳元；失败则部署滚动v2，不延用失败候选。',
        '策略自由编写校准、情景分布及规划风险偏好，物理约束、初态和真实结算统一。风险和额外启停/循环惩罚仅进入规划目标，不伪造真实成本。',
        '诊断对已部署有效分布校准后做反事实，冻结残差、权重和规划偏好；有归因每个历史日保存16个联合反事实。','',
        '局限：沿用离线修正能量预测、真实FCAS已知及独立日初态。方法设计已见过旧年度结果。本会话同一Agent先写当周无归因，再看额外归因报告；上下文并非严格盲测隔离，隐藏推理token不保证严格相同。',
        '结果说明的是这些实际保存策略的历史表现，不能单独证明任意Agent的归因模块普遍有效或保证未来超过基线。','',
        '求解设置变化：第50周一个火电验证实例达到300秒时限，未接受其非最优解；随后对扩展火电模型统一增加1800秒续算、MIPFocus=2及经全部分段端点验证的冗余开机成本下界，读入原可行解加速证明。原1e-4容差、目标、整数可行交易、策略和验收保持不变，记录见solver_change_note.txt、solver_recovery及对应日solver_attempts.json和redundant_cost_bound_certificate.json。','',
        f'全量核查：{audit["counts"]}；冷重放{len(audit["cold_replays"])}例；最大现金核对误差{audit["max_cash_error_aud"]:.12g}澳元。',
        f'代码：{Path(__file__).parent.resolve()}',f'结果：{OUT}',
        '逐周策略在资产/分支/week_XX/proposal.py，文本为strategy_reasoning.txt，证据为agent_input.json及有归因的attribution_report.json；accepted_strategy.py为最终部署策略。',
        'validation及deployment逐日保存inputs.npz、distribution.json、model.lp、result.json、settlement.json。',
        '重放已保存策略可运行audit.py；从头执行须先保存现有212份提案，然后按周prepare、重放已保存提案、freeze、evaluate。该方式复现交易与统计，不宣称能重新生成同样的自由Agent推理。']
    (OUT/'结果汇总.txt').write_text('\n'.join(lines)+'\n')
    snap=OUT/'source_snapshot'
    for p in Path(__file__).parent.glob('*.py'):_workspace.mapped_call(shutil.copy2, [0, 1], p,snap/p.name)
    _workspace.mapped_call(shutil.copy2, [0, 1], Path(__file__).parent/'README.txt',snap/'README.txt');_workspace.mapped_call(shutil.copytree, [0, 1], Path(__file__).parent/'authored',snap/'authored',dirs_exist_ok=True)
    write(OUT/'completion.json',dict(status='complete',proposals=212,deployments=1460,weeks=53,external_api_calls=0,original_results_preserved=True,audit='audit.json'))
    protocol=read(OUT/'protocol.json');protocol['status']='complete';write(OUT/'protocol.json',protocol)
    print(pd.DataFrame(full).to_string(index=False));print(pd.DataFrame(diff).to_string(index=False))
if __name__=='__main__':main()
