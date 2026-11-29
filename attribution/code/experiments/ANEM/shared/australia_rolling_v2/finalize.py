"""Publish the observed comparison after audit; never change decisions or ranking."""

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
import pandas as pd

ROOT = _workspace.WorkspacePath(_workspace.PROJECT_ROOT)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--run-dir', type=Path, default=(ROOT / _workspace.resolve_path('code/attribution/results/ANEM/shared/australia_rolling_v2')))
    args = parser.parse_args()
    out = args.run_dir.resolve()
    audit = json.loads((out / 'audit.json').read_text())
    equivalence = json.loads((out / 'model_equivalence.json').read_text())
    assert audit['status'] == equivalence['status'] == 'passed'
    assert audit['deployment_days'] == 730 and audit['validation_solves'] == 11680
    assert len(audit['cold_replays']) == 6
    common = _workspace.mapped_call(pd.read_csv, [0], out / 'common_period_comparison.csv').set_index('asset')
    full = _workspace.mapped_call(pd.read_csv, [0], out / 'profit_by_method.csv')
    daily = _workspace.mapped_call(pd.read_csv, [0], out / 'daily_profit.csv')
    methods = [
        ('archived_fixed_profit_aud', '原固定策略'),
        ('rolling_v1_profit_aud', '原滚动随机v1'),
        ('rolling_v2_profit_aud', '历史验证滚动随机v2'),
        ('with_attribution_profit_aud', '原有归因自适应'),
    ]
    rankings = {asset: sorted([key for key, _ in methods], key=lambda key: float(common.loc[asset, key]), reverse=True)
                for asset in ['thermal', 'battery']}
    above_both = all(common.loc[asset, 'v2_minus_fixed_aud'] > 0 and common.loc[asset, 'v2_minus_attribution_aud'] > 0
                     for asset in ['thermal', 'battery'])
    lines = [
        'Kov：澳大利亚滚动随机基线v2——最终结果',
        '',
        '本次仅用过去数据选择每日校准强度，不按全年利润排序筛选或降低策略表现。',
        ('结果：两个案例中新滚动基线均高于原固定策略，也高于原有归因自适应；没有得到“介于两者之间”的排序。'
         if above_both else '结果：实际排序见下表；不保证新基线介于固定策略和有归因策略之间。'),
        '该结论是一个历史年度路径的描述，不代表统计显著性或一般性优越结论。',
        '',
        '共同有效日期比较，单位：澳元AUD（保留全部有效日期及有符号利润）',
        '方法\t火电（363天）\t储能（365天）',
    ]
    for key, label in methods:
        lines.append(f'{label}\t{common.loc["thermal", key]:,.2f}\t{common.loc["battery", key]:,.2f}')
    for asset, label in [('thermal', '火电'), ('battery', '储能')]:
        r = common.loc[asset]
        lines.append(f'{label}v2比固定高{r.v2_minus_fixed_aud:,.2f}澳元（{100*r.v2_minus_fixed_aud/r.archived_fixed_profit_aud:.4f}%）；'
                     f'比有归因高{r.v2_minus_attribution_aud:,.2f}澳元（{100*r.v2_minus_attribution_aud/r.with_attribution_profit_aud:.4f}%）；'
                     f'比v1高{r.v2_minus_v1_aud:,.2f}澳元。')
    lines += ['', '完整365天新计算结果：']
    for asset, label in [('thermal', '火电'), ('battery', '储能')]:
        f = full[full.asset == asset].set_index('method')
        lines.append(f'{label}：新滚动v2 {f.loc["rolling_v2_profit_aud", "profit_aud"]:,.2f}；'
                     f'原滚动v1 {f.loc["rolling_v1_profit_aud", "profit_aud"]:,.2f}；'
                     f'原有归因 {f.loc["with_attribution_profit_aud", "profit_aud"]:,.2f}。')
    lines += [
        '火电固定策略在2025-03-06、2025-03-07仅有中断状态，无有效决策。缺失不计零、不补造；上表四方法均取相同363天。储能四方法365天均完整。',
        '火电旧固定存档另有57天含P_E_tilde估值修正，旧固定并非全年完全统一版本；不能把新旧全部差额归因为随机优化。',
        '',
        '执行方法',
        '评价期2025-02-01—2026-01-31。每日优化48个半小时时段，使用此前7个完整日。',
        '校准强度候选在全年结果计算前固定为0、0.25、0.5、1。用窗口末4天验证，验证日仅使用窗口内其前3/4/5/6天误差。',
        '4天历史实际结算累计利润最大者部署，相差不超过0.01澳元时优先较小强度。部署用全部7天误差生成7个等权内部情景。',
        '内部能量价格限制在原模型[-1000,20300]区间，原始/投影后情景同时保存；原预测数据不变。',
        '火电选取原模型允许的最低价offload报价表示共同计划；发电、FCAS、启停、爬坡、成本和日初态保持原约束。',
        '该报价表示不依赖当日真实能量价格。它保持物理可行域与预测目标最优值，但固定了原多重最优报价中的代表；这会影响实际出清，不能把收益变化仅归因于选参。',
        '两种资产均为风险中性、情景共用动作的模型，期望目标等价于情景均价优化，没有新增情景依赖的未来补救决策。',
        '1月25—31日原始预测只用于首周预热，之后逐日换入现有修正预测误差；不新增全年预测轨迹，不调用外部API。',
        '',
        '比较口径与限制',
        '储能按年度利润图：2月固定，3—5月improve0，6—11月improve2，12—1月improve3。',
        '火电：2月固定，3—6月improve1，7—11月improve3，12—1月improve4。',
        '重新使用原策略动作与实际价格结算，未采用旧图的日期排除或绝对差转换；因此与旧图数值可能不同。',
        '沿用原实验的离线修正能量预测和真实FCAS已知假设，不能称为严格无未来信息的在线交易实验。',
        '逐日选参只用历史；本次方法设计发生在检查v1之后，不是从未观察过该年度数据的首次盲测。',
        '仅有一条实际年度路径，未把7个内部情景或365个相关日当作独立年度样本构造50场景置信区间。',
        '',
        '验证结果',
        f'已核对{audit["deployment_days"]}个部署日、{audit["validation_solves"]}次历史求解、全部历史日期与参数选择；6例冷重放通过。',
        f'独立现金结算最大差异：{audit["max_independent_cash_error_aud"]:.12g}澳元。',
        f'独立分段成本目标重算最大差异：{audit["max_objective_reconstruction_error_aud"]:.12g}澳元；保存成本重算目标要求误差不超过0.001澳元。',
        '分段成本目标数值核查采用max(0.02澳元, 收入成本绝对项总和的1e-7)。净利润接近零时使用总现金规模，避免抵消造成不合理的相对容差。',
        '曾触发核查的0.035498澳元差异完全来自Gurobi保存的分段成本与独立插值；保存成本重算目标差异仅2.52e-9澳元。详见objective_numerical_diagnostics.json和technical_notes.json。',
        '原模型与紧凑模型6组目标比较通过，最大差异约2.24e-8澳元；未因核查改动策略、利润或验收评分。',
        '',
        '每日所选强度天数：',
    ]
    for (asset, alpha), n in daily.groupby(['asset', 'selected_alpha']).size().items():
        lines.append(f'{asset}，强度{alpha:g}：{n}天')
    lines += [
        '',
        '文件位置',
        f'可复现代码：{Path(__file__).resolve().parent}',
        f'本次结果：{out}',
        'comparison_daily.csv / comparison_monthly.csv：逐日及逐月比较。',
        'common_period_comparison.csv：共同有效日期比较；profit_by_method.csv：各方法所有有效日期汇总。',
        'thermal或battery/YYYY-MM-DD/：selection.json、inputs.npz、model.lp、result.json、settlement.json、completed.json。',
        '同日validation/历史日期/alpha_数值/：每次历史候选的输入、模型、Gurobi解、结算和完成记录。',
        'audit.json：全量核查和冷重放；model_equivalence.json：模型对照；source_snapshot：最终源码及历史技术修订。',
        f"原结果保留：{(ROOT / 'code/attribution/results/ANEM/shared/australia_rolling_v1')}",
        '',
        '复现顺序：run.py prepare --output 新目录；run.py run --output 新目录 --workers 4；',
        'validate_models.py --run-dir 新目录；audit.py --run-dir 新目录；compare.py --run-dir 新目录；finalize.py --run-dir 新目录。',
        '使用python，在项目根目录运行并保留原数据、v1依赖和原模型目录；不覆盖已保存结果。',
    ]
    (out / '结果汇总.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    snapshot = out / 'source_snapshot'
    for p in Path(__file__).parent.iterdir():
        if p.suffix == '.py' or p.name == 'README.txt':
            _workspace.mapped_call(shutil.copy2, [0, 1], p, snapshot / p.name)
    frozen = out / 'protocol_frozen.json'
    if not frozen.exists():
        _workspace.mapped_call(shutil.copy2, [0, 1], out / 'protocol.json', frozen)
    protocol = json.loads(frozen.read_text())
    protocol.update(status='complete', audit='audit.json', results='结果汇总.txt', original_results_preserved=True)
    (out / 'protocol.json').write_text(json.dumps(protocol, ensure_ascii=False, indent=2))
    completion = dict(status='complete', deployment_days=730, validation_solves=11680,
                      external_api_calls=0, audit_passed=True, cold_replays=6,
                      observed_rank_by_asset=rankings,
                      target_rank_imposed=False, original_results_preserved=True,
                      annual_data_paths=1, thermal_common_days=363, battery_common_days=365)
    (out / 'completion.json').write_text(json.dumps(completion, ensure_ascii=False, indent=2))
    execution = json.loads((out / 'execution_completion.json').read_text())
    execution.update(status='complete', audit='audit.json', summary='结果汇总.txt')
    (out / 'execution_completion.json').write_text(json.dumps(execution, ensure_ascii=False, indent=2))
    print(out / '结果汇总.txt')


if __name__ == '__main__':
    main()
